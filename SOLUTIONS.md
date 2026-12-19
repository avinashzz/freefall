# Issue solutions — upstream `walidboulanouar/freefall`

Bulk solution sweep of the upstream issue tracker (305 open issues at sweep
start). Each file here is the analysis and solution for one upstream issue,
with file/line evidence against the current `main` tree. The upstream Issues
API is not writable from this account, so the write-ups live here; they are
formatted to be pasted as issue comments.

| Status | Meaning |
|---|---|
| ✅ already fixed | Current `main` contains the fix; file records the evidence |
| 🔧 fixed here | Fix authored in this sweep (commit cited in the file) |
| 📝 triage | Support question / duplicate / out-of-scope; response draft inside |
| 🧪 needs platform | Fix sketched; needs macOS/Windows hardware to verify |

## Index

| # | Title | Status |
|---|---|---|
| [42](solutions/ISSUE-42.md) | Windows support (terminal-first) | 📝 triage |
| [63](solutions/ISSUE-63.md) | Windows and Linux: help wanted | ✅ already fixed |
| [70](solutions/ISSUE-70.md) | macOS: let approved clicks run while the companion animates | 📝 triage |
| [71](solutions/ISSUE-71.md) | Live mode: react sooner when a new target appears on screen | 📝 triage |
| [72](solutions/ISSUE-72.md) | Benchmark screen-to-click latency and task completion in the macOS app | 📝 triage |
| [73](solutions/ISSUE-73.md) | Live mode fails behind a system SOCKS proxy (python-socks missing), and the error is hidde | ✅ already fixed |
| [82](solutions/ISSUE-82.md) | STT mis-detects the language on short French utterances, no way to force it | ✅ already fixed |
| [85](solutions/ISSUE-85.md) | Live can run a second action at the same time, mis-reads typed words as failure, and ignor | ✅ already fixed |
| [95](solutions/ISSUE-95.md) | Planner repeats the same actions every turn until max_turns: no repeated-step guard | ✅ already fixed |
| [96](solutions/ISSUE-96.md) | Failed tasks always show "Task ended without verification"; model errors are never shown o | ✅ already fixed |
| [119](solutions/ISSUE-119.md) | Live without a Gemini key drops the session; brain.log is wiped on each brain start; CLT-o | 🔧 fixed here |
| [122](solutions/ISSUE-122.md) | issue #122 | 📝 triage |
| [123](solutions/ISSUE-123.md) | issue #123 | 📝 triage |
| [125](solutions/ISSUE-125.md) | issue #125 | 📝 triage |
| [126](solutions/ISSUE-126.md) | issue #126 | 📝 triage |
| [127](solutions/ISSUE-127.md) | issue #127 | 📝 triage |
| [128](solutions/ISSUE-128.md) | issue #128 | 📝 triage |
| [129](solutions/ISSUE-129.md) | issue #129 | 📝 triage |
| [130](solutions/ISSUE-130.md) | issue #130 | 📝 triage |
| [131](solutions/ISSUE-131.md) | issue #131 | 📝 triage |
| [132](solutions/ISSUE-132.md) | issue #132 | 📝 triage |
| [133](solutions/ISSUE-133.md) | issue #133 | 📝 triage |
| [134](solutions/ISSUE-134.md) | issue #134 | 📝 triage |
| [135](solutions/ISSUE-135.md) | issue #135 | 📝 triage |
| [136](solutions/ISSUE-136.md) | issue #136 | 📝 triage |
| [137](solutions/ISSUE-137.md) | issue #137 | 📝 triage |
| [138](solutions/ISSUE-138.md) | issue #138 | 📝 triage |
| [139](solutions/ISSUE-139.md) | issue #139 | 📝 triage |
| [140](solutions/ISSUE-140.md) | issue #140 | 📝 triage |
| [141](solutions/ISSUE-141.md) | issue #141 | 📝 triage |
| [142](solutions/ISSUE-142.md) | issue #142 | 📝 triage |
| [143](solutions/ISSUE-143.md) | issue #143 | 📝 triage |
| [144](solutions/ISSUE-144.md) | issue #144 | 📝 triage |
| [145](solutions/ISSUE-145.md) | issue #145 | 📝 triage |
| [146](solutions/ISSUE-146.md) | issue #146 | 📝 triage |
| [147](solutions/ISSUE-147.md) | issue #147 | 📝 triage |
| [148](solutions/ISSUE-148.md) | issue #148 | 📝 triage |
| [149](solutions/ISSUE-149.md) | issue #149 | 📝 triage |
| [150](solutions/ISSUE-150.md) | issue #150 | 📝 triage |
| [151](solutions/ISSUE-151.md) | issue #151 | 📝 triage |
| [152](solutions/ISSUE-152.md) | issue #152 | 📝 triage |
| [153](solutions/ISSUE-153.md) | issue #153 | 📝 triage |
| [154](solutions/ISSUE-154.md) | issue #154 | 📝 triage |
| [155](solutions/ISSUE-155.md) | issue #155 | 📝 triage |
| [156](solutions/ISSUE-156.md) | issue #156 | 📝 triage |
| [158](solutions/ISSUE-158.md) | issue #158 | 📝 triage |
| [159](solutions/ISSUE-159.md) | issue #159 | 📝 triage |
| [160](solutions/ISSUE-160.md) | issue #160 | 📝 triage |
| [161](solutions/ISSUE-161.md) | issue #161 | 📝 triage |
| [162](solutions/ISSUE-162.md) | issue #162 | 📝 triage |
| [163](solutions/ISSUE-163.md) | issue #163 | 📝 triage |
| [165](solutions/ISSUE-165.md) | issue #165 | 📝 triage |
| [169](solutions/ISSUE-169.md) | issue #169 | 📝 triage |
| [210](solutions/ISSUE-210.md) | macOS: regression coverage for reply bubble crash after text submission | 📝 triage |
| [214](solutions/ISSUE-214.md) | Background `type` can report ok while nothing was typed | 🧪 needs platform |
| [264](solutions/ISSUE-264.md) | Push-to-talk reports “invalid event or busy session” | 📝 triage |
| [272](solutions/ISSUE-272.md) | Support offline Russian and English transcription with GigaAM v4 | 📝 triage |
| [282](solutions/ISSUE-282.md) | Windows: the chatgpt: provider refuses every Codex install (trust check is POSIX-only); doctor says "not found" | 🔧 fixed here |
| [309](solutions/ISSUE-309.md) | Would a short PR template and a few triage labels help with reviews? | ✅ already fixed |
| [371](solutions/ISSUE-371.md) | Drive mode stops itself when Karabiner-Elements is running and the task switches apps | 🧪 needs platform |
| [379](solutions/ISSUE-379.md) | [Feature] Enable hands-free computer control with voice and gaze | 📝 triage |
| [420](solutions/ISSUE-420.md) | Add 0G Private Computer as a provider | 📝 triage |
| [422](solutions/ISSUE-422.md) | Instant commands turn right-clicks and double-clicks into single left-clicks with tabs or nonbreaking spaces | ✅ already fixed |
| [423](solutions/ISSUE-423.md) | Still not so smooth onbboarding like the original skydrive and also the gemini models are not working | 📝 triage |
| [544](solutions/ISSUE-544.md) | App not running smoothly on mac | 📝 triage |
| [747](solutions/ISSUE-747.md) | Windows: Background mode UIA actions steal foreground focus while takeover is disabled | 🧪 needs platform |
| [748](solutions/ISSUE-748.md) | Windows: WinCapture caches monitor layout at startup, causing stale bounds and NoTargetWindow after display rearrangement | 🧪 needs platform |
| [759](solutions/ISSUE-759.md) | Onboarding: "Configure manually" cannot pick DeepSeek | 🧪 needs platform |
| [762](solutions/ISSUE-762.md) | Have you considered making an iOS version for mobile phones? | 📝 triage |
| [769](solutions/ISSUE-769.md) | Plan with a Cursor subscription, and refuse until tool lockdown is proven | 📝 triage |
| [774](solutions/ISSUE-774.md) | Resume interrupted saved routines without repeating acknowledged actions | 📝 triage |
| [776](solutions/ISSUE-776.md) | CASK: brew install not working, attempts non-existing repository | 📝 triage |
| [793](solutions/ISSUE-793.md) | linux: a run whose first capture sent no frame exits 0 and says nothing | 🧪 needs platform |
| [797](solutions/ISSUE-797.md) | Windows MSI build fails when the checkout or CARGO_HOME path contains spaces | 🧪 needs platform |
| [800](solutions/ISSUE-800.md) | macOS: let the app-managed brain use the planner selected in config.toml | 📝 triage |
| [810](solutions/ISSUE-810.md) | the brain is not working | 📝 triage |
| [818](solutions/ISSUE-818.md) | Compare first-click accuracy and latency on the same synthetic frames across planners | 📝 triage |
| [820](solutions/ISSUE-820.md) | Linux GNOME Wayland: background mode never starts, the GlobalShortcuts portal says "An app id is required" | 🧪 needs platform |
| [825](solutions/ISSUE-825.md) | Doubao Seed on Volcengine Ark for screen planning and push to talk | 📝 triage |
| [829](solutions/ISSUE-829.md) | Use ACP agents as the planner (`acp:` provider, like `chatgpt:`) | 📝 triage |
| [831](solutions/ISSUE-831.md) | macOS (Apple M5, 26.6.2): menu-bar popover opens in drifting position, permissions re-prompted after granting, commands never execute | 🧪 needs platform |
| [832](solutions/ISSUE-832.md) | macOS feedback: "open XXX" fails instead of falling back to browser, and non-streaming models have high latency / low success rate | 📝 triage |
| [833](solutions/ISSUE-833.md) | Linux AppImage starts brain but native client exits without opening GUI | 🧪 needs platform |
| [837](solutions/ISSUE-837.md) | MCP observation and task queries can hang on an unresponsive brain control connection | 🔧 fixed here |
| [844](solutions/ISSUE-844.md) | macOS: single-app capture stops updating after moving the window to another display | 🧪 needs platform |
| [845](solutions/ISSUE-845.md) | macOS onboarding can get stuck on Checking after editing an API key and report a failed save as successful | 🧪 needs platform |
| [848](solutions/ISSUE-848.md) | Linux: screen capture fails on Kali GNOME Wayland with “no frame from the compositor yet..... | 🧪 needs platform |
| [853](solutions/ISSUE-853.md) | macOS menu-bar popover can hide the command field or push the footer off screen | 🧪 needs platform |
| [856](solutions/ISSUE-856.md) | Benchmark report commands drop custom timing settings | ✅ already fixed |
| [863](solutions/ISSUE-863.md) | Windows 11: Background and Private modes return off_target_window | 🧪 needs platform |
| [865](solutions/ISSUE-865.md) | `open "Google Chrome"wait 1000` accepted as a single app name | 🔧 fixed here |
| [875](solutions/ISSUE-875.md) | macOS feature request — show only the menu-bar icon while idle | 📝 triage |
| [883](solutions/ISSUE-883.md) | Apple not able to verify | 📝 triage |
| [884](solutions/ISSUE-884.md) | Add GitHub Copilot as a first-class planner provider | 📝 triage |
| [920](solutions/ISSUE-920.md) | Windows Installer Not Working | 📝 triage |
| [925](solutions/ISSUE-925.md) | Windows installer is not working | 📝 triage |
| [928](solutions/ISSUE-928.md) | a refused line stops the task with only "command failed or denied" | 🔧 fixed here |
| [929](solutions/ISSUE-929.md) | Instant commands: match common Simplified Chinese phrases | 🔧 fixed here |
| [932](solutions/ISSUE-932.md) | Explore ChatGPT plan sign-in for Live voice through Codex WebRTC v3 | 📝 triage |
| [939](solutions/ISSUE-939.md) | Windows Drive `type`: one-batch `KEYEVENTF_UNICODE` `SendInput` corrupts text in Win11 Notepad while returning `ok=true` | 🧪 needs platform |
| [952](solutions/ISSUE-952.md) | Instant commands: match common Urdu and Roman Urdu phrases (scroll, browser shortcuts, click) | 📝 triage |
| [955](solutions/ISSUE-955.md) | Benchmark comparisons treat unrecorded model frame counts as zero | 🔧 fixed here |
| [959](solutions/ISSUE-959.md) | Discussion: plan and act while the user is still speaking (app sessions) | 📝 triage |
| [965](solutions/ISSUE-965.md) | config: `_coerce(list[str])` preserves whitespace around commas | ✅ already fixed |
| [967](solutions/ISSUE-967.md) | Linux Wayland (Hyprland): AppImage exits with "error: no frame from the compositor yet" after selecting full screen | 🧪 needs platform |
| [974](solutions/ISSUE-974.md) | Brain shutdown waits for active local control requests | ✅ already fixed |
| [980](solutions/ISSUE-980.md) | Remote provider requests keep using an unavailable proxy after settings change | 🔧 fixed here |
| [984](solutions/ISSUE-984.md) | freefall | 📝 triage |
| [1000](solutions/ISSUE-1000.md) | doctor reports "All good" when a local model list has no usable IDs | 🔧 fixed here |
| [1004](solutions/ISSUE-1004.md) | Instant commands: match common Hindi and Hinglish phrases (scroll, browser shortcuts, click) | 📝 triage |
| [1017](solutions/ISSUE-1017.md) | Continuous Mandarin input can split a single command before its negation | 📝 triage |
| [1028](solutions/ISSUE-1028.md) | Port #298 and #322 rules to Rust safety gate (freefall-gate) | 🧪 needs platform |
| [1029](solutions/ISSUE-1029.md) | Attribution/license issue: 0X-42/open-skydive removes "Freefall contributors" from LICENSE | 📝 triage |
| [1048](solutions/ISSUE-1048.md) | brain prints "listening" before the bind; port clash with Docker Desktop | 🔧 fixed here |
| [1051](solutions/ISSUE-1051.md) | macOS: planner loops on open "App" + shortcut when target window is occluded (Background) or on a secondary display (Drive) | 📝 triage |
| [1052](solutions/ISSUE-1052.md) | a second command on the same line is silently dropped for move, drag, scroll and wait | 🔧 fixed here |
| [1061](solutions/ISSUE-1061.md) | Windows MSI launcher (freefall.cmd): trailing backslashes corrupt --text and quote-only or blank inputs fail | 🔧 fixed here |
| [1063](solutions/ISSUE-1063.md) | Instant commands: match common Bangla and Roman Bangla phrases | 📝 triage |
| [1079](solutions/ISSUE-1079.md) | You can’t open the application “Freefall” because it is not responding. | 📝 triage |
| [1084](solutions/ISSUE-1084.md) | Tor Browser and Mullvad Browser are not recognised as browsers | ✅ already fixed |
| [1086](solutions/ISSUE-1086.md) | sitemap.xml is missing published pages | 🔧 fixed here |
| [1090](solutions/ISSUE-1090.md) | gate.py secret scan hangs on long lines: quadratic EMAIL.finditer | 🔧 fixed here |
| [1092](solutions/ISSUE-1092.md) | instant type: curly-quoted text never matches `_quoted` | 🔧 fixed here |
| [1102](solutions/ISSUE-1102.md) | docs/llms.txt Pages list is missing what-leaves-your-computer and release-notes | 🔧 fixed here |
| [1105](solutions/ISSUE-1105.md) | Cannot able to run freefall brain in CMD | 📝 triage |
| [1112](solutions/ISSUE-1112.md) | Repo: add issue templates (bug report / feature request) encoding search-first | 🔧 fixed here |
| [1113](solutions/ISSUE-1113.md) | doctor --ping skips the configured Vercel AI Gateway model | 🔧 fixed here |
| [1117](solutions/ISSUE-1117.md) | please make for window and android also. | 📝 triage |
| [1132](solutions/ISSUE-1132.md) | Check local documentation links in pytest | 📝 triage |
| [1136](solutions/ISSUE-1136.md) | test(data_dir): fresh-home test sets HOME but Windows resolves home from USERPROFILE | 📝 triage |
| [1142](solutions/ISSUE-1142.md) | Linux: Background mode can't press GTK buttons under a non-English locale | 📝 triage |
| [1147](solutions/ISSUE-1147.md) | Release for Linux | ✅ already fixed |
| [1150](solutions/ISSUE-1150.md) | Instant commands: match common Brazilian Portuguese phrases | 📝 triage |
| [1155](solutions/ISSUE-1155.md) | Freefall v0.2.0 on Windows 11: no_target_app Error and Keyboard Input Not Working | 📝 triage |
| [1156](solutions/ISSUE-1156.md) | macOS keeps showing Listening when microphone audio stops arriving | 📝 triage |
| [1159](solutions/ISSUE-1159.md) | MCP status can report a stopped task as done after the brain process restarts | ✅ already fixed |
| [1164](solutions/ISSUE-1164.md) | MCP clients cannot tell a request for user input from a completed task | ✅ already fixed |
| [1167](solutions/ISSUE-1167.md) | Freefall.app crashes at launch on macOS 27.2 when built with Xcode's macOS 27.3 SDK (`Date >=` is missing at runtime) | 📝 triage |
| [1182](solutions/ISSUE-1182.md) | macOS headless Live can show Listening when the client has no microphone input | 📝 triage |
| [1185](solutions/ISSUE-1185.md) | Linux (Wayland): ScreenCast links by the portal's node id in a fresh PipeWire connection; with a webcam attached the stream links to the camera and the client reports "no frame from the compositor yet" | 🧪 needs platform |
| [1189](solutions/ISSUE-1189.md) | Bringing the Complete Freefall Desktop Experience to Windows 🔥 | 📝 triage |
| [1190](solutions/ISSUE-1190.md) | windows version is not even opening | 📝 triage |
| [1202](solutions/ISSUE-1202.md) | Local Model options are very limited | 📝 triage |
| [1207](solutions/ISSUE-1207.md) | Mic never starts: "Failed to create tap due to format mismatch" when the input device rate differs from the output (48 kHz in, 44.1 kHz out) | 🧪 needs platform |
| [1213](solutions/ISSUE-1213.md) | Windows v0.2.0: Cannot connect to the Brain – connection refused on port 8765 | 📝 triage |
| [1217](solutions/ISSUE-1217.md) | Every frame held with "can't check the focused field": system-wide AXFocusedApplication fails with -25204 while the front app answers | 🧪 needs platform |
| [1220](solutions/ISSUE-1220.md) | Local AI can still send screenshots to OpenAI | ✅ already fixed |
| [1225](solutions/ISSUE-1225.md) | Linux: 1920 px screenshots time out with local Ollama models | ✅ already fixed |
| [1226](solutions/ISSUE-1226.md) | KeyError: 'cmd_id' kills every task on Windows with the gemini provider (0.2.0) | 📝 triage |
| [1237](solutions/ISSUE-1237.md) | macOS: "Voice stays on this Mac: Live is off" error is misleading when an on-device speech model is selected | 🧪 needs platform |
| [1238](solutions/ISSUE-1238.md) | Support for Intel Macs (macOS x86_64) + Developer Help Wanted | 📝 triage |
| [1240](solutions/ISSUE-1240.md) | Freefall v0.2.0 on Windows 11: Private Mode Fails to Detect Visible Notepad Window | 🧪 needs platform |
| [1259](solutions/ISSUE-1259.md) | Linux AppImage: no screen capture on Hyprland (Wayland DMA-BUF frames not handled) | 🧪 needs platform |
| [1260](solutions/ISSUE-1260.md) | Windows: `freefall run --live` (Python CLI) posts macOS keycodes, mangles typed text, and confirm-gates every `type` | 🧪 needs platform |
| [1266](solutions/ISSUE-1266.md) | Windows 11 launch exits with “Windows.Graphics.Capture is not supported here | 🧪 needs platform |
| [1276](solutions/ISSUE-1276.md) | Add `OLLAMA_API_KEY` support: Bearer auth is implemented but not wired to the `ollama` vendor | ✅ already fixed |
| [1281](solutions/ISSUE-1281.md) | Add Roman Urdu and Urdu Hindi code switching voice command fixtures | 📝 triage |
| [1286](solutions/ISSUE-1286.md) | [Feature Request] Support local deployment of the decision model SingVL-S1-4B for on-premise decision-making to prevent privacy leakage | 📝 triage |
| [1287](solutions/ISSUE-1287.md) | Explore a fine-tuned decision model for speed | 📝 triage |
| [1292](solutions/ISSUE-1292.md) | Windows launcher: set /p splits task lines longer than 1023 characters | 🔧 fixed here |
| [1297](solutions/ISSUE-1297.md) | macOS, Private mode on System Settings: a sidebar click does nothing in Background (reported ok), is refused in Drive (no reason shown), and the task still ends "done" | 🧪 needs platform |
| [1307](solutions/ISSUE-1307.md) | macOS: single-app frame heartbeats stall on a quiet external display without moving the window | 🧪 needs platform |
| [1359](solutions/ISSUE-1359.md) | Drive mode drops the app connection; Live mode talks but never acts (v0.2.0) | 🧪 needs platform |
| [1374](solutions/ISSUE-1374.md) | A delayed Live disconnect reports an old error after a same-provider retry stops or fails | 📝 triage |
| [1440](solutions/ISSUE-1440.md) | The published v0.2.0 Windows MSI is missing three files, so the install has no entry point | ✅ already fixed |
| [1461](solutions/ISSUE-1461.md) | Decider: plug a local typed-decision model in over loopback HTTP (http: decider) | 📝 triage |
| [1462](solutions/ISSUE-1462.md) | Windows 11: v0.2.0 MSI installer closes before installation completes | 📝 triage |
| [1479](solutions/ISSUE-1479.md) | Source builds on macOS 13 (Swift 5.8 Command Line Tools) | 📝 triage |
| [1483](solutions/ISSUE-1483.md) | A reply cut at max_tokens runs its half-written last line | ✅ already fixed |
| [1492](solutions/ISSUE-1492.md) | Error: "Model not Found" | 📝 triage |
| [1495](solutions/ISSUE-1495.md) | Linux Wayland (niri): link fails with "no more input formats" because the format offer has no Video:modifier; DMA-BUF frames are never read | 🧪 needs platform |
| [1503](solutions/ISSUE-1503.md) | Lines after a rejected line in the same reply still run | 📝 triage |
| [1508](solutions/ISSUE-1508.md) | Mac Permission | 📝 triage |
| [1510](solutions/ISSUE-1510.md) | MCP: `freefall_observe` has no element table, and the Linux/Windows clients cannot stay connected for MCP control | 📝 triage |
| [1526](solutions/ISSUE-1526.md) | macOS: run Parakeet v3 with Core ML (Neural Engine) instead of ONNX on the CPU | 📝 triage |
| [1528](solutions/ISSUE-1528.md) | Feedback and Feature Suggestions for Freefall | 📝 triage |
| [1533](solutions/ISSUE-1533.md) | ChatGPT plan: `codex login` is ignored until the brain restarts | ✅ already fixed |
| [1546](solutions/ISSUE-1546.md) | Feature request: Support Gemini Decision 2 as a decision/pre-screening model | 📝 triage |
| [1565](solutions/ISSUE-1565.md) | Contributor coordination: how do we avoid duplicate PRs? | 📝 triage |
| [1573](solutions/ISSUE-1573.md) | Direct commands (`act` / MCP `freefall_act`) press Send and Confirm without asking when the decider is `local` | 📝 triage |
| [1578](solutions/ISSUE-1578.md) | Windows Version installed but its Not in Apps? Is this Malware? Sorry i am really confused now | 📝 triage |
| [1594](solutions/ISSUE-1594.md) | A Linux brain treats itself as macOS unless the client names a platform | 🔧 fixed here |
| [1597](solutions/ISSUE-1597.md) | macOS: fix Swift 6 concurrency warnings in Capture.swift and SpeechModel.swift | 🧪 needs platform |
| [1598](solutions/ISSUE-1598.md) | Custom voice and transcription engines: plug in the app you already use, plus a "give this to your agent" button | 📝 triage |
| [1600](solutions/ISSUE-1600.md) | macOS: configure a local HTTP proxy for ChatGPT plan users | 📝 triage |
| [1609](solutions/ISSUE-1609.md) | feat: optional outbound webhook/callback tool (as MCP client) in Live mode to wake external agents | 📝 triage |
| [1611](solutions/ISSUE-1611.md) | bench live sends audio before capture would finish and pads a short final packet | 📝 triage |
| [1612](solutions/ISSUE-1612.md) | macOS logs a switch to the on-device voice even when it skips fallback after a partial reply | 🧪 needs platform |
| [1617](solutions/ISSUE-1617.md) | mac 桌面 ui 显示有问题 | 📝 triage |
| [1620](solutions/ISSUE-1620.md) | 前排围观 | 📝 triage |
| [1626](solutions/ISSUE-1626.md) | Windows MSI: bundled Python 3.13.17 is the last 3.13 build python.org ships for Windows | 📝 triage |
| [1634](solutions/ISSUE-1634.md) | OpenAI Realtime Live mode sends unconditional response.create while a response may still be active | 📝 triage |
| [1637](solutions/ISSUE-1637.md) | Brain drops the current turn's command count when the planner stream fails | 📝 triage |
| [1642](solutions/ISSUE-1642.md) | macOS: No speech heard even if microphone is connected. | 🧪 needs platform |
| [1654](solutions/ISSUE-1654.md) | The error popup when I run the command in CMD | 📝 triage |
| [1661](solutions/ISSUE-1661.md) | Action-linked Evidence Selector for planner vision input | 📝 triage |
| [1662](solutions/ISSUE-1662.md) | macOS: Drive clicks in scoped Chrome fail with "command failed or denied" | 🧪 needs platform |
| [1663](solutions/ISSUE-1663.md) | macOS: Page Up reported twice but scoped Chrome README did not move | 🧪 needs platform |
| [1665](solutions/ISSUE-1665.md) | Windows: can't install the MSI file | 📝 triage |
| [1673](solutions/ISSUE-1673.md) | brain: resolve mypy type errors in src/freefall/ toward gating make ci-types | 📝 triage |
| [1679](solutions/ISSUE-1679.md) | lagging | 📝 triage |
| [1688](solutions/ISSUE-1688.md) | Open sky dive in rust! | 📝 triage |
| [1712](solutions/ISSUE-1712.md) | main issue | 📝 triage |
| [1713](solutions/ISSUE-1713.md) | v0.3.0 leak-scan flags the example path in the Windows prompt test | 🔧 fixed here |
| [1720](solutions/ISSUE-1720.md) | Parakeet v3 download fails: pinned Hugging Face revision 36f28a2 no longer exists (404) | 🔧 fixed here |
| [1726](solutions/ISSUE-1726.md) | macOS: element tree (ax.elements) is silently coupled to Private mode — Background-mode users get blind pixel-clicks with no signal | 📝 triage |
| [1727](solutions/ISSUE-1727.md) | macOS: using claude: instead of anthropic: makes the app override the configured model | 🔧 fixed here |
| [1729](solutions/ISSUE-1729.md) | Linux: --max-width 7680 can leave the brain without a frame on a 7680×2160 display | 🧪 needs platform |
| [1731](solutions/ISSUE-1731.md) | macOS: speech fallback can send a recording that was rejected as busy | 📝 triage |
| [1732](solutions/ISSUE-1732.md) | macOS: a second request submitted while connecting disappears from the Ask field and never runs | 🧪 needs platform |
| [1733](solutions/ISSUE-1733.md) | Windows and Wayland: a frame queued before a click can count as a change after it | 🧪 needs platform |
| [1734](solutions/ISSUE-1734.md) | Gemini Live skips the fallback model when the model name starts with models/ | 🔧 fixed here |
