# Issue #1763 — A second command on the same line is silently dropped, or typed as text

- Upstream: https://github.com/walidboulanouar/freefall/issues/1763
- Status: **fixed on this branch**

## Verdict

Partly pre-fixed, now complete: `move ... click ...` and `wait ... click
...` were already refused with 'send one command per line' (the #1052
glued-command guard), but `press enter tab` still parsed as press-return
and dropped `tab` with no word said.

Fixed on this branch (commit `bd1035f`): the press handler now refuses a
non-annotation tail with 'send one command per line; join simultaneous
keys with +'. `press enter+tab` still parses as one combo, and a brain
annotation tail stays allowed. Test:
`tests/test_commands.py::test_press_extra_key_is_refused_not_dropped`.

## Response draft

Fixed: `press enter tab` is now refused with a clear reason instead of
silently pressing Return - join simultaneous keys with `+`
(`press enter+tab`) for the combo case. The move/wait examples were
already covered by the glued-command guard. Thanks for the full list of
shapes; each now either runs completely or says why it didn't.
