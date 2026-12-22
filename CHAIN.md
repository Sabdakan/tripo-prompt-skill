# Running a whole Tripo chain in one command

**Navigation:** [SKILL.md](SKILL.md) · [MODEL-NOTES.md](MODEL-NOTES.md) · [the script](scripts/tripo_chain.py) · [an example plan](scripts/chain.example.json)

Through Tripo Studio's MCP tools, one model takes 8 to 12 separate calls. Each one goes back through the assistant:
- the upload grant and the upload, for each picture
- the submit
- status checks
- the next step (texture, rig, export) and its own checks
- the download

`scripts/tripo_chain.py` makes the same calls itself, waits inside itself, and reports once. The idea is the "code mode" pattern: the assistant writes one plan, and code chains the calls instead of the assistant calling each tool in turn. It uses the same Studio MCP server as the tools, so it sees the same account and spends the same credits.

## Setup, once

1. Node 24 or newer, then `npm install -g mcporter` (an MIT-licensed MCP command-line client).
2. `mcporter config add tripo --url https://msapi.tripo3d.ai/mcp --auth oauth --scope home`
3. `mcporter auth tripo`. Tripo's page asks the user to "Authorize mcporter (tripo)" for their personal space. The grant covers viewing, downloading, uploading, creating and editing assets (creating and editing use credits), and viewing and cancelling tasks. The user signs in to the Tripo account that holds their plan and allows it. Use `--no-browser` to get the link instead, then open it in the browser where that account is signed in.
4. Check with a free call: `mcporter call tripo.tripo_list_model_assets --output json`.

mcporter keeps the sign-in in `~/.mcporter/credentials.json`, in plain text unless `MCPORTER_VAULT_PASSWORD` is set. It is a secret: keep it out of any repository. The user can revoke the grant any time from Tripo's "Authorized apps". Sign in again with `mcporter auth tripo --reset`.

## The plan

A JSON file; see [scripts/chain.example.json](scripts/chain.example.json).

- `name`: goes into every step's idempotency key.
- `base_dir`: relative paths are read from here (default: the plan's folder).
- `steps`, in order. There are two kinds:
  - **A tool step**: `tool` (a Tripo MCP tool name), `credits` (the price read on Tripo's screen; 0 if free), `args` (the tool's arguments, without `idempotency_key` or `source_model_id`).
    - `upload` maps argument names to local files. Dotted names reach inside an argument: `"images.front"` for the texture tool. Each file is uploaded, and its key goes into that argument.
    - `model_from` (and `model_index`, default 0) feeds an earlier step's model in as `source_model_id`.
  - **A save step**: `save` is `model` (the GLB from the model's own link, no export needed), `export` (an export task's file) or `images` (an image task's pictures). `from` names the step, and `to` is the destination path, or a list of paths for images.
- `approved`: written only after the user's OK (see below).

Get every argument name from the tool's own schema (`mcporter list tripo --schema`). Use version strings exactly as the schema lists them, for example `v3.1-20260211` or `Nexus-v2.0-20260801`.

## The price gate

1. Write the plan, then run `python scripts/tripo_chain.py PLAN.json --dry-run`. It costs nothing and calls nothing. It lists each step with its credits and uploads, the total, and the plan's **fingerprint**: a hash of every step, argument, price and input picture's bytes.
2. Show the user the steps, the total and what the run makes, and wait for a clear yes.
3. Write `"approved": {"by": "<who>", "credits": <the total agreed>, "fingerprint": "<from the dry run>", "words": "<their words>", "date": "<date>"}`.
4. Run `python scripts/tripo_chain.py PLAN.json`.
   - It refuses when the total is above the approved credits.
   - It refuses when anything changed after the approval. That includes an argument, a price or a picture's bytes, because the fingerprint no longer matches. A changed plan needs a new yes.

Tripo's tools cannot read the balance or cap spending. The plan's credits are the price read on Tripo's screen: an estimate. The real charge shows in Studio's Usage History.

## Running and resuming

- The run stops waiting after `--max-minutes` (default 9). That keeps it inside one foreground command. Exit code 3 then means "still running". Run the same command again later: it re-reads the saved task and never submits a step twice.
- Every step's idempotency key comes from its own content. A rerun of an unchanged step gets Tripo's first task back, never a new charge. A changed step is a new intent, with a new key and a new approval.
- Progress lives in `<plan>.state.json` beside the plan: task ids, model ids, files saved. Signed links and upload keys are never written there or printed.
- Exit codes:

  | Code | Meaning | What to do |
  |---|---|---|
  | 0 | done | |
  | 2 | refused by the gate | |
  | 3 | still running | run again |
  | 4 | a Tripo task failed | read the state file's `error` |
  | 5 | a submit's outcome is unknown | run with `--recover`, which asks Tripo by the step's key; never submit it again by hand |
  | 1 | any other error | |
- Never poll: run the command once, in the foreground or in the background, and read its result.

## Tripo's rules for this (read 30.11.2026: Terms and Acceptable Use Policy, both last updated 13.11.2026)

**Allowed:**
- The AUP (section 6) forbids "automated means (such as scraping, crawling or bots)". It makes an exception for access "through our officially provided API, CLI or other tools expressly authorized by us, in accordance with the applicable documentation". The Studio MCP is such a tool.
- Tripo's help page "Getting Started with Tripo Studio MCP" says "Any agent that can connect to a remote MCP server should work". It also says several agents may be connected, "each one authorizes separately", all on one credit pool.
- The consent page itself offers a "Local client (dynamically registered)".
- The Terms (5.2) say the ownership rules "also apply to User Assets generated or created through automated workflows".

**Follow the server's own instructions:** one task at a time within the plan's slots, one idempotency key per intent, no polling bursts, signed links and upload keys kept out of logs. The script does all of this.

**Not allowed, or risky:**
- **Clicking Tripo's website by browser automation** (generate, edit, the AI agent features). It is not the official API, CLI or MCP. The AUP also forbids running Agent Features "through scripts or other automated means not expressly authorized". Do website actions by hand.
- **Removing AI markers.** Never remove or alter "any visible label, visible or non-visible watermark, metadata or other identifier" that marks an output as AI-made (AUP 5, Terms 3.2). Tripo may embed invisible watermarks in exported files. Keep the delivered file as it came, beside any fitted copy. Never strip identifiers on purpose. Disclose AI use where the law or a store requires it.
- **Sharing access.** Never share the account, its credentials or its keys (Terms 2.1(b), 3.2; AUP 6). The mcporter sign-in is the account holder's own, on their own machine.
- **Training on outputs.** No outputs may be used to train an AI model that competes with Tripo.

**Ownership:**
- Content made during an active paid subscription is the user's, commercial use included. It stays theirs after the plan ends (Terms 5.2.2). Tripo does not train on paid users' inputs or outputs (5.3).
- Outputs made on the free plan are public by default, and their rights are waived to everyone (5.2.1). Buying a plan later does not change that.

**MCP limits (help page):**
- Free trial attempts and free retries cannot be used through the MCP, so every redo there is paid.
- Standard remesh and canvas workflows are not in it.
- The authorization lasts 30 days and renews itself while used.

## A model with no model link (09.12.2026)

An image-to-model run on HD v3.5 (texture on) finished with a model asset that held only a preview picture (`image_url`, a WebP) and no `model_url`. The old save took whatever link it found and wrote that picture under the `.glb` name. Now:
- a `model` save takes only `model_url`, and stops with a message when there is none;
- a file saved under a `.glb` name must start with glTF's own bytes, or it is removed and the step stops.

Such a model is saved with an export step instead: a tool step `tripo_export_model` with `model_from` and `"args": {"format": "glb"}`, then a `save` of kind `export` from that step.

## Facts found while building it (30.11.2026)

- The Studio MCP accepts a client other than the assistant's own app. mcporter registered itself, and the consent page named it "mcporter (tripo)".
- The upload grant's reply is `{"upload_grant": {object_key, upload_url, required_headers, expire_time}}`. The required headers include Content-Length, Content-Type, If-None-Match and an owner id.
- Tripo's file server answers **403 to Python's default User-Agent** ("Python-urllib/...") and 200 to any named agent. The script sends `tripo-chain/1.0`.
- An error comes back as `{"code", "message", "retryable", "category", "action"}`, with mcporter's exit code 1. A model task's reply is `{"task": {task_id, status, model_ids, ...}}`, and `status` was `success` on a finished task.

**Checked live, free:**
- resuming an existing task
- downloading its GLB (glTF, read whole)
- an image upload through a grant

**Not yet checked live:**
- a paid submit
- an image task (multi-view pictures) and its download
- an export download
- `--recover`
- **`UV_HANDLE_CLOSING`, exit 3221226505 (Windows, 22.12.2026):** the connector's Node falls over while closing. The runner keeps an
  answer that arrived whole, and asks reads and upload addresses again (up to 5 times). A submit with no answer still stops the
  run (exit 5): `--recover`, then the same plan again; a loop of those two finishes a long plan and never pays twice.

Their reply shapes are read from the tool descriptions; the first real run confirms them.
