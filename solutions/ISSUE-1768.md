# Issue #1768 — Curly quotes in typed text are turned into straight quotes

- Upstream: https://github.com/walidboulanouar/freefall/issues/1768
- Status: **fixed on this branch**

## Verdict

Confirmed: `_clean` translated smart quotes on the whole line before
parsing, so `type "It's „gut“"` was flattened to straight quotes
inside the text the user asked to type.

Fixed on this branch (commit `bd1035f`): straightening now runs only
outside double-quoted spans - dictation output outside quotes still
normalises, quoted type text keeps its curly quotes exactly. Test:
`tests/test_commands.py::test_curly_quotes_inside_type_text_stay_curly`.

## Response draft

Fixed: smart quotes are straightened only outside quoted text, so
`type "It's „gut“"` types the curly quotes you wrote while unquoted
dictation still normalises as before. The interaction with curly
*delimiters* (dictation wrapping a whole command) is unchanged.
