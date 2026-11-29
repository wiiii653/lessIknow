# Basketball hero review

[Comparison](hero-comparison.png) shows matched player-tick captures from
prerelease 209 above prerelease 211 for each pose pair. [Playback](hero-playback.gif)
contains 267 Atari800 samples, eight player ticks apart, encoded at 40 ms
per sample. It is a review animation, not a measurement of runtime frame rate.

Captured in Atari800 7.2.1, PAL 1088XE with Altirra OS. Stereo POKEY was
verified separately against prerelease 209. [Validation](validation.json)
records the XEX hash, memory totals, bitmap checks and audio comparison.
Physical AVG/Rambo playback remains pending.

The source illustrations were made with built-in imagegen. The images and
all prompts are preserved in [hero-210](../../assets/art/source/hero-210/README.md).
The new backboard is approximately 50 native pixels wide, previously 27.
Only bank 15 differs from 209. The static art allocation, ball paths, scene
timing and display dimensions remain unchanged.
