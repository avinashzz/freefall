"""Energy VAD with adaptive noise floor and hangover. Pure Python.

The utterance ends after `hangover_ms` of silence. A steady sound below the
speech level (a fan or a hum close to the mic) is not silence to an energy
gate, so on its own it would keep the utterance open until it stops or
`max_utterance_s`. Noise escape: once the sound after the speech has stayed
at least `noise_escape_db` under its loudest part and within
`noise_steady_db` of one level for `noise_escape_ms`, the utterance ends
anyway. Speech rises and falls by more than that from syllable to syllable,
so it is never taken for that noise.
A shorter hangover was measured and dropped: below 500 ms it cut off words
said after a short pause (docs/benchmarks.md, end-of-speech replay).
"""

from __future__ import annotations

import array
import math
from dataclasses import dataclass, field


def rms_dbfs(pcm: bytes) -> float:
    s = array.array("h")
    s.frombytes(pcm[: len(pcm) // 2 * 2])
    if not s:
        return -120.0
    acc = sum(x * x for x in s) / len(s)
    if acc <= 0:
        return -120.0
    return 20 * math.log10(math.sqrt(acc) / 32768.0)


@dataclass
class VADEvent:
    kind: str  # start | speech | end
    pcm: bytes = b""  # whole utterance so far (speech) or final (end)
    t: float = 0.0  # seconds since stream start


@dataclass
class EnergyVAD:
    rate: int = 16000
    margin_db: float = 12.0  # above the noise floor
    min_db: float = -45.0  # absolute floor for speech
    start_ms: int = 90  # speech needed to open
    hangover_ms: int = 500  # silence needed to close
    noise_escape_ms: int = 750  # steady noise this long after speech closes too (0: off)
    noise_escape_db: float = 10.0  # at least this far below the loudest speech
    noise_steady_db: float = 6.0  # and within this range of levels the whole time
    max_utterance_s: float = 20.0
    noise_db: float = -60.0
    _voiced_samples: int = 0
    _silent_samples: int = 0
    _steady_samples: int = 0  # how long the sound has been steady and quiet
    _steady_lo: float = 0.0  # the range of levels in that run
    _steady_hi: float = 0.0
    _peak_db: float = -120.0  # loudest chunk of this utterance
    _active: bool = False
    _buf: bytearray = field(default_factory=bytearray)
    _pre: list[bytes] = field(default_factory=list)
    _total_samples: int = 0
    # Analysis windows are aligned to the PCM stream, not to feed() calls.
    # Keeping the incomplete tail here makes a packet split harmless.
    _analysis: bytearray = field(default_factory=bytearray)
    _escape_frames: list[bytes] = field(default_factory=list)

    @property
    def _t(self) -> float:
        return self._total_samples / self.rate

    @property
    def _window_bytes(self) -> int:
        # Ten milliseconds, rounded up to a whole PCM16 sample. Rounding up
        # (rather than down at rates such as 22050) keeps the tail aligned
        # with the actual sample thresholds.
        return max(2, (self.rate + 99) // 100 * 2)

    def feed(self, pcm: bytes, *, emit_speech: bool = True) -> list[VADEvent]:
        """Process complete stream-aligned windows, retaining a partial tail."""
        if not pcm:
            return []
        self._total_samples += len(pcm) // 2
        self._analysis.extend(pcm)
        frames = []
        while len(self._analysis) >= self._window_bytes:
            frames.append(bytes(self._analysis[: self._window_bytes]))
            del self._analysis[: self._window_bytes]
        return self._process_frames(frames, emit_speech=emit_speech)

    def _process_frames(self, frames: list[bytes], *, emit_speech: bool) -> list[VADEvent]:
        events: list[VADEvent] = []
        speech: VADEvent | None = None
        started = False
        for frame in frames:
            samples = len(frame) // 2
            db = rms_dbfs(frame)
            thr = max(self.min_db, self.noise_db + self.margin_db)
            voiced = db > thr
            if not self._active:
                self._pre = (self._pre + [frame])[-10:]
                if not voiced:
                    self.noise_db = 0.95 * self.noise_db + 0.05 * db
                    self._voiced_samples = 0
                    self._peak_db = -120.0
                else:
                    self._voiced_samples += samples
                    self._peak_db = max(self._peak_db, db)
                if self._voiced_samples * 1000 >= self.start_ms * self.rate:
                    self._active = True
                    self._silent_samples = 0
                    self._steady_samples = 0
                    self._escape_frames = []
                    self._buf = bytearray(b"".join(self._pre))
                    if speech is not None:
                        events.append(speech)
                        speech = None
                    events.append(VADEvent("start", t=self._t))
                    started = True
                continue

            self._buf.extend(frame)
            if voiced:
                self._peak_db = max(self._peak_db, db)
            self._silent_samples = 0 if voiced else self._silent_samples + samples
            self._steady_frame(frame, voiced)
            escaped = self.noise_escape_ms > 0 and self._steady_samples * 1000 >= self.noise_escape_ms * self.rate
            if escaped:
                # That steady sound is the room now: the next request has to
                # rise above it, and the noise alone opens nothing.
                self.noise_db = max(self.noise_db, self._steady_hi)
            if emit_speech and not started:
                # Keep the snapshot for this feed even when this is also the
                # hangover frame: callers receive speech followed by end.
                speech = VADEvent("speech", bytes(self._buf), self._t)
            ended = (
                self._silent_samples * 1000 >= self.hangover_ms * self.rate
                or escaped
                or len(self._buf) / 2 / self.rate >= self.max_utterance_s
            )
            if ended:
                if speech is not None:
                    events.append(speech)
                    speech = None
                events.append(VADEvent("end", bytes(self._buf), self._t))
                self._reset_utterance()
                started = False
        if speech is not None:
            events.append(speech)
        return events

    def _reset_utterance(self) -> None:
        """Clear per-utterance state, but keep noise learning and the clock."""
        self._active = False
        self._voiced_samples = 0
        self._silent_samples = 0
        self._steady_samples = 0
        self._steady_lo = 0.0
        self._steady_hi = 0.0
        self._peak_db = -120.0
        self._buf = bytearray()
        self._pre = []
        self._escape_frames = []

    def utterance(self) -> bytes:
        """The open utterance so far (pre-roll included), or b"" between utterances."""
        return bytes(self._buf) if self._active else b""

    def _steady_frame(self, frame: bytes, voiced: bool) -> None:
        """Measure noise escape over fixed groups of stream-aligned frames.

        Ten-millisecond RMS values are enough for onset detection, but a fan
        can vary by more than the steady-level tolerance between adjacent
        frames. Grouping three frames keeps that measurement stable without
        making it depend on the caller's packet size.
        """
        if not voiced:
            return
        self._escape_frames.append(frame)
        target = self._window_bytes * 3
        if sum(len(item) for item in self._escape_frames) < target:
            return
        combined = b"".join(self._escape_frames)
        self._escape_frames = []
        self._steady(rms_dbfs(combined), True, len(combined) // 2)

    def _steady(self, db: float, voiced: bool, samples: int) -> None:
        """Track the run of quiet, steady sound (see the module doc). Silence
        neither extends nor breaks it: the hangover handles silence."""
        if not voiced:
            return
        if db > self._peak_db - self.noise_escape_db:
            self._steady_samples = 0  # speech-loud: not noise
            return
        lo, hi = min(self._steady_lo, db), max(self._steady_hi, db)
        if self._steady_samples and hi - lo <= self.noise_steady_db:
            self._steady_lo, self._steady_hi = lo, hi
            self._steady_samples += samples
        else:  # the first quiet chunk, or the level moved: a new run starts here
            self._steady_lo = self._steady_hi = db
            self._steady_samples = samples

    def flush(self) -> list[VADEvent]:
        """Drain the partial analysis window and close an open utterance.

        A flush also discards a candidate that never reached ``start_ms``.
        Otherwise its onset count, peak and pre-roll would leak into the next
        fresh stream.  The learned noise floor and ``_total_samples`` remain.
        """
        events: list[VADEvent] = []
        if self._analysis:
            tail = bytes(self._analysis)
            self._analysis.clear()
            events.extend(self._process_frames([tail], emit_speech=False))
        if self._active and self._buf:
            events.append(VADEvent("end", bytes(self._buf), self._t))
        self._reset_utterance()
        return events
