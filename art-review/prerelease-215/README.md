# Prerelease 215 — readable Trevor entrance

The first shot previously reduced Trevor's expression to a mostly blank
muzzle. A simplified generated face study supplies a readable brow, eyes,
nose and smile inside the existing face window. The second shot samples a
new larger face with separated eyes, nostrils and a stronger grin. Both shots
receive restrained interior fur shading from the entrance study.

The changes affect 67 native pixels in the distant entrance and 538 in the
near entrance. Hair, ears, silhouettes, body contours, hand contacts, gym,
palette, timing and PMG laugh are retained. All action poses are unchanged.
The production importer only installs selected actor regions; the generated
study backgrounds are not used.

- [PAL comparison](trevor-pal-comparison.png) and [animation excerpts](trevor-pal-playback.gif).
- [Native-grid comparison](native-comparison.png), using the source ink palette.
- [Source studies and prompts](../../assets/art/source/trevor-215/README.md).
- [Validation record](validation.json).

The paired PAL captures contain 72 samples across ticks 24000–24512,
25440–25952 and 26900–26920 in Atari800 7.2.1, PAL 1088XE, Altirra OS.
The GIF combines excerpts with shortened gaps; it is not a continuous recording
of the whole scene. Stereo POKEY output matched 10,376,280 aligned bytes against
214. All 300 bitmap comparisons and all 248 regression tests passed.

Only the two existing entrance bitmaps in slot 63 change: 36 packed bytes
within the far image at $4000–$49FF and 249 within the near image at
$4A00–$53FF. All other XEX segments and banks are byte-identical to 214.
The build retains 64 banks, 291 shared rows, 2,425 main-code bytes,
160 × 64 compositions and 192 displayed scanlines. Runtime memory and
overscan growth are zero. The physical AVG/Rambo machine has not been tested.

Hardware XEX: 1,029,948 bytes. SHA-256:
`5cce31e4cf3ce4d86bd51d3fa7c3880ecbb6722abd142779d84d5385f5ae4ec8`.
