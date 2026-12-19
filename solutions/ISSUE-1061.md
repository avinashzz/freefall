# Issue #1061 — Windows MSI launcher (freefall.cmd): trailing backslashes corrupt --text and quote-only or blank inputs fail

- Upstream: https://github.com/walidboulanouar/freefall/issues/1061
- Status: **fixed on this branch**

## Verdict

Reproduced by inspection of `clients/windows/packaging/freefall.cmd`: the
ask loop dropped every quote (`set "TASK=!TASK:"=!"`) and passed the raw
text, so (a) a trailing backslash swallowed the closing quote under
CommandLineToArgvW (`open C:\` arrived corrupted - exactly what
`std::env::args()` parses on Windows), and (b) blank or quote-only input
reached the client as an empty `--text`, which `parse_args` rejects with
'--text needs a non-empty request'.

Fixed on this branch (commit `672e8f4`):

- The `:ask` loop now escapes per character, mirroring the Windows parser:
  a pending backslash run is doubled when a quote or the end collects it,
  and each quote becomes `"` - so `open C:\`, `open "C:\Temp"` and
  `say "hi" & pause` all round-trip exactly.
- Emptiness is checked on the raw input (quotes stripped) before escaping,
  so `""` re-asks like a blank line instead of erroring.
- Tests: `tests/test_freefall_cmd.py` replays the loop's transform against a
  CommandLineToArgvW implementation for the tricky inputs, plus structural
  checks on the launcher text (cmd.exe itself cannot run here).

## Response draft

Both bugs are fixed in the launcher: tasks are now escaped the way
Windows' argument parser reads them (quotes survive, trailing backslashes
can't eat the closing quote), and blank or quote-only lines just ask again
instead of sending an empty --text. The escaping is covered by tests that
replay it through a CommandLineToArgvW implementation - but cmd.exe can't
run in our CI, so please try the Start-menu launcher on your machine with
`open C:\` and a quoted path ending in backslash and tell us what arrives.
