"""Tests for tripo_chain.py against a fake Tripo (no network, no credits).

Run: python test_tripo_chain.py
"""
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tripo_chain as tc  # noqa: E402


class FakeTripo:
    """Answers like the Studio MCP: tasks go running -> success after `steps_to_finish` reads."""

    def __init__(self, steps_to_finish=2, fail_tool=None, lose_submit_of=None, fail_word="failed", no_model_url=False):
        self.fail_word = fail_word
        # seen 09.12.2026: an image_to_model asset on HD v3.5 held a preview picture and no model_url
        self.no_model_url = no_model_url
        self.calls = []
        self.tasks = {}
        self.by_key = {}
        self.steps_to_finish = steps_to_finish
        self.fail_tool = fail_tool
        self.lose_submit_of = lose_submit_of
        self.lookup_status = "running"

    def __call__(self, tool, args):
        self.calls.append((tool, json.loads(json.dumps(args))))
        if tool == "tripo_create_image_upload_grant":
            n = sum(1 for t, _ in self.calls if t == tool)
            # the real reply's shape (read 30.11.2026): everything under "upload_grant"
            return {"upload_grant": {"object_key": f"obj-{n}", "upload_url": f"https://up/{n}",
                                     "expire_time": "2026-12-01T00:00:00Z",
                                     "required_headers": {"Content-Type": "image/png", "If-None-Match": "*"}}}
        if tool in ("tripo_get_model_task", "tripo_get_image_task"):
            t = self.tasks[args["task_id"]]
            t["reads"] += 1
            if t["reads"] >= self.steps_to_finish:
                t["status"] = self.fail_word if t["tool"] == self.fail_tool else "success"
            out = {"task_id": args["task_id"], "status": t["status"]}
            if t["status"] == "success":
                if t["tool"] in tc.IMAGE_TOOLS:
                    out["image_ids"] = [f"img-{args['task_id']}-{i}" for i in range(4)]
                elif t["tool"] == "tripo_export_model":
                    out["export_id"] = f"exp-{args['task_id']}"
                else:
                    out["model_ids"] = [f"mdl-{args['task_id']}"]
            return {"task": out}
        if tool == "tripo_get_model_asset":
            if self.no_model_url:
                return {"model": {"model_id": args["model_id"], "image_url": f"https://dl/{args['model_id']}/studio_mesh.webp"}}
            return {"model_id": args["model_id"], "model_url": f"https://dl/{args['model_id']}.glb"}
        if tool == "tripo_get_model_export":
            return {"export_id": args["export_id"], "download_url": f"https://dl/{args['export_id']}.fbx"}
        if tool == "tripo_get_image_asset":
            return {"image_id": args["image_id"], "image_url": f"https://dl/{args['image_id']}.png"}
        if tool.endswith("_by_idempotency_key"):
            tid = self.by_key.get(args["idempotency_key"])
            return {"found": bool(tid), "task": {"task_id": tid, "status": self.lookup_status} if tid else None}
        # a submit
        key = args["idempotency_key"]
        if key in self.by_key:  # Tripo returns the first task for a repeated key
            tid = self.by_key[key]
        else:
            tid = f"task{len(self.by_key) + 1}"
            self.by_key[key] = tid
            self.tasks[tid] = {"tool": tool, "status": "running", "reads": 0}
        if tool == self.lose_submit_of:
            self.lose_submit_of = None
            raise TimeoutError("connection lost after send")
        return {"task": {"task_id": tid, "status": "running"}}

    def submits(self):
        return [c for c in self.calls if "idempotency_key" in c[1] and not c[0].endswith("_by_idempotency_key")]


def make_plan(tmp: Path, approve=True, credits_ok=True):
    pics = tmp / "to-tripo"
    pics.mkdir(exist_ok=True)
    for n in ("01-front", "02-left", "03-right", "04-back"):
        (pics / f"{n}.png").write_bytes(b"\x89PNG fake " + n.encode())
    plan = {
        "name": "garden-shed v2",
        "steps": [
            {"id": "model", "tool": "tripo_multiview_to_model", "credits": 55,
             "args": {"family": "hd", "model_version": "v3.1-20260211", "texture": False},
             "upload": {"front": "to-tripo/01-front.png", "left": "to-tripo/02-left.png",
                        "right": "to-tripo/03-right.png", "back": "to-tripo/04-back.png"}},
            {"id": "tex", "tool": "tripo_texture_model", "credits": 10, "model_from": "model",
             "args": {"texture_quality": "standard", "delight": True, "texture_alignment": "original_image"},
             "upload": {"images.front": "to-tripo/01-front.png"}},
            {"id": "glb", "save": "model", "from": "tex", "to": "3d/garden-shed_h31_v2.glb"},
        ],
    }
    path = tmp / "plan.json"
    path.write_text(json.dumps(plan), encoding="utf-8")
    if approve:
        fp = tc.plan_fingerprint(plan, tmp)
        plan["approved"] = {"by": "the user", "credits": 65 if credits_ok else 60, "fingerprint": fp}
        path.write_text(json.dumps(plan), encoding="utf-8")
    return path


class Clock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s


def runner(path, fake, minutes=9, out=None, body=b"glTF\x02\x00\x00\x00 a fake binary glTF"):
    clock = Clock()
    puts, gets = [], []
    r = tc.Runner(path, call=fake, put=lambda u, d, h: puts.append((u, h)),
                  get=lambda u, dest: (gets.append((u, dest)), dest.parent.mkdir(parents=True, exist_ok=True),
                                       dest.write_bytes(body)),
                  sleep=clock.sleep, clock=clock, poll=10, max_minutes=minutes,
                  out=(out.append if out is not None else (lambda s: None)))
    return r, puts, gets


class TestGate(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_refused_without_approval(self):
        path = make_plan(self.tmp, approve=False)
        r, *_ = runner(path, FakeTripo())
        with self.assertRaises(tc.Refused):
            r.run()

    def test_refused_when_over_approved_credits(self):
        path = make_plan(self.tmp, credits_ok=False)
        r, *_ = runner(path, FakeTripo())
        with self.assertRaisesRegex(tc.Refused, "65 credits"):
            r.run()

    def test_refused_when_a_picture_changes_after_approval(self):
        path = make_plan(self.tmp)
        (self.tmp / "to-tripo" / "02-left.png").write_bytes(b"another picture")
        fake = FakeTripo()
        r, *_ = runner(path, fake)
        with self.assertRaisesRegex(tc.Refused, "changed"):
            r.run()
        self.assertEqual(fake.calls, [])

    def test_refused_when_an_argument_changes_after_approval(self):
        path = make_plan(self.tmp)
        plan = json.loads(path.read_text())
        plan["steps"][0]["args"]["face_limit"] = 50000
        path.write_text(json.dumps(plan))
        r, *_ = runner(path, FakeTripo())
        with self.assertRaises(tc.Refused):
            r.run()

    def test_tool_step_needs_credits(self):
        path = make_plan(self.tmp)
        plan = json.loads(path.read_text())
        del plan["steps"][1]["credits"]
        path.write_text(json.dumps(plan))
        r, *_ = runner(path, FakeTripo())
        with self.assertRaisesRegex(tc.Refused, "credits"):
            r.run()

    def test_key_is_short_and_stable(self):
        path = make_plan(self.tmp)
        plan = json.loads(path.read_text())
        k1 = tc.idempotency_key(plan, plan["steps"][0], self.tmp)
        k2 = tc.idempotency_key(plan, plan["steps"][0], self.tmp)
        self.assertEqual(k1, k2)
        self.assertLessEqual(len(k1), 128)
        self.assertTrue(k1.startswith("garden-shed-v2.model."))


class TestRun(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_whole_chain_in_one_run(self):
        path = make_plan(self.tmp)
        fake = FakeTripo()
        r, puts, gets = runner(path, fake)
        self.assertEqual(r.run(), 0)
        subs = fake.submits()
        self.assertEqual([t for t, _ in subs], ["tripo_multiview_to_model", "tripo_texture_model"])
        mv = subs[0][1]
        self.assertEqual({mv[k] for k in ("front", "left", "right", "back")}, {"obj-1", "obj-2", "obj-3", "obj-4"})
        tex = subs[1][1]
        self.assertEqual(tex["source_model_id"], "mdl-task1")
        self.assertEqual(tex["images"]["front"], "obj-5")
        self.assertEqual(len(puts), 5)
        self.assertEqual(puts[0][1]["Content-Type"], "image/png")
        self.assertEqual(gets[0][1], self.tmp / "3d" / "garden-shed_h31_v2.glb")
        self.assertTrue((self.tmp / "3d" / "garden-shed_h31_v2.glb").exists())

    def test_rerun_after_done_calls_nothing(self):
        path = make_plan(self.tmp)
        runner(path, FakeTripo())[0].run()
        fake2 = FakeTripo()
        self.assertEqual(runner(path, fake2)[0].run(), 0)
        self.assertEqual(fake2.calls, [])

    def test_time_up_then_resume_without_resubmitting(self):
        path = make_plan(self.tmp)
        fake = FakeTripo(steps_to_finish=200)
        r, *_ = runner(path, fake, minutes=1)
        self.assertEqual(r.run(), 3)
        self.assertEqual(len(fake.submits()), 1)
        fake.steps_to_finish = 1
        r2, *_ = runner(path, fake)
        self.assertEqual(r2.run(), 0)
        self.assertEqual([t for t, _ in fake.submits()], ["tripo_multiview_to_model", "tripo_texture_model"])
        grants = [t for t, _ in fake.calls if t == "tripo_create_image_upload_grant"]
        self.assertEqual(len(grants), 5)  # the four views were not uploaded again

    def test_failed_task_stops_the_chain(self):
        path = make_plan(self.tmp)
        fake = FakeTripo(fail_tool="tripo_multiview_to_model")
        r, *_ = runner(path, fake)
        self.assertEqual(r.run(), 4)
        self.assertEqual(len(fake.submits()), 1)

    def test_fail_word_stops_the_chain(self):
        # a texture task failed with status "fail" (seen on 06.12.2026); read as still running, the run waited
        # its whole time and never stopped
        path = make_plan(self.tmp)
        fake = FakeTripo(fail_tool="tripo_multiview_to_model", fail_word="fail")
        r, *_ = runner(path, fake)
        self.assertEqual(r.run(), 4)
        self.assertEqual(len(fake.submits()), 1)

    def test_lost_submit_is_not_resent(self):
        path = make_plan(self.tmp)
        fake = FakeTripo(lose_submit_of="tripo_multiview_to_model")
        r, *_ = runner(path, fake)
        self.assertEqual(r.run(), 5)
        self.assertEqual(runner(path, fake)[0].run(), 5)  # a plain rerun does not submit again
        self.assertEqual(len(fake.submits()), 1)
        self.assertEqual(runner(path, fake)[0].recover(), 0)
        self.assertEqual(runner(path, fake)[0].run(), 0)
        self.assertEqual([t for t, _ in fake.submits()], ["tripo_multiview_to_model", "tripo_texture_model"])
        self.assertEqual(fake.by_key and len(fake.tasks), 2)

    def test_a_lost_submit_that_has_finished_is_read_after_recovery(self):
        """Seen 22.12.2026: the task had ended by the time it was looked up; it was marked done with no result."""
        path = make_plan(self.tmp)
        fake = FakeTripo(lose_submit_of="tripo_multiview_to_model")
        self.assertEqual(runner(path, fake)[0].run(), 5)
        fake.lookup_status = "success"
        self.assertEqual(runner(path, fake)[0].recover(), 0)
        self.assertEqual(runner(path, fake)[0].run(), 0)
        self.assertEqual(len(fake.submits()), 2)

    def test_model_without_model_url_is_refused_not_saved_from_its_preview(self):
        # 09.12.2026: the save took the asset's image_url and wrote a WebP preview under the .glb name
        path = make_plan(self.tmp)
        fake = FakeTripo(no_model_url=True)
        r, _, gets = runner(path, fake)
        with self.assertRaises(RuntimeError) as cm:
            r.run()
        self.assertIn("export", str(cm.exception))
        self.assertEqual(gets, [])
        self.assertFalse((self.tmp / "3d" / "garden-shed_h31_v2.glb").exists())

    def test_a_picture_downloaded_under_a_glb_name_is_refused(self):
        path = make_plan(self.tmp)
        r, *_ = runner(path, FakeTripo(), body=b"RIFF\x00\x00\x00\x00WEBPVP8X")
        with self.assertRaises(RuntimeError) as cm:
            r.run()
        self.assertIn("not a GLB", str(cm.exception))
        self.assertFalse((self.tmp / "3d" / "garden-shed_h31_v2.glb").exists())

    def test_tripo_error_on_submit_raises(self):
        path = make_plan(self.tmp)

        def call(tool, args):
            if tool == "tripo_create_image_upload_grant":
                return {"object_key": "k", "upload_url": "https://u", "required_headers": {}}
            raise tc.TripoError("invalid_argument", "bad face_limit")

        r, *_ = runner(path, call)
        with self.assertRaises(tc.TripoError):
            r.run()

    def test_dry_run_reports_total_and_fingerprint(self):
        path = make_plan(self.tmp)
        out = []
        r, *_ = runner(path, FakeTripo(), out=out)
        self.assertEqual(r.dry_run(), 0)
        last = json.loads(out[-1])
        self.assertEqual(last["total_credits"], 65)
        self.assertTrue(last["approved"])

    def test_signed_urls_never_printed(self):
        path = make_plan(self.tmp)
        out = []
        runner(path, FakeTripo(), out=out)[0].run()
        self.assertFalse(any("https://" in line for line in out))
        state = path.with_name("plan.state.json").read_text()
        self.assertNotIn("https://", state)
        self.assertNotIn("obj-", state)  # upload object keys stay in memory, never on disk


class TestHttp(unittest.TestCase):
    """Tripo's file server answers 403 to Python's default User-Agent (seen 30.11.2026)."""

    def test_get_and_put_send_a_user_agent(self):
        seen = []

        class Resp(io.BytesIO):
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        real = tc.urllib.request.urlopen
        tc.urllib.request.urlopen = lambda req, timeout=None: (seen.append(req), Resp(b"data"))[1]
        try:
            dest = Path(tempfile.mkdtemp()) / "a" / "m.glb"
            tc.http_get("https://example.invalid/m.glb", dest)
            tc.http_put("https://example.invalid/up", b"x", {"Content-Type": "image/png"})
        finally:
            tc.urllib.request.urlopen = real
        self.assertEqual(dest.read_bytes(), b"data")
        for req in seen:
            ua = req.get_header("User-agent") or ""
            self.assertTrue(ua and not ua.startswith("Python-urllib"), ua)


class TestConnectorCrash(unittest.TestCase):
    """On Windows mcporter's Node can fall over while closing (exit 3221226505, seen 22.12.2026 on about one call in three)."""

    def ask(self, tool, *answers):
        class P:
            def __init__(self, a):
                self.returncode, self.stdout, self.stderr = a

        left, self.ran = list(answers), 0

        def run(*a, **k):
            self.ran += 1
            return P(left.pop(0))

        real, nap = tc.subprocess.run, tc.time.sleep
        tc.subprocess.run, tc.time.sleep = run, lambda s: None
        try:
            m = tc.Mcporter.__new__(tc.Mcporter)
            m.cmd, m.server, m.timeout_ms = ["mcporter"], "tripo", 1000
            return m(tool, {})
        finally:
            tc.subprocess.run, tc.time.sleep = real, nap

    CRASH = (3221226505, "", "Assertion failed: !(handle->flags & UV_HANDLE_CLOSING)")

    def test_a_whole_answer_counts_though_the_program_fell_over_after_it(self):
        r = self.ask("tripo_image_to_model", (3221226505, '{"task": {"task_id": "t1"}}', "Assertion failed"))
        self.assertEqual((r["task"]["task_id"], self.ran), ("t1", 1))

    def test_a_free_read_is_asked_again(self):
        r = self.ask("tripo_get_model_task", self.CRASH, self.CRASH, (0, '{"task": {"status": "running"}}', ""))
        self.assertEqual((r["task"]["status"], self.ran), ("running", 3))

    def test_an_upload_grant_is_asked_again(self):
        self.ask("tripo_create_image_upload_grant", self.CRASH, (0, '{"upload_grant": {}}', ""))
        self.assertEqual(self.ran, 2)

    def test_a_submit_with_no_answer_is_never_sent_again(self):
        with self.assertRaises(RuntimeError):
            self.ask("tripo_image_to_model", self.CRASH, (0, '{"task": {"task_id": "t2"}}', ""))
        self.assertEqual(self.ran, 1)

    def test_an_error_answer_is_still_an_error(self):
        with self.assertRaises(tc.TripoError):
            self.ask("tripo_image_to_model", (1, '{"code": "concurrency_limit_reached", "message": "wait"}', ""))


if __name__ == "__main__":
    unittest.main(verbosity=1)
