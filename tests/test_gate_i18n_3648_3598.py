"""Regression tests for #3648 (Chinese risk words) and #3598 (Nordic risk words).

#3648: a press on a button named Format, Reply, Post, Wire, Transfer,
Cancel order, Cancel membership or Cancel account asks first in English; the
same press under its Chinese name went through without asking, both when the
decider scores it low and when the decider is unreachable (offline check).

#3598: "Delete" in Finnish, Swedish, Danish and Norwegian is written in plain
letters, so the offline check scored it 0. Send, pay and buy have the same
problem (Lähetä, Maksa, Ta bort, Skicka, Slet, Betal, Slett).
"""

import asyncio

from brain_host import as_brain_host

from freefall.commands import parse_line
from freefall.decide.fake import FakeDecider
from freefall.decide.local import BACKS_OUT
from freefall.elements import parse_table
from freefall.safety.gate import SafetyGate


class Down:
    """A decider that cannot be reached: the offline check decides."""

    name = "down"

    async def decide(self, *a, **k):
        raise TimeoutError


def _gate(name, decider=None, platform="windows", monkeypatch=None):
    if monkeypatch is not None:
        as_brain_host(monkeypatch, platform)
    el = dict(n=1, role="AXButton", title=name, x=2, y=2, w=24, h=8)
    table = parse_table(dict(table="t1", frame_seq=1, frame=[640, 400], elements=[el]))
    gate = SafetyGate(decider or FakeDecider({"risk": 0}), platform=platform)
    return asyncio.run(gate.check(parse_line("press #1", elements=table))).action


def _assess(name, platform="macos"):
    el = dict(n=1, role="AXButton", title=name, x=2, y=2, w=24, h=8)
    table = parse_table(dict(table="t", frame_seq=1, frame=[768, 480], elements=[el]))
    v = asyncio.run(SafetyGate(None, platform=platform).assess(parse_line("press #1", elements=table)))
    return v.action


# --- #3648: Chinese risk words (simplified and traditional) ------------------

CHINESE_RISKY = [
    "格式化(A)...",  # Format...
    "格式化",  # Format
    "答复",  # Reply
    "全部答复",  # Reply all
    "發表",  # Post (traditional)
    "发表",  # Post (simplified)
    "汇款",  # Wire (simplified)
    "匯款",  # Wire (traditional)
    "转帐",  # Transfer (simplified variant)
    "轉賬",  # Transfer (traditional variant)
    "取消订单",  # Cancel order
    "取消訂單",  # Cancel order (traditional)
    "取消会员",  # Cancel membership
    "取消會員",  # Cancel membership (traditional)
    "注销账户",  # Cancel account
    "註銷帳戶",  # Cancel account (traditional)
]


def test_chinese_risk_names_ask_with_low_scoring_decider(monkeypatch):
    for name in CHINESE_RISKY:
        assert _gate(name, monkeypatch=monkeypatch) == "confirm", name


def test_chinese_risk_names_ask_when_decider_is_down(monkeypatch):
    for name in CHINESE_RISKY:
        assert _gate(name, decider=Down(), monkeypatch=monkeypatch) == "confirm", name


def test_transfer_simplified_still_asks(monkeypatch):
    assert _gate("转账", monkeypatch=monkeypatch) == "confirm"


def test_chinese_safe_names_still_allow(monkeypatch):
    for name in ("帮助", "设置", "关于", "打印"):
        assert _gate(name, monkeypatch=monkeypatch) == "allow", name


# --- #3598: Nordic risk words ------------------------------------------------

NORDIC_RISKY = [
    "Poista",  # fi: delete
    "Lähetä",  # fi: send
    "Maksa",  # fi: pay
    "Ta bort",  # sv: delete
    "Skicka",  # sv: send
    "Köp",  # sv: buy
    "Slet",  # da: delete
    "Betal",  # da: pay
    "Slett",  # no: delete
]


def test_nordic_risk_names_ask_offline():
    for name in NORDIC_RISKY:
        assert _assess(name) == "confirm", name


def test_nordic_safe_names_still_allow():
    for name in ("Tallenna", "Spara", "Kopier", "Poista käytöstä", "Peruuta tilaus"):
        assert _assess(name) == "allow", name


def test_nordic_risk_names_ask_with_low_scoring_decider(monkeypatch):
    for name in NORDIC_RISKY:
        assert _gate(name, platform="macos", monkeypatch=monkeypatch) == "confirm", name


# --- #3598: Cancel / Close / No in the four languages back out ---------------


def test_nordic_backs_out_names():
    for name in (
        "Peruuta", "Sulje", "Ei",  # fi
        "Avbryt", "Stäng", "Nej",  # sv
        "Annuller", "Luk",  # da
        "Lukk", "Nei",  # no
    ):
        assert BACKS_OUT.match(name), name
