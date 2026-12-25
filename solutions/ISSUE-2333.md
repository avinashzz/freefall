# Issue #2333 — freefall

- Upstream: https://github.com/walidboulanouar/freefall/issues/2333
- Status: **fixed on this fork**
- Evidence: https://drive.google.com/file/d/1P5tYOmPvw4MQpYbdu6qqCaKNiG8uysXm/view?usp=drivesdk

## Verdict

EnergyVAD.feed decided voice/silence on the whole PCM frame: a chunk
containing a 60 ms tone plus silence had a level above threshold and was
counted in full, so the same PCM opened a start_ms=90 utterance with one
chunk size and not another. The first sub-frame attempt still restarted its
analysis grid at every feed boundary; the reporter's 305 ms split exposed
that remaining flip at amplitude 300 on both 16 and 24 kHz.

Fixed: `feed()` now carries incomplete PCM into stream-aligned 10 ms
analysis windows, rounded up to a whole PCM16 sample, and processes complete
windows in stream order. The partial tail is retained across calls and
drained by `flush()`. Start, hangover and noise-floor adaptation therefore
use the same window sequence regardless of packetization. Noise escape is
measured over fixed groups of three windows so a fan's short-term RMS
variation does not continually reset the steady-noise run.

A flush now also resets an unopened candidate and the active utterance's
onset counter, peak, pre-roll and escape state. This prevents old audio or
onset credit leaking into the next fresh stream while preserving the learned
noise floor and stream clock.

Regression coverage in `tests/test_vad_chunk_boundary.py` includes the
original 60 ms tone offsets, the exact 305 ms repro at 16/24 kHz and
amplitudes 0/300/4600, an additional irregular packet boundary, short-frame
onset PCM, pre-onset and post-onset flush reuse, and fresh-audio-only PCM.
Start/end event kinds and returned PCM match across those layouts.
`VADEvent.t` keeps the existing feed-end timestamp convention used by callers.

The exact standalone repro was run with `python3 -IBS`, fresh `EnergyVAD`
instances, PCM16 input and no flush before reading events. It reproduced the
old flip on main `3e3ff81` and old PR `266ad0e`; the fixed working tree
returned the same events and PCM for ordinary, cut and irregular layouts.
The generated image is system-generated offline output, not a screen photo.
Imported fixed `vad.py` SHA-256:
`786a7352892dc62e13c69ff8d68b916b09fbd4cc24d50c43ed964c073384c721`.

## Validation

- Focused VAD, audio, voice and Live selections pass.
- Randomized packet-layout checks: 600 comparisons, no event-kind or PCM
  differences.
- Full suite: 82 failures in safety/Windows policy groups; the clean baseline
  has the identical 82 failure names. No AST recursion internal error occurred
  in this run. These are pre-existing environment/baseline failures, not a
  claim of a green full suite.

## Response draft

Thanks @oatnayuy — I reran your exact standalone script with `python3 -IBS`, fresh EnergyVAD instances, PCM16 input, and no flush before reading events. I reproduced the old flip at amplitude 300 on both rates. The fixed working tree returns identical events and PCM for the ordinary and cut layouts (start 400 ms, end 920 ms).

System-generated offline evidence (not a screen photo): https://drive.google.com/file/d/1P5tYOmPvw4MQpYbdu6qqCaKNiG8uysXm/view?usp=drivesdk

The fix carries incomplete PCM into stream-aligned 10 ms analysis windows and drains the tail on flush. Flush also clears pending/active utterance state so fresh audio does not inherit old onset credit or pre-roll. Regression tests cover amplitudes 0/300/4600, irregular boundaries, short-frame onset PCM, and post-flush reuse. Imported fixed `vad.py` SHA-256: `786a7352892dc62e13c69ff8d68b916b09fbd4cc24d50c43ed964c073384c721`.
