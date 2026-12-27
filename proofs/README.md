# Freefall issue proofs - one section per issue (Linux)

This branch exists **only to publish proof evidence** for 16 issues. It contains a `proofs/` folder and **no code changes**.

## Scope

- Evidence produced from the `arena/b2a2e56d-freefall` working tree (base commit `67d3757`), which carries the issue-fix changes.
- Platform: **Linux** sandbox, Python 3.11.2, pytest 9.2.0. Terminal recordings, not GUI recordings.
- 16 focused offline commands, **79 tests passed**, every command **exited 0** (`PROOF_EXIT=0` visible in every recording).
- Per issue: animated recording (`.gif` + `.mp4`), raw captured terminal session (`.typescript`), cleaned log (`.log`), exact command + exit code in `results.json`, SHA-256 hashes in `manifest.json`.
- Everything is also packaged as `proofs/freefall-linux-proof-bundle.zip` (same files, plus `index.html` gallery).

## What this evidence is NOT

- **Not real-Mac recordings.** No macOS version or chip is claimed; that part of the review bar still needs a run on an actual Mac.
- Not a full-suite pass, and not a before/after comparison against `main` or PR #2501.
- No live provider, real screen, real keyboard input, or network service was used.
- PR #2501 was not updated: its head is `avinashzz:main` at `c1c25120` and it is unmergeable, while this evidence came from the current working tree. Attaching it there would mismatch revisions.

## Per-issue proofs

### Issue #3254 - Credential-name safety
Widened the credential-field scan so separated spellings (`pass word`, `pass-phrase`, `Pass code`) are caught, and navigation nouns like `Passwords` / `Pass Codes` stay masked. The proof run shows all 15 focused tests passing.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3254.py
```
**Result:** exit code `0` - all tests passed (1.2s). Evidence files:
- Recording: [3254-recording.gif](3254-recording.gif) / [3254-recording.mp4](3254-recording.mp4)
- Raw terminal capture: [3254-terminal.typescript](3254-terminal.typescript)
- Cleaned log: [3254.log](3254.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3265 - Timings-only telemetry
In timings-only telemetry mode the JSONL stream now omits prompt text, commands, errors, and control names while keeping clocks, counts, and fixed outcomes. Full logs and complete client answers are unchanged. 4 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3265.py
```
**Result:** exit code `0` - all tests passed (1.6s). Evidence files:
- Recording: [3265-recording.gif](3265-recording.gif) / [3265-recording.mp4](3265-recording.mp4)
- Raw terminal capture: [3265-terminal.typescript](3265-terminal.typescript)
- Cleaned log: [3265.log](3265.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3290 - Text-only MCP screen decision
Local, heuristic, and `none` deciders now refuse a screen-image question before any capture or model initialization, returning an actionable `freefall_observe` (or image-capable-decider) message instead of a confusing failure. Fake-decider and empty-decision behaviour is preserved. 8 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3290.py
```
**Result:** exit code `0` - all tests passed (2.4s). Evidence files:
- Recording: [3290-recording.gif](3290-recording.gif) / [3290-recording.mp4](3290-recording.mp4)
- Raw terminal capture: [3290-terminal.typescript](3290-terminal.typescript)
- Cleaned log: [3290.log](3290.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3292 - WebSocket exception scope
A `TimeoutError` on an established session now maps to code `timeout`; an `IndexError` becomes a nonfatal `bad_event` so the session stays open; close code 1008 is used only for handshake failures. 4 tests pass (including the brain-origin/handshake test).

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3292.py tests/test_server.py::test_brain_rejects_browser_origins_and_bad_handshakes
```
**Result:** exit code `0` - all tests passed (2.1s). Evidence files:
- Recording: [3292-recording.gif](3292-recording.gif) / [3292-recording.mp4](3292-recording.mp4)
- Raw terminal capture: [3292-terminal.typescript](3292-terminal.typescript)
- Cleaned log: [3292.log](3292.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3304 - Live action timing marks
The first live action now records its timing mark, so latency is measured from the first real action rather than a later point. 3 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3304_3301.py -k first_action
```
**Result:** exit code `0` - all tests passed (1.6s). Evidence files:
- Recording: [3304-recording.gif](3304-recording.gif) / [3304-recording.mp4](3304-recording.mp4)
- Raw terminal capture: [3304-terminal.typescript](3304-terminal.typescript)
- Cleaned log: [3304.log](3304.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3301 - Gemini CRLF chunk boundaries
Gemini type chunks are now split correctly on CRLF boundaries so multi-part tool replies are no longer merged into one blob. 4 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3304_3301.py -k gemini_type
```
**Result:** exit code `0` - all tests passed (1.3s). Evidence files:
- Recording: [3301-recording.gif](3301-recording.gif) / [3301-recording.mp4](3301-recording.mp4)
- Raw terminal capture: [3301-terminal.typescript](3301-terminal.typescript)
- Cleaned log: [3301.log](3301.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3320 - DeepSeek WAV handling
Compatible sample rates are uploaded unchanged; incompatible rates (11025, 96000, ...) are converted to 16 kHz locally, exactly once; malformed/truncated PCM is rejected before any HTTP upload; nothing is sent after cancellation. 12 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3320.py
```
**Result:** exit code `0` - all tests passed (1.3s). Evidence files:
- Recording: [3320-recording.gif](3320-recording.gif) / [3320-recording.mp4](3320-recording.mp4)
- Raw terminal capture: [3320-terminal.typescript](3320-terminal.typescript)
- Cleaned log: [3320.log](3320.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3326 - MCP argument validation
MCP tool arguments are validated before desktop initialization, and `freefall_decide` still returns success for an empty valid call. 1 test passes.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3326.py
```
**Result:** exit code `0` - all tests passed (2.2s). Evidence files:
- Recording: [3326-recording.gif](3326-recording.gif) / [3326-recording.mp4](3326-recording.mp4)
- Raw terminal capture: [3326-terminal.typescript](3326-terminal.typescript)
- Cleaned log: [3326.log](3326.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3342 - Doctor ping selection
Doctor now performs an explicit `--ping` (no spec-only request), reports correct selected/empty-target state, and runs only the selected brain-port check. 4 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3342_3351.py -k 'not doctor_checks_only'
```
**Result:** exit code `0` - all tests passed (1.8s). Evidence files:
- Recording: [3342-recording.gif](3342-recording.gif) / [3342-recording.mp4](3342-recording.mp4)
- Raw terminal capture: [3342-terminal.typescript](3342-terminal.typescript)
- Cleaned log: [3342.log](3342.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3351 - Selected brain port
Only the selected brain port is checked, and the custom-port client prints the matching `--brain ws://...` URL. 2 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3342_3351.py -k doctor_checks_only
```
**Result:** exit code `0` - all tests passed (1.4s). Evidence files:
- Recording: [3351-recording.gif](3351-recording.gif) / [3351-recording.mp4](3351-recording.mp4)
- Raw terminal capture: [3351-terminal.typescript](3351-terminal.typescript)
- Cleaned log: [3351.log](3351.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3355 - Bounded CLI voice history
The previously unbounded CLI voice history is bounded, failure counts stay exact, and direct library streams remain unbounded by default. 3 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3355.py
```
**Result:** exit code `0` - all tests passed (1.7s). Evidence files:
- Recording: [3355-recording.gif](3355-recording.gif) / [3355-recording.mp4](3355-recording.mp4)
- Raw terminal capture: [3355-terminal.typescript](3355-terminal.typescript)
- Cleaned log: [3355.log](3355.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3359 - Extensible PCM16 WAV input
WAVE_FORMAT_EXTENSIBLE PCM16 input is accepted, unsupported/truncated input is rejected, seekable reads are bounded, cancellation is honoured, and the tail is validated. 5 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3359_3333.py -k extensible
```
**Result:** exit code `0` - all tests passed (1.1s). Evidence files:
- Recording: [3359-recording.gif](3359-recording.gif) / [3359-recording.mp4](3359-recording.mp4)
- Raw terminal capture: [3359-terminal.typescript](3359-terminal.typescript)
- Cleaned log: [3359.log](3359.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3333 - Bounded seekable playback
Seekable reads are bounded and forward-only after end-of-file, preventing unbounded re-reads. 5 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3359_3333.py -k 'seekable or forward_only'
```
**Result:** exit code `0` - all tests passed (1.3s). Evidence files:
- Recording: [3333-recording.gif](3333-recording.gif) / [3333-recording.mp4](3333-recording.mp4)
- Raw terminal capture: [3333-terminal.typescript](3333-terminal.typescript)
- Cleaned log: [3333.log](3333.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3402 - Vercel tool-call indices
Vercel tool-call indices are emitted correctly so multi-tool turns map each result back to the right call. 2 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3402_3406_3407.py -k vercel
```
**Result:** exit code `0` - all tests passed (1.6s). Evidence files:
- Recording: [3402-recording.gif](3402-recording.gif) / [3402-recording.mp4](3402-recording.mp4)
- Raw terminal capture: [3402-terminal.typescript](3402-terminal.typescript)
- Cleaned log: [3402.log](3402.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3406 - Doctor readiness fields
Doctor readiness output now includes the required readiness fields. 5 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3402_3406_3407.py -k readiness
```
**Result:** exit code `0` - all tests passed (1.5s). Evidence files:
- Recording: [3406-recording.gif](3406-recording.gif) / [3406-recording.mp4](3406-recording.mp4)
- Raw terminal capture: [3406-terminal.typescript](3406-terminal.typescript)
- Cleaned log: [3406.log](3406.log) - ends with the pytest summary and `PROOF_EXIT=0`.

### Issue #3407 - Client-state schema
The client-state schema matches the documented shape. 2 tests pass.

**Proof command** (run from the repository root with the fix changes applied):
```sh
.venv/bin/python -m pytest -o addopts= -vv tests/test_issue_3402_3406_3407.py -k client_state
```
**Result:** exit code `0` - all tests passed (1.5s). Evidence files:
- Recording: [3407-recording.gif](3407-recording.gif) / [3407-recording.mp4](3407-recording.mp4)
- Raw terminal capture: [3407-terminal.typescript](3407-terminal.typescript)
- Cleaned log: [3407.log](3407.log) - ends with the pytest summary and `PROOF_EXIT=0`.

**Total: 16/16 commands passed, 79 tests passed, every command exited 0.**

## Reproduce

```sh
PYTHONPATH=src:tests .venv/bin/python -m pytest -o addopts= -vv <arguments from results.json>
```

`manifest.json` holds SHA-256 hashes of every evidence file; `results.json` holds the exact commands, exit codes, and durations.
