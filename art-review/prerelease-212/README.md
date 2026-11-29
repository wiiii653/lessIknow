# Backboard height and restored palette

[Comparison](hero-comparison.png) pairs matching PAL emulator captures from
211 and 212. [Playback](hero-playback.gif) contains 267 samples spaced eight
player ticks apart, encoded at 40 ms each. This is a review animation, not a
runtime frame-rate measurement.

The backboard now extends beyond the top edge of the graphic. Runtime
colors match prerelease 209. The approved 211 character artwork, court,
rim, net, animation and timing are retained, with bitmap changes restricted
to the board's top strip. No runtime memory was added.

Captured in Atari800 7.2.1, PAL 1088XE with Altirra OS. Stereo POKEY was
compared separately against 211. [Validation](validation.json) records the
build hash, bank diff and checks. Physical AVG/Rambo playback is pending.

The [source image and exact prompt](../../assets/art/source/hero-212/README.md)
were produced using built-in imagegen. Only the selected top strip is used
by the production converter.
