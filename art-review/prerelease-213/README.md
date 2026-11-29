# Backboard shatter review

[Comparison](shatter-comparison.png) pairs matching PAL captures from 212
and 213. [Playback](shatter-playback.gif) contains 48 samples spaced four
player ticks apart, encoded at 20 ms each. This is a review animation.

The pane first fractures outward from the impact, then opens into a jagged
hole and loses most of its glass. The frame, hoop, net and player remain
registered. Four missile channels draw twelve glinting fragments, with
ballistic motion and alternating widths. Their fifth-player white/cyan
palette replaces the old uniform flash.

## Validation

Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY. The stereo register
comparison matched 11,190,384 aligned bytes against 212; 300 bitmap
comparisons passed. Physical AVG/Rambo playback remains pending.
All 248 regression tests passed. The added tests cover each four-tick motion
step, three chips per missile channel, pane loss, the fixed rim and net, and
inactive-PMG writes with bounded publication. Settled next-scene captures at
ticks 23952, 23956 and 23960 match 212 pixel for pixel.

The continuous traces are [212](pal-trace-212.csv) and [213](pal-trace.csv).
Across 34 adjacent frame pairs at player ticks 23796–23932, visible missile
state changed 17 times before and 26 times after. The new trajectories have
37 four-tick steps, but the runtime still holds some frames, especially
while publishing the three new bitmap stages. This is not a claim of an
uninterrupted 50 Hz effect.

[Validation data](validation.json) records the exact build hash, bank diff
and storage. Only bank 15 changes. Its helper grows by 128 bytes to 2,932,
ending at $4B74, leaving 12 bytes before art at $4B80. New X trajectories
and glint colors use 185 bytes at $7F40–$7FF8, leaving seven tail bytes.
The separate four-byte gap at $7E3C–$7E3F remains. Total new bank usage is
313 bytes. No extra banks or framebuffers are allocated; bitmap payload,
shared rows and main-code size are unchanged.

The [fracture masks and prompt](../../assets/art/source/hero-213/README.md)
were created with built-in imagegen.
