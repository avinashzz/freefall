"""Tests for LiveAgent target reference resolution in act() command lines."""

from __future__ import annotations

import asyncio
from io import BytesIO

from PIL import Image

from freefall.config import Config
from freefall.live.agent import LIVE_PROMPT, TOOLS
from freefall.live.resolve import Found
from freefall.server.session import Session
from freefall.types import Frame

FIXTURE = [
    dict(role="AXTextField", placeholder="Search", id="search-field", x=907, y=558, w=259, h=20),
    dict(role="AXButton", label="Search", id="search-button", x=1172, y=558, w=57, h=20),
    dict(role="AXButton", title="Jev result 1", id="result-1", x=907, y=612, w=90, h=16),
    dict(role="AXTextArea", title="Notes editor", x=100, y=200, w=400, h=200),
]


def _jpeg(w: int = 1280, h: int = 831) -> bytes:
    buf = BytesIO()
    Image.new("RGB", (w, h), "black").save(buf, "JPEG")
    return buf.getvalue()


def _session() -> Session:
    cfg = Config(provider="fake:scripted", decider="local", grounder="", live_provider="fake:fixture")
    s = Session(cfg)
    s.capabilities = {"ax.query"}
    s.ring.push(Frame(_jpeg(), 1280, 831, s.clock.now()))

    async def ax_query():
        return FIXTURE

    s.ax_query = ax_query
    return s


def test_text_commands_keep_at_refs_and_emails_verbatim():
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            found = await a.tool_find("Search button")
            assert found["ref"] == "t1"

            # Typing a word glued to @t1 (as in an address) or text mentioning @t1 / @"..." must not fail or substitute coordinates.
            for line in (
                'type "alice@t1"',
                'type "bob@t99, hi"',
                'type "ping @t1"',
                "type 'ask @\"Search button\"'",
                'say "Look at @t1"',
            ):
                resolved, err = await a._resolve_line(line)
                assert err is None, (line, err)
                assert resolved == line
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_drag_resolves_both_target_refs():
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            # Two inline @"..." descriptions in one drag line.
            resolved, err = await a._resolve_line('drag @"search field" @"Search button"')
            assert err is None, err
            assert resolved == "drag 1036 568 1200 568"

            # Two @tN refs in one drag line.
            resolved_refs, err_refs = await a._resolve_line("drag @t1 @t2")
            assert err_refs is None, err_refs
            assert resolved_refs == "drag 1036 568 1200 568"
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_point_resolves_target_refs():
    # point shows a place (Guide); its @tN and @"..." expand like a click's.
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            found = await a.tool_find("Search button")
            resolved, err = await a._resolve_line(f"point @{found['ref']}")
            assert err is None, err
            assert resolved == "point 1200 568"
            resolved, err = await a._resolve_line('point @"search field"')
            assert err is None, err
            assert resolved == "point 1036 568"
            resolved, err = await a._resolve_line('point @t1 "Press here, not @t2"')
            assert err is None, err
            assert resolved == 'point 1200 568 "Press here, not @t2"'
            # A point instruction is text: an @ inside it stays as written.
            resolved, err = await a._resolve_line('point "see @t1"')
            assert err is None, err
            assert resolved == 'point "see @t1"'
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_drag_rejects_ungrounded_destination_coordinates():
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            found = await a.tool_find("Search button")
            for bad in (f"drag @{found['ref']} 100 100", "drag 1200 568 100 100"):
                resolved, err = await a._resolve_line(bad)
                assert resolved is None, bad
                assert err is not None and "raw coordinates" in err, (bad, err)
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_live_scroll_uses_the_page_and_avoids_chrome_targets():
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            for line, expected in (
                ("scroll down", "scroll 640 415 0 600"),
                ("scroll up", "scroll 640 415 0 -600"),
                ('scroll @"page" 0 5', "scroll 640 415 0 600"),
                ('scroll @"tab" 0 5', "scroll 640 415 0 600"),
                ('scroll @"toolbar" 0 5', "scroll 640 415 0 600"),
                ('scroll @"text field" 0 5', "scroll 640 415 0 600"),
            ):
                resolved, err = await a._resolve_line(line)
                assert err is None, (line, err)
                assert resolved == expected, (line, resolved)

            # A ref can come from an earlier find call. Scrolling at a tab,
            # toolbar or text field must not leave the pointer on the chrome.
            for role in ("AXTab", "AXToolbar", "AXTextField"):
                ref = a._ref(Found(10, 20, role, "ax", 0, role=role))
                resolved, err = await a._resolve_line(f"scroll @{ref} 0 5")
                assert err is None, (role, err)
                assert resolved == "scroll 640 415 0 600", (role, resolved)

            # A real page control remains a valid scroll target.
            resolved, err = await a._resolve_line('scroll @"Search button" 0 600')
            assert err is None, err
            assert resolved == "scroll 1200 568 0 600"

            # A multiline text area can scroll itself; don't redirect it to the page.
            resolved, err = await a._resolve_line('scroll @"Notes editor" 0 600')
            assert err is None, err
            assert resolved == "scroll 300 300 0 600"

            # The old raw-coordinate escape hatch stays closed.
            resolved, err = await a._resolve_line("scroll 500 500 0 600")
            assert resolved is None and err and "raw coordinates" in err
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_live_prompt_and_act_tool_mention_open_and_visible_scrolling():
    assert 'open "App"' in LIVE_PROMPT
    assert 'open "https://example.com"' in LIVE_PROMPT
    assert "scroll down" in LIVE_PROMPT
    act = next(tool for tool in TOOLS if tool.name == "act")
    assert 'open "App"' in act.description
    assert "scroll down" in act.description


def test_live_scroll_reports_an_unchanged_screen(monkeypatch):
    monkeypatch.setattr("freefall.live.agent.SCROLL_VERIFY_S", 0.01)

    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live

            async def no_change(lines):
                return [lines[0] + " (ok)"]

            s.mode = "drive"  # dry-run Live intentionally has no visual effect to verify
            s.live_act = no_change
            result = await a.tool_act(["scroll down"])
            assert result["ok"] is False
            assert "did not change the screen" in result["error"]
        finally:
            await s.live_stop()

    asyncio.run(run())


def test_live_scroll_accepts_a_new_changed_frame():
    async def run():
        s = _session()
        await s.live_start()
        try:
            a = s.live
            before = s.ring.newest()
            s.ring.push(Frame(b"after", 1280, 831, s.clock.now() + 1))
            assert await a._scroll_changed(before)
        finally:
            await s.live_stop()

    asyncio.run(run())
