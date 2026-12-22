"""Run a whole Tripo chain (upload -> model -> texture -> export -> download) in one command.

Why: through the MCP tools one model takes 8-12 separate calls (upload grant, upload, submit,
status checks, the next step, more checks, export, download), and each call goes back through the
assistant. This script makes the same calls itself, waits inside itself, and reports once.
It talks to Tripo Studio's own MCP server through mcporter (an MCP command-line client), so it
spends the same Studio credits as the MCP tools and sees the same account.

Setup, once (see CHAIN.md): `npm install -g mcporter`, then
  mcporter config add tripo --url https://msapi.tripo3d.ai/mcp --auth oauth --scope home
  mcporter auth tripo            (the user signs in to Tripo in the browser and allows access)

The plan file (JSON) lists the steps; every paid step carries its credits, and the whole plan
carries the user's approval: the credits they agreed to and the plan's fingerprint. Any change to
a step, an argument or an input picture changes the fingerprint, so a changed plan needs a new
approval. Each step gets a stable idempotency key, so running the plan again never pays twice:
Tripo returns the first task for a repeated key.

Usage:
  python tripo_chain.py PLAN.json --dry-run    list the steps, the credits, the fingerprint (no calls)
  python tripo_chain.py PLAN.json              run it (refused without a matching approval)
  python tripo_chain.py PLAN.json --recover    look up steps whose submit had an unknown outcome
Options: --max-minutes N (default 9: stops waiting, keeps state; run again to go on), --poll S (default 10).

Exit codes: 0 done, 1 error, 2 refused by the price gate, 3 still running (run again to keep
waiting; nothing is submitted twice), 4 a Tripo task failed, 5 a submit's outcome is unknown
(run with --recover; never submit it again by hand).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

SERVER = "tripo"
IMAGE_TOOLS = {"tripo_generate_multiview_images", "tripo_split_image", "tripo_upscale_image"}
FAILED = {"fail", "failed", "failure", "cancelled", "canceled", "banned", "expired", "error", "rejected"}
UPLOAD_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
MODEL_UPLOAD = {".glb": "glb", ".fbx": "fbx", ".obj": "obj", ".stl": "stl"}


class TripoError(Exception):
    def __init__(self, code: str, message: str, retryable: bool = False):
        super().__init__(f"{code}: {message}")
        self.code, self.message, self.retryable = code, message, retryable


class Refused(Exception):
    pass


NODE_CRASH = 3221226505  # 0xC0000409: Node's own check failed while it closed


class NodeCrash(RuntimeError):
    pass


# ---------------------------------------------------------------- calling Tripo through mcporter

def mcporter_command() -> list[str]:
    """The command that starts mcporter, without a shell (JSON arguments survive intact)."""
    cli = os.environ.get("MCPORTER_CLI")
    node = shutil.which("node") or "node"
    if cli:
        return [node, cli] if cli.endswith(".js") else [cli]
    exe = shutil.which("mcporter")
    if not exe:
        raise SystemExit("mcporter is not installed: npm install -g mcporter (see CHAIN.md)")
    if os.name == "nt":  # npm's .cmd shim would pass the JSON through cmd.exe; call its script directly
        js = Path(exe).parent / "node_modules" / "mcporter" / "dist" / "cli.js"
        if js.exists():
            return [node, str(js)]
    return [exe]


class Mcporter:
    def __init__(self, server: str = SERVER, timeout_ms: int = 120_000):
        self.cmd = mcporter_command()
        self.server, self.timeout_ms = server, timeout_ms

    def __call__(self, tool: str, args: dict) -> dict:
        # On Windows mcporter's Node can fall over while closing (seen 22.12.2026, about one call in three). A call that
        # only reads, or asks for an upload address, is asked again; one that submits work never is (see --recover).
        free = tool.startswith(("tripo_get_", "tripo_list_")) or tool.endswith("_upload_grant")
        for left in range(5 if free else 0, -1, -1):
            try:
                return self.once(tool, args)
            except NodeCrash:
                if not left:
                    raise
                time.sleep(2)

    def once(self, tool: str, args: dict) -> dict:
        proc = subprocess.run(
            self.cmd + ["call", f"{self.server}.{tool}", "--args", json.dumps(args),
                        "--output", "json", "--no-oauth", "--timeout", str(self.timeout_ms)],
            capture_output=True, text=True, encoding="utf-8", timeout=self.timeout_ms / 1000 + 60)
        out = (proc.stdout or "").strip()
        try:
            data = json.loads(out) if out else {}
        except json.JSONDecodeError:
            data = {}
        if proc.returncode == NODE_CRASH and isinstance(data, dict) and data and "code" not in data:
            return data  # the answer had arrived whole before the program fell over
        if proc.returncode != 0 or (isinstance(data, dict) and "code" in data and "task" not in data
                                    and data.get("code") not in (None, 0, "ok")):
            if isinstance(data, dict) and data.get("code"):
                raise TripoError(str(data["code"]), str(data.get("message", "")), bool(data.get("retryable")))
            tail = (proc.stderr or out)[-400:]
            if "auth" in tail.lower() or "401" in tail:
                tail += "\n(sign in again: mcporter auth tripo)"
            raise (NodeCrash if proc.returncode == NODE_CRASH else RuntimeError)(
                f"mcporter failed (exit {proc.returncode}): {tail}")
        return data


# ---------------------------------------------------------------- the plan

def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def resolve(base: Path, p: str) -> Path:
    q = Path(p)
    return q if q.is_absolute() else base / q


def step_fingerprint(step: dict, base: Path) -> str:
    """Hash of everything that makes a step's intent: tool, arguments, credits, inputs' bytes."""
    body = {k: step.get(k) for k in ("id", "tool", "args", "credits", "model_from", "model_index",
                                    "save", "from", "to")}
    body["uploads"] = {k: file_sha(resolve(base, v)) for k, v in sorted((step.get("upload") or {}).items())}
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()


def plan_fingerprint(plan: dict, base: Path) -> str:
    parts = [plan.get("name", "")] + [step_fingerprint(s, base) for s in plan["steps"]]
    return hashlib.sha256("|".join(parts).encode()).hexdigest()[:16]


def idempotency_key(plan: dict, step: dict, base: Path) -> str:
    name = "".join(c if c.isalnum() or c in "-_." else "-" for c in plan.get("name", "plan"))[:60]
    return f"{name}.{step['id'][:30]}.{step_fingerprint(step, base)[:16]}"


def check_plan(plan: dict, base: Path) -> int:
    """Shape checks; returns the plan's total credits."""
    ids = set()
    total = 0
    for s in plan.get("steps", []):
        sid = s.get("id")
        if not sid or sid in ids:
            raise Refused(f"every step needs its own id (bad: {sid!r})")
        ids.add(sid)
        if "tool" in s:
            if not isinstance(s.get("credits"), int) or s["credits"] < 0:
                raise Refused(f"step {sid}: a tool step must carry its credits (an integer, 0 if free)")
            total += s["credits"]
        elif s.get("save") not in ("model", "export", "images"):
            raise Refused(f"step {sid}: needs a 'tool', or 'save' of model / export / images")
        for ref in (s.get("model_from"), s.get("from")):
            if ref and ref not in ids:
                raise Refused(f"step {sid}: '{ref}' must be an earlier step")
        for k, v in (s.get("upload") or {}).items():
            if not resolve(base, v).is_file():
                raise Refused(f"step {sid}: upload {k} not found: {resolve(base, v)}")
    if not ids:
        raise Refused("the plan has no steps")
    return total


def gate(plan: dict, base: Path) -> int:
    """The price gate: the approval must name enough credits and this exact plan."""
    total = check_plan(plan, base)
    fp = plan_fingerprint(plan, base)
    ap = plan.get("approved") or {}
    if total > 0:
        if not ap.get("by"):
            raise Refused(f"no approval: show the user the steps and {total} credits, then write "
                          f"approved.by / credits / fingerprint {fp}")
        if not isinstance(ap.get("credits"), int) or ap["credits"] < total:
            raise Refused(f"the plan costs {total} credits, more than the {ap.get('credits')} approved")
    if ap and ap.get("fingerprint") != fp:
        raise Refused(f"the plan changed since it was approved (fingerprint {fp}, approved "
                      f"{ap.get('fingerprint')}): ask again")
    return total


# ---------------------------------------------------------------- running

def set_path(args: dict, dotted: str, value):
    cur = args
    parts = dotted.split(".")
    for p in parts[:-1]:
        cur = cur.setdefault(p, {})
    cur[parts[-1]] = value


# Tripo's file server answers 403 to Python's default User-Agent ("Python-urllib/..."), so every
# request names itself (seen 30.11.2026: the same signed link gave 403 bare, 200 with any named agent).
USER_AGENT = "tripo-chain/1.0"


def http_put(url: str, data: bytes, headers: dict):
    req = urllib.request.Request(url, data=data, method="PUT", headers={"User-Agent": USER_AGENT, **headers})
    with urllib.request.urlopen(req, timeout=300) as r:
        if r.status >= 300:
            raise RuntimeError(f"upload refused: HTTP {r.status}")


def http_get(url: str, dest: Path):
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=600) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f)
    os.replace(tmp, dest)


# Which link each kind of save may take. A model takes only its own model link: an image_to_model asset on HD v3.5 can
# carry a preview picture (image_url) and no model_url, and taking any link then saved a WebP under a .glb name
# (09.12.2026). Such a model is saved through an export step.
URL_KEYS = {
    "model": ("model_url",),
    "export": ("download_url", "url", "file_url", "model_url"),
    "images": ("image_url", "url", "download_url", "file_url"),
}


def first_url(d: dict, keys=("model_url", "download_url", "url", "image_url", "file_url")) -> str | None:
    for k in keys:
        if isinstance(d.get(k), str) and d[k].startswith("http"):
            return d[k]
    return None


def check_glb(path: Path):
    """A file saved under a .glb name must start with glTF's binary magic; otherwise it is removed and refused."""
    if path.suffix.lower() != ".glb":
        return
    with open(path, "rb") as f:
        head = f.read(4)
    if head != b"glTF":
        path.unlink()
        raise RuntimeError(f"{path.name}: the download is not a GLB (it starts with {head!r}); nothing kept")


class Runner:
    def __init__(self, plan_path: Path, call=None, put=http_put, get=http_get, sleep=time.sleep,
                 clock=time.monotonic, poll: float = 10, max_minutes: float = 9, out=print):
        self.plan_path = plan_path
        self.plan = json.loads(plan_path.read_text(encoding="utf-8"))
        self.base = resolve(plan_path.parent, self.plan.get("base_dir", "."))
        self.state_path = plan_path.with_name(plan_path.stem + ".state.json")
        self.state = json.loads(self.state_path.read_text(encoding="utf-8")) if self.state_path.exists() else {}
        self.call = call or Mcporter()
        self.put, self.get, self.sleep, self.clock = put, get, sleep, clock
        self.poll, self.deadline = poll, clock() + max_minutes * 60
        self.out = out

    def save(self):
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=2), encoding="utf-8")
        os.replace(tmp, self.state_path)

    def report(self, **kw):
        self.out(json.dumps(kw, ensure_ascii=False))

    # one upload: grant, PUT, object_key (the grant itself is never printed or saved)
    def upload(self, path: Path) -> str:
        data = path.read_bytes()
        ext = path.suffix.lower()
        if ext in UPLOAD_TYPES:
            ctype = UPLOAD_TYPES[ext]
            grant = self.call("tripo_create_image_upload_grant", {"content_type": ctype, "size_bytes": len(data)})
        elif ext in MODEL_UPLOAD:
            ctype = "application/octet-stream"
            grant = self.call("tripo_create_model_upload_grant", {"format": MODEL_UPLOAD[ext], "size_bytes": len(data)})
        else:
            raise Refused(f"cannot upload {path.name}: PNG, JPEG, WebP, GLB, FBX, OBJ or STL only")
        # the reply (read 30.11.2026): {"upload_grant": {object_key, upload_url, required_headers, expire_time}}
        grant = grant.get("upload_grant") or grant.get("grant") or grant
        if "upload_url" not in grant or "object_key" not in grant:
            raise RuntimeError(f"unexpected upload grant reply (keys: {sorted(grant)})")
        headers = dict(grant.get("required_headers") or {})
        headers.setdefault("Content-Type", ctype)
        self.put(grant["upload_url"], data, headers)
        return grant["object_key"]

    def wait(self, sid: str, st: dict, image: bool) -> str:
        """Wait for one task; returns 'success', 'failed' or 'running' (time is up)."""
        tool = "tripo_get_image_task" if image else "tripo_get_model_task"
        while True:
            task = self.call(tool, {"task_id": st["task_id"]})
            task = task.get("task", task)
            status = str(task.get("status", "")).lower()
            st["status"] = status
            if status == "success":
                for k in ("model_ids", "image_ids", "export_id", "motion_id"):
                    if task.get(k):
                        st[k] = task[k]
                self.save()
                return "success"
            if status in FAILED:
                st["error"] = task.get("error") or task.get("error_code") or status
                self.save()
                return "failed"
            self.save()
            if self.clock() + self.poll > self.deadline:
                return "running"
            self.sleep(self.poll)

    def run_tool(self, step: dict) -> str:
        sid, tool = step["id"], step["tool"]
        st = self.state.setdefault(sid, {})
        image = tool in IMAGE_TOOLS
        if st.get("status") == "success":
            return "success"
        if st.get("status") == "submit_unknown":
            return "unknown"
        if not st.get("task_id"):
            args = json.loads(json.dumps(step.get("args") or {}))
            # object keys stay in memory only (Tripo: keep them out of logs); a resume before the
            # submit uploads again, which is free, and the step's idempotency key does not depend on them
            for target, rel in (step.get("upload") or {}).items():
                set_path(args, target, self.upload(resolve(self.base, rel)))
            if step.get("model_from"):
                src = self.state.get(step["model_from"], {}).get("model_ids") or []
                idx = step.get("model_index", 0)
                if len(src) <= idx:
                    raise RuntimeError(f"step {sid}: step {step['model_from']} gave no model {idx}")
                args["source_model_id"] = src[idx]
            st["idempotency_key"] = args["idempotency_key"] = idempotency_key(self.plan, step, self.base)
            try:
                res = self.call(tool, args)
            except TripoError:
                raise
            except Exception as e:  # lost connection, timeout: the task may exist; never resubmit blindly
                st["status"] = "submit_unknown"
                st["error"] = str(e)[:300]
                self.save()
                return "unknown"
            task = res.get("task", res)
            st["task_id"] = task.get("task_id")
            st["status"] = str(task.get("status", "submitted")).lower()
            st["credits"] = step["credits"]
            self.save()
            self.report(step=sid, submitted=tool, task_id=st["task_id"], credits=step["credits"])
            if not st["task_id"]:
                raise RuntimeError(f"step {sid}: Tripo returned no task_id")
        return self.wait(sid, st, image)

    def run_save(self, step: dict) -> str:
        sid, kind, src = step["id"], step["save"], self.state.get(step["from"], {})
        st = self.state.setdefault(sid, {})
        if st.get("status") == "success":
            return "success"
        dests = step["to"] if isinstance(step["to"], list) else [step["to"]]
        if kind == "model":
            asset = self.call("tripo_get_model_asset", {"model_id": src["model_ids"][step.get("model_index", 0)]})
            urls = [first_url(asset.get("model", asset), URL_KEYS["model"])]
            if not urls[0]:
                raise RuntimeError(f"step {sid}: the model asset has no model_url (only a preview picture); "
                                   "save it through an export step (tool tripo_export_model, format glb, then save: export)")
        elif kind == "export":
            exp = self.call("tripo_get_model_export", {"export_id": src["export_id"]})
            urls = [first_url(exp.get("export", exp), URL_KEYS["export"])]
        else:
            urls = []
            for iid in src.get("image_ids", [])[:len(dests)]:
                a = self.call("tripo_get_image_asset", {"image_id": iid})
                urls.append(first_url(a.get("image", a), URL_KEYS["images"]))
        if len(urls) < len(dests) or not all(urls):
            raise RuntimeError(f"step {sid}: no download link in Tripo's reply")
        saved = []
        for url, rel in zip(urls, dests):
            dest = resolve(self.base, rel)
            self.get(url, dest)
            if kind in ("model", "export"):
                check_glb(dest)
            saved.append(str(dest))
        st.update(status="success", files=saved)
        self.save()
        self.report(step=sid, saved=saved)
        return "success"

    def run(self) -> int:
        total = gate(self.plan, self.base)
        self.report(plan=self.plan.get("name"), credits=total, state=str(self.state_path))
        for step in self.plan["steps"]:
            r = self.run_tool(step) if "tool" in step else self.run_save(step)
            if r == "success":
                continue
            self.report(step=step["id"], status=r, task_id=self.state.get(step["id"], {}).get("task_id"),
                        error=self.state.get(step["id"], {}).get("error"))
            return {"running": 3, "failed": 4, "unknown": 5}[r]
        self.report(done=True, spent_estimate=sum(s.get("credits", 0) for s in self.state.values()
                                                  if isinstance(s, dict) and s.get("task_id")))
        return 0

    def recover(self) -> int:
        """Steps whose submit had an unknown outcome: ask Tripo by their idempotency key."""
        for step in self.plan["steps"]:
            st = self.state.get(step["id"], {})
            if st.get("status") != "submit_unknown":
                continue
            look = "tripo_get_image_task_by_idempotency_key" if step["tool"] in IMAGE_TOOLS \
                else "tripo_get_model_task_by_idempotency_key"
            res = self.call(look, {"creation_tool": step["tool"], "idempotency_key": st["idempotency_key"]})
            task = res.get("task") or {}
            if res.get("found") is False or not task.get("task_id"):
                st["status"] = "not_found"
                self.report(step=step["id"], recovered=False, note="Tripo has no task for this key; "
                            "admission_unconfirmed=%s" % res.get("admission_unconfirmed"))
            else:
                # never "success" here: the next run reads the task itself, and with it what it made
                st.update(task_id=task["task_id"], status="submitted", credits=step["credits"])
                st.pop("error", None)
                self.report(step=step["id"], recovered=True, task_id=task["task_id"])
            self.save()
        return 0

    def dry_run(self) -> int:
        total = check_plan(self.plan, self.base)
        fp = plan_fingerprint(self.plan, self.base)
        for s in self.plan["steps"]:
            line = {"step": s["id"], "tool": s.get("tool") or f"save {s['save']}",
                    "credits": s.get("credits", 0), "done": self.state.get(s["id"], {}).get("status")}
            if s.get("upload"):
                line["uploads"] = {k: f"{Path(v).name} ({resolve(self.base, v).stat().st_size} bytes)"
                                   for k, v in s["upload"].items()}
            self.report(**line)
        ap = self.plan.get("approved") or {}
        self.report(total_credits=total, fingerprint=fp,
                    approved=bool(ap.get("by")) and ap.get("fingerprint") == fp and ap.get("credits", -1) >= total)
        return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("plan", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--recover", action="store_true")
    ap.add_argument("--max-minutes", type=float, default=9)
    ap.add_argument("--poll", type=float, default=10)
    a = ap.parse_args(argv)
    try:
        r = Runner(a.plan, poll=a.poll, max_minutes=a.max_minutes,
                   call=(lambda *x: {}) if a.dry_run else None)
        return r.dry_run() if a.dry_run else r.recover() if a.recover else r.run()
    except Refused as e:
        print(json.dumps({"refused": str(e)}, ensure_ascii=False))
        return 2
    except TripoError as e:
        print(json.dumps({"tripo_error": e.code, "message": e.message, "retryable": e.retryable}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main())
