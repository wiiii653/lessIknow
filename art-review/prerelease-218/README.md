# Prerelease 218 — kiss-style eye close-up

The launch/kiss girl's illustrated face supplies the style and identity
reference for a new full-screen eye master. Rounder brown irises surround
smaller pupils; tapered lashes and refined brows replace the former large
wedge-like lids. The lower lids and cheek planes are lighter and cleaner.
The unchanged four-ink runtime palette preserves her established skin tone.

All four phases share one master. The irises shift six native pixels left
or right inside fixed apertures. The blink imports only its two eyelid
windows, leaving hair, brows, cheeks and bridge byte-identical across phases.
The original phase selection and timing remain, including the moving PMG ball.

- [PAL before/after](eyes-pal-comparison.png) and [PAL animation](eyes-pal-playback.gif).
- [All four native frames](native-comparison.png), in the source conversion palette.
- [Source studies and exact prompts](../../assets/art/source/eyes-218/README.md).
- [Validation record](validation.json).

The comparison captured 104 paired PAL samples, ticks 39392–40140, in
Atari800 7.2.1, PAL 1088XE with Altirra OS. The GIF covers the first 97
samples at four-tick intervals. Its duration follows the capture clock;
it does not claim a new rendering rate. Stereo POKEY output matched
10,792,728 aligned bytes against 217. All 251 regression tests and 300 bitmap comparisons passed. Settled following-scene captures at
ticks 40152, 40168, 40184 and 40200 match 217 pixel-for-pixel.

Only 3,219 bitmap bytes change in slot 32, within the existing four images
at $4000–$67FF. All other prototype segments and banks are identical to 217.
The images remain 160 × 64, three scanlines per source row, filling the same
192-scanline picture. Their allocation remains 10,240 bytes. Resource use
stays at 64 banks, 292 shared rows and 2,425 main-code bytes, with zero new
runtime memory or overscan. The user confirmed physical playback of both
prerelease 218 and release 134. The exact test configuration was not specified.

Hardware XEX: 1,030,320 bytes. SHA-256:
`4cf89e59cb6b634bef8d7d87d84dcbc30fcd504affc540d954712a78f3a305a7`.
