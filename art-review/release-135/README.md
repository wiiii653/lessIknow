# Stereo release 135

Release 135 fixes the black horizontal line that appeared on the girl's
jacket during the opening ATARI ARENA profile walk. When pink sleeve pixels
matched the arena canopy in a single frame, the previous compositor treated
them as background and drew the canopy shadow over the sleeve. The compositor
now identifies jacket and lower body pixels using all 18 registered walk
frames. This also corrects small patches of arena ink around the same jacket.

The fix affects 74 native pixels across ten of the 18 walk frames. Compared
with release 134, the packaged XEX changes 34 bitmap bytes in expansion bank
slots 34–37. The 160 × 64 frames still fill 192 scanlines and use their
existing storage. The build uses 64 banks, 292 shared rows and 2,425 bytes
of main code.

[PAL before and after](jacket-pal-comparison.png) at tick 4096 in Atari800
7.2.1, PAL 1088XE, Altirra OS. Of 390 paired captures around the opening
sequence, differences occurred only while the profile walk image was visible,
including its last held frame at the cut. The full-track stereo POKEY
comparison matched 11,164,464 aligned bytes against release 134.
All 252 regression tests passed, including the jacket mask check and the
live display check for every walk frame.

The numbered XEX is 1,030,320 bytes. SHA-256
`5d50f1c922324d11a27376f76a01740946e55e82f69c36566396e79b735aca07`.
Physical verification of release 135 is pending.
