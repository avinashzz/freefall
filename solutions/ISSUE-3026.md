# Issue #3026 — Live scrolling

- Upstream: https://github.com/walidboulanouar/freefall/issues/3026
- Status: **fixed on this fork; offline tests pass, real-browser verification pending**

## Verdict

Live's old prompt taught a five-pixel targeted scroll, and a spoken target could resolve to a browser tab or single-line field. The command could therefore be accepted without moving the page, while `tool_act` still reported success.

The fork now teaches `scroll down` / `scroll up`, aims those commands at the page centre with a visible 600 px delta, and redirects tab, toolbar and single-line text-field targets to the page. Real page controls and multiline text areas keep their own valid scroll targets. Outside dry-run and Guide modes, a scroll must produce a newer changed frame or Live returns an error.

## Validation

`tests/test_live_agent_refs.py`, `tests/test_live_act_limit.py` and `tests/test_live.py` pass. The tests cover bare scroll directions, chrome redirection, page controls, text areas, raw-coordinate rejection, unchanged-screen errors and changed-frame acceptance. No physical Mac/Chrome session was available, so the real-browser behaviour still needs a device check.
