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
| [837](solutions/ISSUE-837.md) | MCP observation and task queries can hang on an unresponsive brain control connection | 🔧 fixed here |
| [856](solutions/ISSUE-856.md) | Benchmark report commands drop custom timing settings | ✅ already fixed |
| [865](solutions/ISSUE-865.md) | `open "Google Chrome"wait 1000` accepted as a single app name | 🔧 fixed here |
| [928](solutions/ISSUE-928.md) | a refused line stops the task with only "command failed or denied" | 🔧 fixed here |
| [929](solutions/ISSUE-929.md) | Instant commands: match common Simplified Chinese phrases | 🔧 fixed here |
| [955](solutions/ISSUE-955.md) | Benchmark comparisons treat unrecorded model frame counts as zero | 🔧 fixed here |
| [965](solutions/ISSUE-965.md) | config: `_coerce(list[str])` preserves whitespace around commas | ✅ already fixed |
| [974](solutions/ISSUE-974.md) | Brain shutdown waits for active local control requests | ✅ already fixed |
| [1000](solutions/ISSUE-1000.md) | doctor reports "All good" when a local model list has no usable IDs | 🔧 fixed here |
| [1048](solutions/ISSUE-1048.md) | brain prints "listening" before the bind; port clash with Docker Desktop | 🔧 fixed here |
| [1052](solutions/ISSUE-1052.md) | a second command on the same line is silently dropped for move, drag, scroll and wait | 🔧 fixed here |
| [1063](solutions/ISSUE-1063.md) | Instant commands: match common Bangla and Roman Bangla phrases | 📝 triage |
| [1084](solutions/ISSUE-1084.md) | Tor Browser and Mullvad Browser are not recognised as browsers | ✅ already fixed |
| [1086](solutions/ISSUE-1086.md) | sitemap.xml is missing published pages | 🔧 fixed here |
| [1090](solutions/ISSUE-1090.md) | gate.py secret scan hangs on long lines: quadratic EMAIL.finditer | 🔧 fixed here |
| [1092](solutions/ISSUE-1092.md) | instant type: curly-quoted text never matches `_quoted` | 🔧 fixed here |
| [1102](solutions/ISSUE-1102.md) | docs/llms.txt Pages list is missing what-leaves-your-computer and release-notes | 🔧 fixed here |
| [1113](solutions/ISSUE-1113.md) | doctor --ping skips the configured Vercel AI Gateway model | 🔧 fixed here |
| [1132](solutions/ISSUE-1132.md) | Check local documentation links in pytest | 📝 triage |
| [1136](solutions/ISSUE-1136.md) | test(data_dir): fresh-home test sets HOME but Windows resolves home from USERPROFILE | 📝 triage |
| [1142](solutions/ISSUE-1142.md) | Linux: Background mode can't press GTK buttons under a non-English locale | 📝 triage |
| [1147](solutions/ISSUE-1147.md) | Release for Linux | ✅ already fixed |
| [1150](solutions/ISSUE-1150.md) | Instant commands: match common Brazilian Portuguese phrases | 📝 triage |
| [1159](solutions/ISSUE-1159.md) | MCP status can report a stopped task as done after the brain process restarts | ✅ already fixed |
| [1164](solutions/ISSUE-1164.md) | MCP clients cannot tell a request for user input from a completed task | ✅ already fixed |
