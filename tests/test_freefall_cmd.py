"""The Windows Start-menu launcher (clients/windows/packaging/freefall.cmd)
must hand the task to the client intact: quotes survive, backslashes before
them do not swallow the closing quote, and blank or quote-only input asks
again (#1061). cmd.exe cannot run here, so these tests replay the launcher's
escape loop against the argument rules Windows actually applies
(CommandLineToArgvW, which is what std::env::args() parses on Windows)."""

from __future__ import annotations

import re
from pathlib import Path

CMD = Path(__file__).resolve().parent.parent / "clients" / "windows" / "packaging" / "freefall.cmd"


def parse_windows_args(command_line: str) -> list[str]:
    """CommandLineToArgvW's rules for one program invocation: quotes toggle,
    a quote preceded by backslashes is literal when their count is odd, and
    2n backslashes before a quote collapse to n."""
    args: list[str] = []
    cur: list[str] = []
    in_quotes = False
    i, n = 0, len(command_line)
    pending_bs = 0
    started = False
    while i < n:
        ch = command_line[i]
        if ch == "\\":
            pending_bs += 1
            i += 1
            continue
        if ch == '"':
            cur.append("\\" * (pending_bs // 2))
            if pending_bs % 2:
                cur.append('"')
            else:
                in_quotes = not in_quotes
            pending_bs = 0
            i += 1
            started = True
            continue
        cur.append("\\" * pending_bs)
        pending_bs = 0
        if ch in " \t" and not in_quotes:
            if cur or started:
                args.append("".join(cur))
                cur, started = [], False
            i += 1
            continue
        cur.append(ch)
        started = True
        i += 1
    cur.append("\\" * pending_bs)
    if cur or started:
        args.append("".join(cur))
    return args


def launcher_transform(text: str) -> str:
    """Exactly what the .cmd's :escape_one loop builds: a pending backslash
    run is doubled when a quote (or the end) collects it, every quote is
    escaped, and the result is wrapped in quotes."""
    out: list[str] = []
    pend = ""
    for ch in text:
        if ch == "\\":
            pend += "\\"
        elif ch == '"':
            out.append(pend + pend + '\\"')
            pend = ""
        else:
            out.append(pend + ch)
            pend = ""
    out.append(pend + pend)
    return '"' + "".join(out) + '"'


def roundtrip(text: str) -> str:
    line = f"C:\\client.exe --text {launcher_transform(text)}"
    return parse_windows_args(line)[2]


def test_launcher_keeps_the_task_intact():
    for text in (
        "open C:\\",
        'open "C:\\Windows\\Temp\\"',
        'say "hi" & pause',
        "dir a\\\\",
        'a "b" c',
        "click the ^ button | or & more",
        "unicode \u00e9\u4e2d",
        "trailing quote end\\",
        'ends with backslash and quote \\"',
        'a\\\\"b',
        '"',
        '""',
    ):
        assert roundtrip(text) == text, repr(text)


def test_launcher_asks_again_on_blank_or_quote_only_input():
    """The emptiness check runs on the raw input, before escaping, so `""`
    re-asks like a blank line instead of sending an empty --text that the
    client refuses with '--text needs a non-empty request'."""
    src = CMD.read_text()
    assert 'set "CHECK=!TASK:"=!"' in src
    assert "if defined CHECK goto escape_task" in src
    assert re.search(r"if defined CHECK.*?\nendlocal\ngoto ask", src)


def test_launcher_escapes_like_the_windows_parser():
    src = CMD.read_text()
    assert ":escape_one" in src                                  # per-character loop
    assert 'set "NOQ=!CH:"=!"' in src                            # quote detection
    assert 'set "OUT=!OUT!!PEND!!PEND!\\""' in src               # doubled run + \"
    assert 'set "TASK=!OUT!!PEND!!PEND!"' in src                 # trailing run doubled
    # The old design dropped every quote and passed the raw text: gone.
    assert 'set "TASK=!TASK:"=!"' not in src
