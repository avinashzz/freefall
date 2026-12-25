# Issue #3027 — Live open guidance

- Upstream: https://github.com/walidboulanouar/freefall/issues/3027
- Status: **fixed on this fork; offline tests pass, live-service verification pending**

## Verdict

Live could already execute the `open` command, but neither `LIVE_PROMPT` nor the `act` tool description told the model that it could open an app or a URL. The model could therefore ask the user to open a browser instead of performing the request itself.

Both descriptions now include `open "App"` and `open "https://example.com"` examples and direct Live to open the requested app or link itself.

## Validation

The prompt/tool regression in `tests/test_live_agent_refs.py` and the Live suite pass. No realtime voice-service or physical-browser test was run; that integration remains to be verified on a device.
