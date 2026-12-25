"""#2333: the start and hangover counters follow PCM chunk boundaries."""

import array
import math
import struct

import pytest

from freefall.audio import EnergyVAD

RATE = 16000


def tone(seconds, amp=8000.0, freq=440):
    n = int(RATE * seconds)
    return array.array("h", (int(amp * math.sin(2 * math.pi * freq * i / RATE)) for i in range(n))).tobytes()


def silence(seconds):
    return b"\x00\x00" * int(RATE * seconds)


def feed(pcm, chunk_ms):
    step = RATE * chunk_ms // 1000 * 2
    vad = EnergyVAD(rate=RATE)
    events = []
    for i in range(0, len(pcm), step):
        events.extend(vad.feed(pcm[i : i + step]))
    events.extend(vad.flush())
    return events


def test_a_60ms_tone_never_opens_a_90ms_utterance():
    """The same PCM must decide the same way at every chunk size: 60 ms of
    tone is under the default start_ms=90, so no utterance opens."""
    pcm = silence(0.5) + tone(0.06) + silence(1.0)
    for chunk_ms in (10, 20, 30, 40):
        kinds = [e.kind for e in feed(pcm, chunk_ms)]
        assert "start" not in kinds, (chunk_ms, kinds)


def test_a_120ms_tone_opens_at_every_chunk_size():
    pcm = silence(0.5) + tone(0.12) + silence(1.0)
    for chunk_ms in (10, 20, 30, 40):
        kinds = [e.kind for e in feed(pcm, chunk_ms)]
        assert "start" in kinds and "end" in kinds, (chunk_ms, kinds)


@pytest.mark.parametrize("offset_ms", (0, 10, 20))
def test_60ms_tone_offsets_never_open_at_any_chunk_size(offset_ms):
    pcm = silence((300 + offset_ms) / 1000) + tone(0.06) + silence(1.0)
    for chunk_ms in (10, 20, 30, 40):
        kinds = [e.kind for e in feed(pcm, chunk_ms)]
        assert "start" not in kinds, (offset_ms, chunk_ms, kinds)


def test_a_word_split_across_chunks_stays_in_the_utterance():
    """The utterance carries every byte fed while it was open, whatever the
    chunk boundaries were."""
    word1, word2 = tone(0.3, freq=440), tone(0.3, freq=880)
    pre = silence(0.6)
    pad = (4096 - (len(pre + word1) % 4096)) % 4096
    stream = pre + b"\x00\x00" * (pad // 2) + word1 + word2 + silence(1.2)
    events = feed(stream, 4096 // (RATE * 2 // 1000) // 1000 or 128)  # ~4096-byte frames
    ends = [e for e in events if e.kind == "end"]
    assert ends, [e.kind for e in events]
    assert word2[-3200:] in ends[-1].pcm


def _repro_pcm(rate, amp):
    k = rate // 1000
    tone = [round(amp * math.sin(math.tau * 500 * i / rate)) for i in range(90 * k)]
    return bytes(302 * k * 2) + struct.pack(f"<{len(tone)}h", *tone) + bytes(rate * 2)


def _repro_events(pcm, rate, ends):
    vad = EnergyVAD(rate=rate)
    sent = 0
    events = []
    for ms in ends:
        packet = pcm[2 * sent : 2 * ms * (rate // 1000)]
        sent += len(packet) // 2
        events.extend(vad.feed(packet, emit_speech=False))
    assert 2 * sent == len(pcm)
    return [(event.kind, event.pcm) for event in events]


@pytest.mark.parametrize("rate", (16000, 24000))
@pytest.mark.parametrize("amp", (0, 300, 4600))
def test_305ms_packet_split_has_identical_decisions_and_pcm(rate, amp):
    """The standalone #2333 repro must not depend on a feed boundary."""
    pcm = _repro_pcm(rate, amp)
    plain_ends = list(range(40, 1392, 40)) + [1392]
    cut_ends = plain_ends.copy()
    cut_ends.insert(7, 305)
    irregular_ends = plain_ends.copy()
    irregular_ends.insert(7, 305)
    irregular_ends.insert(22, 900)
    plain = _repro_events(pcm, rate, plain_ends)
    cut = _repro_events(pcm, rate, cut_ends)
    irregular = _repro_events(pcm, rate, irregular_ends)
    assert plain == cut == irregular
    if amp == 0:
        assert plain == []
    else:
        assert [kind for kind, _ in plain] == ["start", "end"]


def test_flush_discards_an_unopened_candidate_and_its_pre_roll():
    vad = EnergyVAD(rate=1000)
    stale = bytes((100, 32)) * 30
    fresh_chunk = bytes((200, 32)) * 30
    fresh = fresh_chunk * 3
    assert vad.feed(stale) == []
    assert vad.flush() == []

    # Thirty milliseconds of fresh audio is still below the 90 ms onset.  The
    # old candidate must not supply the missing credit or its PCM pre-roll.
    assert vad.feed(fresh_chunk) == []
    assert vad.feed(fresh_chunk) == []
    (start,) = vad.feed(fresh_chunk)
    assert start.kind == "start"
    (end,) = vad.flush()
    assert end.pcm == fresh


def test_short_frames_keep_onset_and_fresh_audio_after_flush():
    vad = EnergyVAD(rate=1000)
    chunks = [bytes((sample, 32)) * 5 for sample in range(18)]
    for chunk in chunks[:-1]:
        assert vad.feed(chunk) == []
    (start,) = vad.feed(chunks[-1])
    assert (start.kind, start.t) == ("start", 0.09)
    (end,) = vad.flush()
    assert end.pcm == b"".join(chunks)

    fresh = [bytes((200 + sample, 32)) * 5 for sample in range(18)]
    assert vad.feed(fresh[0]) == []
    events = vad.feed(b"".join(fresh[1:]))
    assert [event.kind for event in events] == ["start"]
    (end,) = vad.flush()
    assert end.pcm == b"".join(fresh)
