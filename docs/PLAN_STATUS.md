# Project Status

Reviewed 2026-11-29 against the development source and build artifacts.

## Final polish

The approved starting point for the graphics pass is source commit
`ce13d64` and the pre-polish development build listed below. Use `graphics-polishing` to integrate the
scene and shot branches in the [graphics polishing plan](GRAPHICS_POLISHING.md). Refine silhouettes and edges, shading, palette
consistency, and details that remain legible on the Atari.
Retain the approved poses, keyframes, character
proportions, shot framing and timing. Keep the existing native bitmap
dimensions, scanline repetition and palette-index format for each shot.
The scene sequencing, soundtrack, terminal and loader are outside this pass.

From the baseline source, keep a comparison copy before changing the art.
The exports contain native indexed bitmaps, character sprites, enlarged
previews and contact sheets. Use the manifests and the Makefile to trace a
frame back to its source in `assets/art/` or its generator in `tools/`.

```sh
make all review-assets PYTHON=/path/to/venv/bin/python
mkdir -p build/graphics-polish-baseline
cp build/hardware-dev.xex build/visual-prototype-dev.xex \
  build/visual-prototype-dev.json build/graphics-polish-baseline/
/path/to/venv/bin/python tools/dump_bitmap_assets.py \
  --source build/graphics-polish-baseline/visual-prototype-dev.xex \
  --output build/graphics-polish-baseline/bitmaps
/path/to/venv/bin/python tools/dump_character_frames.py \
  --output build/graphics-polish-baseline/characters
```

Review edited frames at native resolution and in motion in Atari800 on PAL
1088XE. Use `make check` for runtime regressions, check the generated JSON
for scanline-pool and bank usage, and compare the stereo POKEY trace with
the baseline hardware XEX. Prerelease 187 is the hardware loader reference
reported working on Atari 1088 Rambo with AVGCart. Record the exact XEX hash,
machine, memory expansion, video standard and stereo setup for future
physical playback checks.

## Release 135 profile walk correction

[Release 135](../releases/less-i-know-demo-release-135-stereo.xex) fixes the
black line across the girl's jacket in the first arena scene. A body mask
registered across all 18 walk frames keeps the arena canopy behind her
sleeve. Only the walk bitmaps in expansion bank slots 34–37 differ from
release 134. See the [PAL comparison and test notes](../art-review/release-135/README.md).
Release 134 remains the latest build confirmed on physical hardware.

## Release 134 hardware confirmation

[Release 134](../releases/less-i-know-demo-release-134-stereo.xex) packages
the graphics polish through prerelease 218 with the final card line
`REVERSING TUNNELS / PULSING RING`. The packaged difference from 218 is
11 bytes in the final card text. See the
[hardware test notes](../art-review/release-134/README.md) for the hash,
emulator evidence and physical test report. The user confirmed that both
release 134 and prerelease 218 work on hardware. The exact machine setup
and test coverage were not specified.

## Current development build

[Prerelease 218](../releases/less-i-know-demo-prerelease-218-stereo.xex)
refines the eye close-up using the launch/kiss girl's illustration as its
style and identity reference. Rounder irises, smaller pupils, tapered lashes,
cleaner brows and lighter lower lids improve the portrait. All four phases
share one registered face: the irises shift inside fixed apertures, while
the blink changes only the eyelid windows. The full-screen framing, original
four-ink palette, phase timing and PMG overlay remain.
[PAL comparison](../art-review/prerelease-218/eyes-pal-comparison.png) ·
[PAL animation](../art-review/prerelease-218/eyes-pal-playback.gif) ·
[Source and prompts](../assets/art/source/eyes-218/README.md) ·
[Validation](../art-review/prerelease-218/README.md)

Only bitmap data in slot 32, $4000–$67FF, changes: four 160 × 64 images,
10,240 bytes total, displayed over 192 scanlines. No runtime memory is added.
The build retains 64 banks, 292 shared rows and 2,425 main-code bytes; all
other prototype segments are identical to 217. All 251 regression tests and
300 bitmap comparisons passed. Atari800 PAL 1088XE stereo output matched 10,792,728 aligned POKEY
bytes against 217; 104 paired PAL samples cover the glance/blink sequence.
The user confirmed physical playback of prerelease 218.
The hardware XEX is 1,030,320 bytes, SHA-256
`4cf89e59cb6b634bef8d7d87d84dcbc30fcd504affc540d954712a78f3a305a7`.

### Graphics prerelease 217

[Prerelease 217](../releases/less-i-know-demo-prerelease-217-stereo.xex)
replaces the mixed sports-court markings and paving overlay in front of
ATARI ARENA with one paved pedestrian forecourt. Native rows 54–63 of the
shared plate change; the building, sign, curb and all higher artwork remain.
The walking scene uses a registered ground-level actor mask so court fragments
no longer remain between the girl's arm and body. All 18 walking views and
six story compositions use the same paving at their existing camera offsets.
[PAL comparison](../art-review/prerelease-217/arena-pal-comparison.png) ·
[PAL excerpts](../art-review/prerelease-217/arena-pal-excerpts.gif) ·
[Source and prompt](../assets/art/source/arena-217/README.md) ·
[Validation](../art-review/prerelease-217/README.md)

Only walking-art banks 33–37 change, alongside the regenerated unbanked story
scanline pool and its address references. The pool grows from 291 to 292 rows
and from 11,389 to 11,419 stored bytes (+30). Main code stays at 2,425 bytes,
with 64 banks and the existing 192-scanline picture. No extra overscan is used.
All 250 regression tests and 300 bitmap comparisons passed. Atari800 PAL
1088XE stereo output matched
10,863,504 aligned POKEY bytes against 216. All 32 paired PAL captures match
above the changed ground. Physical AVG/Rambo playback is pending.
The hardware XEX is 1,030,320 bytes, SHA-256
`6ea979ed812a6202979b734ecef56524bd0b764a3e698922a729f106276be3f2`.

### Graphics prerelease 216

[Prerelease 216](../releases/less-i-know-demo-prerelease-216-stereo.xex)
adds a repeating brightness swell to the restored spiral ring. Its existing
hue cycle continues while luminance rises to $0E and returns to the original
$08 early / $0A late baseline over 64 PAL frames. The ring shares its ink
with the spiral blade highlights, which brighten with it. The two base
colors, organic tunnel, PMG, bitmap geometry and scene timing remain unchanged.
[PAL comparison](../art-review/prerelease-216/ring-pulse-comparison.png) ·
[PAL animation](../art-review/prerelease-216/ring-pulse-pal.gif) ·
[Validation](../art-review/prerelease-216/README.md)

Only renderer code/data in slots 25–31 changes: $7C00–$7E1E, 543 bytes,
64 more per bank (448 total). No additional bank is used. The build retains
291 shared rows and 2,425 main-code bytes; every bitmap is identical to 215.
All 249 regression tests and 300 bitmap comparisons passed. Atari800 PAL
1088XE stereo output matched
10,629,648 aligned POKEY bytes against 215; 81 paired PAL captures
cover the pulse. Physical AVG/Rambo playback is pending.
The hardware XEX is 1,030,368 bytes, SHA-256
`070d11091fbe869d7f952c544b0a5ff14848d37553a4909fb7c2cc12abdcef8d`.

### Graphics prerelease 215

[Prerelease 215](../releases/less-i-know-demo-prerelease-215-stereo.xex)
refines Trevor's first two entrance shots. The distant face gains a readable
brow, eyes, nose and grin where the original sampling erased those features.
The near face has clearer eyes and a stronger smile; both actors gain interior
fur shading. The original gym, silhouette, door grips, body contours, hair,
ears, palette, timing, laughter and later action poses remain.
[PAL comparison](../art-review/prerelease-215/trevor-pal-comparison.png) ·
[PAL excerpts](../art-review/prerelease-215/trevor-pal-playback.gif) ·
[Sources and prompts](../assets/art/source/trevor-215/README.md) ·
[Validation](../art-review/prerelease-215/README.md)

The source changes affect 67 distant-shot pixels and 538 near-shot pixels.
Only the existing entrance images in slot 63, $4000–$53FF, differ from 214;
all other banks and code are byte-identical. Resource use remains 64 banks,
291 shared rows, 2,425 main-code bytes and 160 × 64 images displayed over
192 scanlines. There is no additional overscan or runtime memory.
All 248 regression tests and 300 bitmap comparisons passed. Atari800 PAL
1088XE stereo output
matched 10,376,280 aligned POKEY bytes against 214; 72 matched PAL captures
cover excerpts of both shots. Physical AVG/Rambo playback is pending.
The hardware XEX is 1,029,948 bytes, SHA-256
`5cce31e4cf3ce4d86bd51d3fa7c3880ecbb6722abd142779d84d5385f5ae4ec8`.

### Graphics prerelease 214

[Prerelease 214](../releases/less-i-know-demo-prerelease-214-stereo.xex)
restores the party version's expanding oval ring over the current spiral
blades. The ring uses release 058's original coordinates, phase and highlight
mask from source commit `4bf1644`; the polished blade highlights remain.
The organic tunnel, opaque centre, dark seams, PMG ball, palette and director
cuts are unchanged. The shared spiral retains the ring wherever that same
motif appears in the existing montage.
[PAL comparison](../art-review/prerelease-214/ring-pal-comparison.png) ·
[PAL playback](../art-review/prerelease-214/ring-pal-playback.gif) ·
[Validation](../art-review/prerelease-214/README.md)

Only bitmap bytes in slots 25–28 change, within $4000–$7BFF. The existing
160 × 96 frames still fill 192 scanlines. There is no allocation or runtime
code growth: 64 banks, 291 shared rows and 2,425 main-code bytes remain.
All 128 source frame/variant comparisons confirmed that changes only add
original party ring pixels; current highlights remain intact. The 300 bitmap
comparisons passed, and Atari800 PAL 1088XE stereo POKEY output matched
10,815,048 aligned bytes against 213. The full regression suite passed
248 tests. Eighty-one paired PAL captures cover ticks 12000–12320.
The hardware XEX is 1,029,948 bytes, SHA-256
`2cc5c19d79b522f8c9cf48ca780db0d2e207f47d752f071d5281869884075d92`.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 213

[Prerelease 213](../releases/less-i-know-demo-prerelease-213-stereo.xex)
turns the backboard break into a spreading star fracture, an opening jagged
hole and a mostly shattered pane. Four missile channels draw twelve glass
fragments. Their 37 ballistic positions are indexed every four player ticks;
alternating widths and an independent white/cyan fifth-player palette add
glints and a fading tail. The old flash on the player's uniform is removed.
The approved frame, rim, net, player artwork, scene palette and timing remain.
[PAL comparison](../art-review/prerelease-213/shatter-comparison.png) ·
[PAL playback](../art-review/prerelease-213/shatter-playback.gif) ·
[Validation](../art-review/prerelease-213/README.md)

Only slot 15 changes. Its helper uses 2,932 bytes at $4000–$4B73, growing by
128 bytes. New X trajectories and colors occupy 185 bytes at $7F40–$7FF8.
The three remaining gaps are $4B74–$4B7F (12 bytes), $7E3C–$7E3F (four)
and $7FF9–$7FFF (seven). Total growth is 313 bank bytes. The five complete
poses and three dribble patches are byte-identical to 212. The three fracture
patches retain their allocation; total bitmap data stays at 12,988 bytes.
The build retains 64 banks, 291 shared rows and 2,425 main-code bytes.

Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY matched 11,190,384
aligned register bytes against 212. All 300 bitmap comparisons passed.
All 248 regression tests passed, including the new glass motion, protected
rim/net and inactive-PMG publication checks. Settled next-scene captures at
ticks 23952, 23956 and 23960 match 212 pixel for pixel.
A continuous PAL trace recorded 26 missile-motion changes across 34 adjacent
frame pairs, up from 17 in 212; some frames still hold during bitmap updates.
The hardware XEX is 1,029,948 bytes, SHA-256
`f311d2ae81db1a0dc25b29637390c749fbd1c4522b3d4500f30af58296c220a2`.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 212

[Prerelease 212](../releases/less-i-know-demo-prerelease-212-stereo.xex)
extends the approved basketball backboard upward beyond the picture's top
edge and restores the pre-rework hero palette: black $00, wine $46, cyan
$9A and skin $2A. The new source contributes only native rectangle
X 108–157, Y 0–6. The rest of the approved artwork is retained.
[PAL comparison](../art-review/prerelease-212/hero-comparison.png) ·
[PAL playback](../art-review/prerelease-212/hero-playback.gif) ·
[Source and prompt](../assets/art/source/hero-212/README.md)

Only bank 15 differs from 211. All three dribble patches are byte-identical;
changes in the five full frames and three fracture patches are confined to
the board's top seven rows. The artwork still occupies 12,988 bytes at
$4B80–$7E3B. The build retains 64 banks, 291 shared rows, 2,425 main-code
bytes, 160 × 56 bitmaps displayed over 192 scanlines, the existing ball
paths and scene timing.

All 245 regression tests and 300 bitmap comparisons passed. Atari800 7.2.1,
PAL 1088XE with Altirra OS and stereo POKEY produced 10,892,088 identical
aligned register bytes against 211. A 267-sample capture covers the dribble,
dunk and fracture sequence.

The hardware XEX is 1,029,628 bytes, SHA-256
`a614991d33d047fd60e6237166a95a84a707b4289d4344a9fbd76b96e57331cb`.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 211

[Prerelease 211](../releases/less-i-know-demo-prerelease-211-stereo.xex)
reworks the basketball hero using the training scene's teal, violet and
warm skin palette, with the training and dancer illustrations as style
references. The new source poses retain the established action. Classifying
ink before sampling preserves clearer black features and uniform details.
The shared gym plate has lit violet windows and a backboard approximately
50 native pixels wide, compared with 27 previously. The fracture coverage
fits the larger glass while protecting the stationary rim and net.
[PAL comparison](../art-review/prerelease-211/hero-comparison.png) ·
[PAL playback](../art-review/prerelease-211/hero-playback.gif) ·
[Source art and prompts](../assets/art/source/hero-210/README.md)

Only slot 15 changes against 209. Its bitmap payload remains 12,988 bytes at
$4B80–$7E3B, with updated palette immediates in the existing helper.
The five 160 × 56 keyframes, three 44 × 28 arm patches and three 48 × 24
fracture patches retain their layout. The display is still 160 color clocks
by 192 scanlines. All 64 banks, 291 shared rows, 2,425 main-code bytes,
scene timing, overscan and PMG ball paths are unchanged. Credits source-ink
classification is explicitly fixed to its original palette.

The final Atari800 PAL 1088XE run with Altirra OS and stereo POKEY produced
10,790,784 identical aligned POKEY bytes against 209. The exported bitmaps
passed 300/300 comparisons. All 245 regression tests were validated across
the suite and follow-up runs, including the updated palette expectation.
A 267-sample PAL capture covers the dribble,
crouch, takeoff, dunk and glass break. Physical AVG/Rambo playback is pending.
The stereo hardware XEX is 1,029,628 bytes, SHA-256
`beeecc17512effa551189850095085e5c5f526bbbbc9b74c6cb3f7d273443456`.

### Superseded graphics prerelease 210

Prerelease 210 is the first package of this artwork. Bank comparison caught
an unintended credits palette conversion through the shared quantizer.
Prerelease 211 fixes that dependency and restores bank 53 byte for byte to
209. Use 211 for review. The immutable 210 XEX is retained with SHA-256
`bdf15fe492c6bee3e97c188beddf76e92f656cb089981e1e65327896300a096f`.

### Graphics prerelease 209

[Prerelease 209](../releases/less-i-know-demo-prerelease-209-stereo.xex)
uses the BUM/BAM hue order and two-PAL-frame color step for Trevor's laugh.
The rainbow runs through the bubble's growth and hold, its contraction and
the fading missile tail. The existing luminance curve keeps the black
lettering readable.
[PAL rainbow laugh](../art-review/prerelease-209/rainbow-laugh.gif)

Exactly 37 palette bytes in slot 49 change from 208. Direct execution
confirmed the GTIA hue across all 40 phases. Atari800 PAL captures at ticks
26960 and 27008 match 208 pixel for pixel. All 245 tests and 300 bitmap
comparisons passed. PAL 1088XE emulation with Altirra OS and stereo POKEY
produced 10,765,296 identical aligned register bytes against 208.
The stereo hardware XEX is 1,029,777 bytes, SHA-256
`a6b6769b0dcbb3f1be87432ad360f145900cc7cffb2ed801b0b992abf134ac91`.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 208

[Prerelease 208](../releases/less-i-know-demo-prerelease-208-stereo.xex)
gives each Trevor laugh 160 player ticks (about 0.8 seconds on PAL) and
extends readable lettering to 104 ticks. Each burst grows, holds, contracts
through two smaller apertures, then breaks into four fading missiles that fan
away from the original corners. The cues are spaced two beats apart within
each group so the tails finish. The final burst clears before the basketball.
[PAL playback](../art-review/prerelease-208/laugh-playback.gif)

The entrance helper now prepares inactive PMG before waiting for blanking.
It publishes the palette and overlay together at VCOUNT 124–127. A continuous
Atari800 PAL trace recorded 373 PMBASE changes over 390 consecutive frame
pairs inside the ten burst windows. The previous PMG page held in the
remaining 17 frame pairs. Captures at ticks 26960 and 27008 match 207 pixel for pixel.

Slots 49 and 63 contain the only changes. Slot 49 uses 1,231 bytes at
$4F20–$53EE and has 26 verified free bytes in the original gap. The build has
17,555 verified free bank bytes, 291 shared rows and 2,425 main-code bytes.
The stereo hardware XEX is 1,029,777 bytes, SHA-256
`74364b79f0f406511ccfb1fa2be78f20cef9f7d501ce43ae67fa09f19741bedc`.

All 245 tests and 300 bitmap comparisons passed. Atari800 7.2.1 with PAL
1088XE, Altirra OS
and stereo POKEY matched 10,888,344 aligned register bytes against 207.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 207

[Prerelease 207](../releases/less-i-know-demo-prerelease-207-stereo.xex)
reworks Trevor's laugh using the BUM/BAM impact style. The existing flash and
growth masks lead into an inked starburst. Three black glyphs sit over six
solid fifth-player missile columns for legibility. The eleven calls alternate
sides in short phrases and finish before the ball arrives. The effect reuses
the existing inactive PMG buffers and bounded publication window.
[PAL laugh preview](../art-review/prerelease-207/laugh-playback.gif)

The eye portrait previously included a black inset within its 160 × 64 bitmap.
All four phases now fill the 160 × 64 picture, displayed as 192 scanlines.
The contours are drawn on the destination grid, and all four phases retain
their timing and the moving PMG ball.
[PAL eye comparison](../art-review/prerelease-207/eyes-comparison.png)

Only slots 32 (four eye bitmaps) and 49 (laughter) change from 206.
The laughter helper is 656 bytes at $4F20–$51AF, reclaiming 504 bytes from
the earlier helper. Total verified free bank space is 18,130 bytes.
The main code remains 2,425 bytes and the shared pool remains 291 rows.
Scene timing, bank count and overscan are unchanged.

The hardware XEX is 1,029,287 bytes, SHA-256
`e1e5d529bb50f50188e7238ddb33247c3086adbdf9e4993a6ec7a940b8a9064f`.
All 244 tests and 300 bitmap comparisons passed. Atari800 PAL 1088XE, Altirra
OS and stereo
POKEY produced 10,999,944 identical aligned POKEY bytes against 206. Matched
captures confirm the first ball flight and BUM impact, and the return from the
portrait to the following montage shot.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 206

[Prerelease 206](../releases/less-i-know-demo-prerelease-206-stereo.xex)
applies the user's shoe corrections to the reclining boy: a fuller cuff,
alternating cyan lace pairs on the bent-leg shoe, and a connected lace/side
panel on the extended shoe. Resting details match the supplied screenshot on
the native grid; the lifted toe carries the same pattern along its tilted
upper. The current neon grid, body, face and magenta sole outlines are retained.
[Before/after shoe details](../art-review/prerelease-206/shoe-details.png) ·
[PAL playback](../art-review/prerelease-206/shoe-playback.gif) ·
[User reference and registration](../assets/art/reference/credits-shoes-206/README.md)

The resting portrait changes 35 native pixels, all confined to the shoes.
Only 31 packed bytes differ in loader slot 53, including the shoe patches.
The 24 × 10 animated patch remains 60 bytes per pose. Resolution, overscan,
main code (2,425 bytes), shared rows (291), timing and verified free bank space
(17,626 bytes) remain unchanged. The hardware XEX is 1,025,876 bytes, SHA-256
`ac9dbafc14d4b3aaabaa061be0b65d4300cae87f001120511aecd83a75309012`.

All 29 credits/finale tests and 300 bitmap bank comparisons passed. PAL 1088XE
captures cover the tap, greetings and closing orbit/fade (125 samples), using
Atari800 7.2.1, Altirra OS and stereo POKEY. Audio comparison with 205 yielded
10,966,176 identical aligned stereo POKEY bytes (approximately 3,054.7 emulated
seconds). Physical AVG/Rambo playback is pending.

### Graphics prerelease 205

[Prerelease 205](../releases/less-i-know-demo-prerelease-205-stereo.xex)
adds beat-staggered PMG laughter during Trevor's entrance. Two “HA!” words
launch at different times, arc outward, bounce and fade from cream through
gold into magenta. The distant shot uses small letters; the closer shot adds
elastic growth. Four players draw the letters and four missiles draw short
comic rays. Both portraits remain byte-identical, with the face kept clear.
Fifteen bursts follow the music clock and finish before the incoming ball.
[PAL animation](../art-review/prerelease-205/laugh-playback.gif) ·
[Stages and ball handoff](../art-review/prerelease-205/laugh-stages.png)

The effect occupies 1,160 bytes in loader slot 49 at `$4F20–$53A7`.
The previously verified `$4F17–$53FF` gap retains 97 free bytes (9 before the
helper and 88 after it). Slot 63 uses an entrance-only controller, replacing
unused entrance-bank impact code; the action-bank impact controllers are
unchanged. Only slots 49 and 63 differ from 204. The existing inactive PMG
buffers are prepared before a bounded `$D40B = 124..127` publication window;
no new framebuffers, banks or overscan are introduced. Main code remains
2,425 bytes, the shared-row count remains 291, and verified free bank space
is 17,626 bytes.

The hardware XEX is 1,025,876 bytes, SHA-256
`6feaa5cb1c3bf921df8f6b81c769bee7b46cbd8048a641074f27f0afbe510567`.
All 300 bitmap bank comparisons passed. Atari800 7.2.1, PAL 1088XE, Altirra OS
and stereo POKEY produced 11,207,808 identical aligned register bytes against
204 (approximately 3,122.0 emulated seconds). The animation contains 407 PAL
samples through entrance, close-up and the first ball/impact transition.
The full 243-test run passed 242 tests; the remaining legacy allocation test
still expected the reserved laugh block to be empty. After updating it to
verify the exact helper payload and surrounding zero bytes, all 10 cache and
laughter tests passed. No production code changed after the full run. Laughter
checks cover every burst, face clearance, intact portraits, incoming-ball
handoff, injected music NMIs, inactive PMG writes and bounded publication at
six raster start positions. Physical AVG/Rambo playback is pending.

### Graphics prerelease 204

[Prerelease 204](../releases/less-i-know-demo-prerelease-204-stereo.xex)
normalizes the training storyboard's screen coverage. Previously ImageMagick
resized the whole 944 × 1667 sheet to 160 × 192, including uneven black panel
gutters; only the close-up had a one-column matte workaround. All three shots
already used 160 × 64 native pixels, but their artwork did not fill equal bounds.

The converter now extracts three equal 936 × 547 artwork windows and samples
each independently to 160 × 64. Each native row still occupies exactly three
scanlines: all shots use the same 160-color-clock × 192-scanline picture, with
the same proportions and no added overscan. The obsolete close-up-only edge
patch is removed. Camera compositions, cuts, overlay positions and timing are
preserved. [Matched PAL shots](../art-review/prerelease-204/training-resolution-comparison.png)

Only bank 7 changes: the training atlas and the close-up overlay masks derived
from its pixels. The build retains 291 shared rows and 2,425 main-code bytes;
no new buffers or bank allocations are introduced. The hardware XEX is
1,025,801 bytes, SHA-256
`ca8a111d9536384dd8a4bc678f183a42f290fbf765d3fccdd6b1f0767e6d7710`.
All 239 tests and 300 bitmap bank comparisons passed. PAL 1088XE emulator
captures check all three shots at ticks 6100, 7100 and 8100. With Altirra OS and
stereo POKEY, 10,990,440 aligned register bytes match 203 (approximately
3,061.5 emulated seconds). Physical AVG/Rambo playback is pending.

A subsequent [whole-demo resolution audit](../art-review/resolution-audit-204/README.md)
checked all 299 asset geometries, 300 bank comparisons, 80 runtime bitmap
display lists and 82 PAL captures. No further fitting defect was found; no
production art or release binary changed for the audit.

### Graphics prerelease 203

[Prerelease 203](../releases/less-i-know-demo-prerelease-203-stereo.xex)
restores the original TRON-style cyan/magenta grid behind the credits and
greetings, replacing the staggered wooden court. The grid matches the renderer
before commit `241faf4` exactly. The refined character, contact shadow and both
shoe poses remain; all opaque character pixels compare identically with 202.
The shared closing portrait uses the same restored background.
[Matched PAL comparison](../art-review/prerelease-203/credits-comparison.png) ·
[Playback excerpts](../art-review/prerelease-203/credits-playback.gif)

Only bitmap bank 53 changes (222 bytes across the portrait and shoe patches).
The 160 × 64 resolution, overscan, timing and allocation are unchanged, with
291 shared rows and 2,425 main-code bytes. The hardware XEX is 1,025,684 bytes,
SHA-256 `a40adef2f07db7761b4c429bd78b7fec7a2edbef7c550815928d0cf8ce900920`.
All 237 tests and 300 bitmap bank comparisons passed. Matched Atari800 PAL 1088XE captures
cover credits, greetings, the shoe tap, closing orbit and fade. With Altirra OS
and stereo POKEY, 10,916,856 aligned register bytes match 202 (approximately
3,041.0 emulated seconds).
Physical AVG/Rambo playback is pending.

### Graphics prerelease 202

[Prerelease 202](../releases/less-i-know-demo-prerelease-202-stereo.xex)
repairs the raised girl's right eye (viewer-left) in the largest lift frame.
Three native pixels restore the pupil lost when sampling the illustrated
source. The existing upper lid, brow, face, pose and expression are retained.
All other frames and ribbon anchors compare identically with 201.
[Before (top) / after (bottom)](../art-review/prerelease-202/raised-eye-comparison.png)
shows the indexed artwork enlarged with nearest-neighbour sampling; this is
an asset preview, not an emulator capture.

Only two packed bitmap bytes change, in bank 10 at `$9FC9` and `$9FF1`.
The build retains 291 shared rows and 2,425 main-code bytes; allocation,
resolution, overscan and timing are unchanged. The hardware XEX is 1,025,641
bytes, SHA-256
`a9bab976fd4de1f847754f1eb33e1b08e9ccef4172b754963ce66326ed062565`.
All 237 tests and 300 bitmap bank comparisons passed. Atari800 with PAL
1088XE, Altirra OS and stereo POKEY produced 10,970,064 identical aligned
stereo register bytes against 201 (approximately 3,055.8 emulated seconds).
Physical AVG/Rambo playback is pending.

### Graphics prerelease 201

[Prerelease 201](../releases/less-i-know-demo-prerelease-201-stereo.xex)
replaces the girl's arrival profile with a generated face study reduced and
registered to the existing panorama. The 11 × 17 patch gives the eye, nose,
lips and chin distinct contours, with native-grid brow/lid/pupil cleanup.
It follows the original face offsets in all eighteen frames. Pixels outside
the patch are identical to 200, preserving long hair, body, clothing, arena,
rear-view hair and XL/XE lettering.
[Enlarged PAL face comparison](../art-review/prerelease-201/profile-detail.png) ·
[Full-frame comparison](../art-review/prerelease-201/profile-comparison.png) ·
[Panorama playback](../art-review/prerelease-201/profile-comparison.gif) ·
[Source and registration notes](../assets/art/source/arena-profile-201/README.md)

The hardware XEX is 1,025,641 bytes, SHA-256
`d25b80009fbc5dff7e5e39268cb7a3aefb0c368b222581f925ab6400b3d09740`.
The raw development XEX has SHA-256
`46dbe5704fccb4fae88be67f351d7fb02bbfe29fa0f6574ead07808ae78fa38e`.
Only panorama bitmap banks 33–37 differ from 200; their helper code is
unchanged. No new runtime patching is introduced: all eighteen frames remain
precomposed at 160 × 64. The build retains 291 shared rows, 2,425 main-code
bytes and 18,786 verified free bytes, with no additional overscan.

All 237 tests and 300 bitmap bank comparisons passed. Registration checks verify the face
layer and every pixel outside its rectangle across all eighteen frames.
Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY produced 6,609,312
identical aligned POKEY bytes against 200, covering the full track. The animated
comparison contains 72 matched PAL panorama samples; separate captures check
the following rear view. Physical AVG/Rambo playback is pending.

### Graphics prerelease 200

[Prerelease 200](../releases/less-i-know-demo-prerelease-200-stereo.xex)
corrects the girl's hair continuity in the ATARI ARENA encounter. The rear
views previously used a short bob while the arrival panorama showed long,
flowing hair. A generated rear-view study supplies only the replacement hair;
the original body, walking pose, clothes and placement remain underneath.
One 96 × 128 hair master drives the foreground view and the 48 × 64 distant
sprite, which is sampled into all three walk-away/doorway compositions.
Warm interior strands remain readable at distance, with a black outer outline.
[Matched PAL comparison](../art-review/prerelease-200/hair-comparison.png) ·
[Continuity through the cuts](../art-review/prerelease-200/hair-comparison.gif) ·
[Source and extraction notes](../assets/art/source/arena-hair-200/README.md)

The hardware XEX is 1,025,558 bytes, SHA-256
`88a8a0c655df5e3be5f6958c42009a4158d3ec131b8b1587368f76975a17af8e`.
The raw development XEX has SHA-256
`f8a0912a573aa007136f75c4570f7c2def327ebf57fd57a3eecd3ce4dff1d402`.
All 64 reconstructed bank images match 199. Changes are confined to the
encounter's shared base-RAM bitmap rows and row tables. The row pool contains
291 unique rows, occupying 11,389 stored bytes; main code remains 2,425 bytes
and verified bank free space remains 18,786 bytes. Scene compositions stay
160 × 64 with no extra banks, runtime buffers or overscan. The arrival panorama,
ATARI ARENA sign, boy's face, timing and other scenes are unchanged.

The full suite passed 235 of 236 checks. The remaining jacket-lettering check
assumed unobstructed letters; it now verifies the hair overlap and the surviving
visible lettering. That check and all four rear-art checks then passed. No
production code changed after the full suite run.
All 300 bitmap bank comparisons passed. The hair tests verify its extent at
both source scales and preserve every original pixel outside the overlay;
the historical rear-sprite references remain available. Atari800 7.2.1,
PAL 1088XE, Altirra OS and stereo POKEY produced 6,076,800 identical aligned
POKEY bytes against 199, covering the full track. Matched captures cover the
arrival reference, foreground pass, both walking distances and doorway.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 199

[Prerelease 199](../releases/less-i-know-demo-prerelease-199-stereo.xex)
reduces the basketball hero's skin brightness and softens his plum shadows.
The skin ink changes from $2C to $2A, matching the gym/credits luminance;
the plum shadow ink rises from $44 to $46. Black contours and teal remain
unchanged. These shared playfield inks also affect the court and arena surfaces.
[Matched PAL comparison](../art-review/prerelease-199/palette-comparison.png) ·
[Dribble and dunk excerpts](../art-review/prerelease-199/palette-comparison.gif)

The hardware XEX is 1,025,594 bytes, SHA-256
`978a2b0b1f790a438bd26371033014e158df2a87880489fab50fc5558c802462`.
The raw development XEX has SHA-256
`3c3001ab509aeaa38da1076695874bd3471e6aff251804bc54c4f498d57e5306`.
Exactly two bytes differ across the reconstructed banks: slot 15, $453B
($44 to $46) and $4545 ($2C to $2A). Every indexed bitmap, arm patch and
fracture patch is identical to 198. Instruction layout, timing and memory
allocations are unchanged: 289 shared rows, 2,425 main-code bytes and
18,786 verified free bytes, with no additional overscan.

All 15 basketball tests passed, including live palette writes, the complete
pose sequence and dribble registration. The full suite was not rerun for this
two-byte palette adjustment. Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo
POKEY produced 6,345,360 identical aligned POKEY bytes against 198, covering
the full track. The animated comparison contains 52 matched PAL samples.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 198

[Prerelease 198](../releases/less-i-know-demo-prerelease-198-stereo.xex)
refines Trevor's near entrance, forward punch and raised-fist artwork. Broad
fur highlights model the shoulders and forearms; chest, belly and fist shadow
planes add depth. Small knuckle highlights follow the existing hand contours.
The opposite-hand poses mirror the same refined art. Facial details, all black
contours, silhouette geometry, the distant entrance and backgrounds are preserved.
[Matched PAL comparison](../art-review/prerelease-198/trevor-comparison.png) ·
[Punch combination excerpt](../art-review/prerelease-198/trevor-comparison.gif)

The hardware XEX is 1,025,594 bytes, SHA-256
`e7b1ab6ddda3ba6ab1ba47e39bdb7ee68342ade4b6d310a4669268401b24d000`.
The raw development XEX has SHA-256
`434ee183bf00cd4062a49483b2695b957886485407ea0d73f4441065f1542e8b`.
All reconstructed bank differences are confined to the existing action bitmap
slots in banks 38–53 and the 2,560-byte near entrance at $4A00–$53FF in bank 63.
Runtime code, impact glyphs, ball contacts, palette and bank ownership are
unchanged. The build retains 160 × 64 compositions, 289 shared rows,
2,425 main-code bytes and 18,786 verified free bytes. Additional overscan is zero.

The full suite passed 234 of 235 checks. The remaining flight check compared
all pixels to historical v288 artwork; it now permits colored actor shading
while retaining that reference for backgrounds and black contours. It also
checks that every published bitmap is a complete current pose, allowing the
existing cached tunnel-phase cadence. The revised flight check passed across
five hits and nine flight ages. No production code changed after the full run.

The three source poses re-ink 351, 552 and 632 existing colored pixels.
A direct comparison verifies their facial regions, every black pixel and all
pixels outside the actor masks against 197. All 300 bitmap bank comparisons
passed. Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY produced
6,462,216 identical aligned POKEY bytes against 197, covering the full track.
The review includes 152 matched PAL captures across entrance, action and both
surrounding cuts, with 145 samples in the animated punch comparison.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 197

[Prerelease 197](../releases/less-i-know-demo-prerelease-197-stereo.xex)
refines the arena exterior in the first scene after the title. Inset glass
shadows and small reflections, shaded entrance piers and perspective paving
add depth to the existing building. The sign, clouds, building silhouette,
character artwork, poses, camera offsets and musical staging are preserved.
The treatment follows the original background through all eighteen panorama
frames and the six encounter compositions.
[Matched PAL comparison](../art-review/prerelease-197/arena-comparison.png) ·
[Arrival panorama excerpt](../art-review/prerelease-197/arena-comparison.gif)

The hardware XEX is 1,025,594 bytes, SHA-256
`208026ddb89247c1ca675cf41c75a2fd9f25798a9ac648599e2089fd766a7d28`.
The raw development XEX has SHA-256
`7e7d6bbdaa5c3e48e80e759e9c60178c131c716d042adbe71a871f5e1eb561e8`.
Changes occupy panorama banks 33–37 and the encounter's shared scanline
artwork/tables. The shared pool remains at 289 rows, main code at 2,425 bytes
and verified free space at 18,786 bytes. The existing 200 × 64 background is
cropped into the original 160 × 64 compositions. Palette, row repetition,
bank ownership and zero additional overscan remain unchanged.

The full suite passed 234 of 235 checks; the remaining check included the
old background in its character hashes. It now retains those historical hashes
with the original plate and separately verifies every visible distant-girl pixel
against the polished compositions. All three tests in that artwork module then
passed. No production code changed after the full suite run.
All 300 bitmap bank comparisons passed. Atari800 7.2.1, PAL 1088XE,
Altirra OS and stereo POKEY produced 6,710,472 identical aligned POKEY bytes
against 196, covering the full track. Matched captures cover the opening,
arrival, foreground pass, whistle and doorway; the animated comparison has
72 panorama samples. Character protection checks include the jacket pixels
that share the glass color and the original boy portrait regions.
Physical AVG/Rambo playback is pending.

### Graphics prerelease 196

[Prerelease 196](../releases/less-i-know-demo-prerelease-196-stereo.xex)
refines the montage eye close-up. Smaller pupils reveal the auburn irises;
warm reflected light and paired catchlight pixels give the glance more depth.
Temple planes, short cheek accents and closed-lid shading model the face.
The swept blonde hair, eye contours, brow placement, framing and four-phase
animation remain in place.
[Matched PAL comparison](../art-review/prerelease-196/eyes-comparison.png) ·
[Full close-up excerpt](../art-review/prerelease-196/eyes-comparison.gif)

The hardware XEX is 1,025,722 bytes, SHA-256
`bcafe7589d3bfb0604c09ea45605091aa13a3225a451218c94b287e0f6ba0dff`.
The raw development XEX has SHA-256
`3a284bbb97330f8fd837cce2dabee79096a0150d29d349f0a4c93ab96543c6e2`.
Only the four 2,560-byte eye bitmaps in bank 32 differ from 195; the rest
of that bank, including its helper code, is identical. The 160 × 64 grid,
four-color palette, three-scanline row repetition and zero additional overscan
are unchanged. The build retains 289 shared rows, 2,425 main-code bytes
and 18,786 verified free bytes.

All 234 tests and 300 bitmap bank comparisons passed. Atari800 7.2.1, PAL 1088XE,
Altirra OS and stereo POKEY produced 4,272,048 identical aligned POKEY bytes
against 195, covering the full track. The playback comparison contains
190 matched PAL frame captures through the complete eye window; additional
captures cover both surrounding cuts. Physical AVG/Rambo playback is pending.

### Graphics prerelease 195

[Prerelease 195](../releases/less-i-know-demo-prerelease-195-stereo.xex)
restores the pre-polish profile and front-solo gym backgrounds from `ce13d64`
while retaining the polished dancer graphics. The original window outlines,
scrolling grid floor and front perspective court return. The actor renderer,
source artwork, hand anchors and authored scene/pose timeline are unchanged.
[Matched PAL comparison](../art-review/prerelease-195/dance-comparison.png) ·
[Playback excerpts](../art-review/prerelease-195/dance-comparison.gif)

The hardware XEX is 1,025,722 bytes, SHA-256
`2fbe411b067ab65dfd6903d21404075cdb2215ef114f97ce8762a362a35ccd57`.
The raw development XEX has SHA-256
`9ad23f4696f4ebdd63f7b7f477e9e2d1261aefb78b961d57404476268dd3188d`.
Reconstructed banks 8–13, 16 and 46–48 differ from 194. The first solo
midpoint uses shorter LZ matches to fit before the director at $6E20;
the allocator now explicitly guards that boundary. Existing bank allocations,
160 × 64 bitmaps, 289 shared rows and 2,425 main-code bytes are retained.
The manifest reports 18,786 verified free bytes. Additional overscan is zero.

All 234 tests and 300 bitmap bank comparisons passed.
Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY produced
6,574,752 identical aligned POKEY bytes against 194, covering the full track.
There are 104 matched captures across profile, trio, solo and lift, including
99 samples in the playback comparison. A frame trace through both dance scenes
shows identical scene and selected-pose values. Background compression changes
seven solo callback snapshots and slightly changes bitmap publication cadence;
this is not a claim of cycle-identical rendering. Profile, trio and lift
publication intervals match 194. Physical AVG/Rambo playback is pending.

### Graphics prerelease 194

[Prerelease 194](../releases/less-i-know-demo-prerelease-194-stereo.xex)
corrects the credits background after the user rejected its sparse pink
dashes. Connected plank courses, staggered end joints and short reflections
restore a readable wooden court around the boy. Both shoe patches use the
same floor. All opaque figure pixels in both poses match 193.
[Matched PAL comparison](../art-review/prerelease-194/credits-comparison.png) ·
[Playback excerpts](../art-review/prerelease-194/credits-playback.gif)

The hardware XEX is 1,025,062 bytes, SHA-256
`7bdfde428f77e200fad7770dc8f9446559518767e3dfdd2ad2ab71009d3123ee`.
The raw development XEX has SHA-256
`8a90bf03388447520f3b9ba802b5e13160a5cad4d64956fa9af55bc0786c5225`.
Only bank 53 differs from 193 among the 64 reconstructed bank images.
The 2,560-byte portrait and two 60-byte shoe patches retain their allocations.
The manifest reports 289 shared rows, 2,425 main-code bytes and
18,997 verified free bytes. Additional overscan is zero.

All 234 tests and 300 bitmap bank comparisons passed. Atari800 7.2.1, PAL 1088XE,
Altirra OS and stereo POKEY produced 4,013,280 identical aligned POKEY bytes
against 193, covering the full track. The matched captures cover credits,
greetings, the shoe tap, the closing orbit and fade.
Physical AVG/Rambo playback of 194 is pending.

### Graphics prerelease 193

[Prerelease 193](../releases/less-i-know-demo-prerelease-193-stereo.xex)
fixes the dribbling arm separating from the fixed body. Fitting each generated
pose by its full silhouette had shifted the shoulder and knee inside the
44 × 28 patch. The corrected compositor registers the low-palm arm to the
base shoulder, extracts its connected arm pixels, and uses the base torso
and knee in every phase. A regression test checks body landmarks inside
the patch and the skin connection across the fixed shoulder seam.
[Matched PAL loop](../art-review/prerelease-193/dribble-comparison.gif) ·
[Four-pose comparison](../art-review/prerelease-193/dribble-registration.png)

The stereo hardware XEX is 1,024,599 bytes, SHA-256
`6bdb9959138c4da639771393718f03375ff735665535977c858ca573442084b5`.
The raw development XEX has SHA-256
`98de4c126b5988d04cc07b97593faac46ebf50f02af89699e751013d5a3f7eba`.
Only 197 bytes differ among the 64 reconstructed bank images, all in slot 15
at $7740–$7AD1 within the three arm patches. The manifest remains at
289 shared rows, 2,425 main-code bytes and 18,997 verified free bytes.

All 234 tests and 300 bitmap bank comparisons passed. Atari800 7.2.1 in PAL 1088XE mode,
Altirra OS and stereo POKEY produced 6,552,864 identical aligned POKEY bytes
against 192, covering the full track. The review loop contains 188 matched
PAL frame captures. Physical AVG/Rambo playback of 193 is pending.

### Graphics prerelease 192

[Prerelease 192](../releases/less-i-know-demo-prerelease-192-stereo.xex)
refines the shared credits, greetings and closing portrait using the original
resting pose and the approved basketball character as illustration references.
Broader jersey folds and coverage-based reduction preserve the black facial
and clothing lines at 160 × 64. The floor has fewer seams and a contact shadow.
The resting and lifted sneaker are converted from the same illustration.
[Matched PAL captures](../art-review/prerelease-192/credits-comparison.png) ·
[Animated PAL excerpts](../art-review/prerelease-192/credits-playback.gif)

The hardware XEX is 1,024,599 bytes, SHA-256
`0e8512fc74ed26459fad2e532f6a6d2a3eb3df5d9a60c2e47456aac010d743b9`.
The raw development XEX has SHA-256
`d83957c9e6f9f4dccca02285ee62c2837dda946c4510bd37a8f207b91ad0d166`.
Only slot 53 differs from 191 among the 64 reconstructed bank images.
The portrait uses the existing 2,560-byte allocation at $4A00–$53FF.
The shoe helper retains its code layout and ends at $5FAA, with its two
60-byte patches at $5F32–$5FA9. The manifest still reports 18,997 verified
free bytes, 289 shared rows and 2,425 bytes of main code. Additional overscan
is zero.

All 233 tests and 300 bitmap bank comparisons passed. Atari800 7.2.1, PAL 1088XE,
Altirra OS and stereo POKEY produced 6,645,168 identical aligned POKEY bytes
against 191, covering the full track. All 132 matched capture footers were
pixel-identical to 191. The review GIF contains 125 verified frames from the
credits, greetings and closing fade, with labels indicating the excerpts.
Physical AVG/Rambo playback of 192 is pending.
[Source images, prompts and conversion notes](../assets/art/source/credits-192/README.md)

### Graphics prerelease 191

[Prerelease 191](../releases/less-i-know-demo-prerelease-191-stereo.xex)
develops the user-approved dribble illustration into the full basketball
sequence. The boy wears a cyan jersey against a wine-colored gym. The eight
generated pose illustrations share his dark swept hair and face reference.
They are registered to the existing stage extents and ball contacts. A common
head and body are used for all four dribble phases outside the arm patch.
The backboard cracks in three stages.
[Matched PAL captures](../art-review/prerelease-191/hero-comparison.png) ·
[Animated PAL excerpt](../art-review/prerelease-191/hero-playback.gif)

The stereo hardware XEX is 1,025,108 bytes, SHA-256
`d10ac2a572a3a539fbcd446d1cfa9a80112a3d4ebfa258db49ef82362bc07c8c`.
The raw development XEX has SHA-256
`abd6e34818443e3bbc547d0da93b94f120c5b6439b6d784495bb898e2d183e5a`.
Only slot 15 differs from 189 among the 64 reconstructed bank images.
Its five 160 × 56 keyframes, three 44 × 28 arm patches and three 48 × 24
glass patches occupy the existing 12,988 bytes at $4B80–$7E3B. Three palette
operands select $44/$9A/$2C. The manifest reports 18,997 verified free bytes,
289 shared rows and 2,425 main-code bytes. Additional overscan is zero.

All 233 tests and 300 bitmap bank comparisons passed. Atari800 7.2.1 in PAL 1088XE mode
with Altirra OS supplied the review captures. The full-track stereo check
matched 3,956,688 aligned POKEY bytes against 189. Physical AVG/Rambo
playback of 191 is pending. The high-resolution illustrations are available
with their built-in ImageGen prompts and conversion notes in
[the production source directory](../assets/art/source/hero-191/README.md).

### Graphics prerelease 189

[Prerelease 189](../releases/less-i-know-demo-prerelease-189-stereo.xex)
carries the lead dancer's swept forelock, tapered upper lids and arched
brows into the eye close-up. Its skin ink ($2C) matches the arena and
ribbon portraits throughout the glance and blink. The closing portrait
restores the arena boy's fringe and brows on the tilted head. A short
black stroke closes a floor seam that showed through his hair.
[Character references in PAL playback](../art-review/prerelease-189/face-continuity.png)

The hardware XEX is 1,023,468 bytes, SHA-256
`ec242f6d16dcd7fbee76b8f36fecc7af51813f2b15d7d122b403ce9729a9254f`.
The raw development XEX has SHA-256
`8ef5240f1c04c01ea8724ae4cd1e6daea787e515adc5c50ebab9790fa4ae87e2`.
Compared with 188, only logical slots 32 (eye frames and palette writer)
and 53 (credits and final-shot portrait) have different bank images.
The smaller eye renderer frees 241 bytes in slot 32. The manifest reports
18,997 verified free bytes, 64 allocated banks, 289 shared rows and
2,425 bytes of main code. All 233 tests and 300 bitmap bank comparisons
passed. Atari800 7.2.1 PAL 1088XE with Altirra OS and stereo POKEY produced 6,475,968 identical aligned POKEY bytes against
188, covering the full track. Physical playback of 189 is pending.

### Rejected graphics prerelease 190

Prerelease 190 and its review captures are retained as historical artifacts.
Its XEX SHA-256 is
`7f3443a0ab09b078dc6b8407a5a2d51acc84c19cbb504ad90213e00ca2b2fcf9`.
The automated checks covered execution and memory integrity, and did not
establish that the redraw met the artistic brief. The prior claims of preserved
character proportions and facial continuity were overstated.

### Graphics prerelease 188

[Graphics prerelease 188](../releases/less-i-know-demo-prerelease-188-stereo.xex)
is 1,023,349 bytes. Its SHA-256 is
`9f907d016cbb01bd1b5fae2ddb39d03a29ea388477679efaefe3248179ed1644`.
The 1,107,934-byte raw development XEX has SHA-256
`705bb7f4c4ef2f0e7251b67e213d3f453b383aaeb920cb26ebbc695ee1782159`.

The profile dancer passes a bank of high windows. The solo uses the same
lighting from the front, with the central bay in shadow. Warm shadows separate
hair and limbs in both shots. Spiral highlights follow the turning blades.
The two banana motifs gain curved shading inside the original outlines.
The four eye portraits share inked lid contours, tapered brows and a nose
bridge. In the credits and final shot, staggered court boards and a contact
shadow ground the resting figure. [Animated dance comparison](../art-review/prerelease-188/dance-comparison.gif)
· [Matched PAL captures](../art-review/prerelease-188/pal-comparison.png)

**Memory.** The 64 banks, 2,425 bytes of main code and 289 shared rows match
the pre-polish build. Changed logical slots are 8–13 (dance), 16 (midpoint),
17–24 and 55–62 (bananas), 25–28 (spiral), 32 (eyes), 38–45 (profile actor),
46–48 (solo midpoints), and 53 (closing portrait). The four solo midpoints
use 131 additional compressed bytes. The stream in slot 16 still ends before
the director at $6E20. In slots 46–48, the verified free tails now start at
$4DF3, $4DD0 and $4DEE respectively and end at $5400 exclusive.
The allocator reports 18,756 verified free bytes, down 115 from the baseline.
Framebuffer, PMG and overscan dimensions are those in the [polish plan](GRAPHICS_POLISHING.md).

**Validation.** All 233 tests passed on the integrated build. Playback
checks used Atari800 7.2.1, PAL 1088XE, Altirra OS and stereo POKEY. The hardware XEX produced 6,547,536 identical aligned stereo POKEY
bytes against the pre-polish hardware XEX, covering the full track. Two
matched runs sampled 748 PAL frames during the profile and 374 during the
front solo. Every sampled pose selection, PMG base, ribbon and spark state
matched. The solo had 57 bitmap changes and 169 ribbon changes in both
runs. Every sampled bitmap change in the solo and profile occurred at
the same tick as its baseline counterpart. All 64 banana frames match the original outlines, internal black seams
and rotation with the two yellow inks combined. The indexed asset export passed all
300 bank-data comparisons. The capture sheet samples the changed art at
matched player ticks. Physical playback of 188 is pending.

### Pre-polish development baseline

The development build is based on numbered prerelease 187. It includes the
revised opening, main-act and credits transcripts, PAL-frame profile ribbons, a
tapered title reflection, the ending card on bitmap resolutions and scanline
repetition, the shoe landing on every second kick during the credits, and
the Atari Arena captions.

The development build frees 3,945 bytes by removing four unused front-solo
streams. The newly verified ranges in slots 46–49 include the adjoining
padding and total 6,059 bytes. The eye close-up now uses four 160 × 64
portrait frames with tripled scanlines. The bitmap data occupies 10,240
bytes in slot 32. The allocator reports 18,871 verified free bytes across
all banks. [Bank ranges](BANK_MAP_187.md#development-eye-portrait-bank)

With the ribbon change alone, Atari800 7.2.1 on PAL 1088XE matched
prerelease 187 across 13,400 sampled
frames, including all 1,500 samples from the front dance. The samples
tracked scene and pose selection, bitmap data, ribbons and sparks.
Stereo POKEY output also matched over the full track.

For the eye portrait change, Atari800 captured all four phases and the
stereo POKEY trace matched the preceding build over the full track. Some
bitmap publications within the eye shot moved by one PAL frame. The
player-tick cues retain their original values. All 233 tests passed.

During the foreground pass at the Atari Arena, the girl is composited four
160 × 64 source rows lower. The sprite retains its native scale, and her
head now sits below the boy's crown. The front-facing and whistling boy
are composited two source rows higher at their original scale. The last
jacket row extends to the bottom of the frame, and the whistle notes rise
six scanlines with the mouth. Atari800 on PAL 1088XE captured both raised
poses, and its stereo POKEY trace matched the preceding build. All 233 tests
passed.

After the pass, the girl's head is five source rows lower in the first
walking shot and four rows lower in the second. The first walking view uses
a 30 × 40 sprite at the original aspect ratio to keep both shoes inside the
frame. The final view still places her at the doorway threshold. The
development build uses 289 shared scanline rows. Atari800 on PAL 1088XE
captured both walking views and matched the previous build's doorway
frame and stereo POKEY trace. All 233 tests passed.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| [Prerelease 187](../releases/less-i-know-demo-prerelease-187-stereo.xex) | 1,031,138 | `89af0d1babcc4d5f820f2cdf5a999c67be152f31c1ff9d4bf1868fa0c5bb39d3` |
| `build/hardware-dev.xex` | 1,024,035 | `53f52e0fceda3f240f9a904fe4c7066dcfc536606869a06964dea79862e0f6d3` |
| `build/visual-prototype-dev.xex` | 1,107,934 | `355e5da363e2e9ccc01f54ecc5067b870b93d696ee66761195b29db0ebc5e68f` |

The main-act terminal uses a one-color ANTIC C bitmap. Four rows keep the
same placement and timing. Two pages of four row slots use 1,120 bytes of
unbanked bitmap storage. The writer only redraws affected character pairs,
and scrolling rotates the row pointers. All 42 captions completed within
their cue windows in Atari800. The stereo POKEY stream matched the
preceding build over the full track.

Atari800 7.2.1 on PAL 1088XE recorded 174 tunnel bitmap updates and 355
ball updates over the first 744-frame tunnel sequence, up from 158 and
315. In the dunk cutaway, the bitmap increased from 38 to 43 updates over
187 frames, and the ball increased from 78 to 90. The longest ball hold
there dropped from seven to four frames. Party build 058 recorded 121 ball
updates in the same cutaway.

The banana bitmap copy processes all 15 aligned pages in one indexed loop.
The routine uses 138 bytes at `$7F40–$7FC9` in each of the 16 banana banks.
The late BUM/BAM overlay uses the existing shared copy to retain its raster
timing. All 64 banana bitmaps and the profile ribbon midpoint data were
verified byte for byte. The copy saves 2,384 cycles when the overlay is
inactive. The highest warm callback cost across all 64 views fell from
49,020 to 47,518 cycles.

Before the bitmap terminal change, the faster copy increased bitmap
updates from 86 to 91 in the first banana pass and from 73 to 80 in the
second. With the bitmap terminal, those passes recorded 108 and 93
updates across the same 440 and 374 PAL frames. The two later banana
passes increased from 34 to 39 and from 54 to 62 updates. Their longest
holds were six and seven PAL frames.

The prerelease 187 audit corrected the PMG Y offset in three finale checks
and signed row clipping in the front-solo ribbon check. The audit also added
a packaging check for the RUNAD handoff. After updating the remaining 17
expectations against the behavior below, all 233 tests passed in `make check`.

| Checks | Audit finding |
|---|---|
| Five basketball checks | The crouch rises two source rows with the ball following the hand. The current satellite paths advance each PAL frame, use spaced missile rows and switch to the current shatter pattern. The restored poses and ball positions still matched the archive checks for properties shared by both versions. |
| Display-list swap | The title-water jump at footer offset 578 is retired during blanking on the cut to the Atari Arena. The test checks the jump target, its three replacement bytes and the rest of the outgoing list byte for byte. |
| Two late banana checks | The director maps two music ticks to one effect tick. All four satellites appeared at music tick offsets 96 and 112 in the four tested passages. The scaled fade and travel assertions passed. |
| Four credits and final-card checks | The old expectations describe a brighter initial portrait and earlier display lists. The probes verified the current portrait publication, fade, page wrap and display lists. The four music DLI positions remain at the same scanlines. |
| Eye shot, whistle and scene handoff | The checks refer to earlier palette values, a prior note position and a tunnel-to-dance boundary before the front-dance release. The raster and handoff checks passed with the current expectations. |
| Ribbon inbetweens and loader dots | The solo uses its midpoint frames. The animated loader's three progress positions start at zero-based column 23. The relevant checks passed with those expectations. |

Removing the unreachable montage dispatch and its tick check freed 125
bytes in main code, bringing its free space to 135 bytes. In 465 py65
samples from tunnels and the montage, the display lists, bitmap and
PMG bytes, GTIA registers, and PORTB matched the previous build. The
loader star test finds its data by load address and verifies all 32 phases
and the wrap.

The previous build
`64990331f51b176f93c2ee267e98f531d8b05c830dc1e747ac11e438c5c99e59`
passed seven focused terminal checks. An Atari800 PAL
1088XE trace recorded all 42 main-act captions fully typed before the end
of their action windows. Stereo POKEY output matched the preceding build
over the full track.

The preceding development build
`db47674722040d579d6ea57b6ceb1e05b388f3371cd5eaabda0d16ea2fc0c598`
verified 36 unique scrolling credits and greetings. The event credit
occupies 31 of 40 columns including the prompt.

On the profile-ribbon build
`4d41ffec79cb189834b2f0f598c3ac7558ab30af644a2991b207a1a12f97b471`,
Atari800 7.2.1 on PAL 1088XE with stereo POKEY recorded 741 consecutive
profile frames from the dancer's first bitmap through the end of the shot.
The ribbons and sparks advanced one phase per frame. The bitmap, ribbon
masks, sparks and horizontal positions matched the reference for every
frame. The profile bitmap changed 181 times after tick 9,008, compared
with 184 changes before the ribbon work. The stereo POKEY recording
matched the previous build byte for byte over the full track.
The py65 suite passed 209 of 232 checks. All 23 failures also occurred on
the previous development build, which skipped the two new profile-ribbon
checks.

The previous development build
`63a18c4615084ef9af9f5ecb46b7381829dbc0bbbac0b139188ba2afe9c4416a`
passed 17 targeted checks covering the title, scanline budget and main-act
terminal. Atari800 showed the shorter, darker lower water bands and the
clearance below them. Its stereo POKEY recording matched the build
`5818ac9a029dcca6c01da6a429712cffd1fc09d7e0681bf5736b5b923b3901b7`
over the full track. That build passed six targeted outro checks. Live
display-list checks confirmed the doubled and tripled rows, and all six
ending cards were verified through a carousel wrap. The earlier development build
`2f3913eb9ff7f95d92c864d7158973ae4855988475093023a37bef31d25a0105`
passed seven targeted checks. Atari800 confirmed its first two shoe landings
and produced stereo POKEY output identical to prerelease 186. An earlier
full-suite run on build
`caf644bade27a064f79f09bdfb835535b1a4d8471711f3ff856670697b2f7710`
reported 207 passes and the same 23 failures as prerelease 186.

### Earlier PMG cadence measurements

These Atari800 measurements predate the final graphics baseline. The trace
sampled active sprite masks and horizontal positions once per PAL frame.
A change can come from a moving player or missile. Counts use pairs of
consecutive frames with PMG DMA and GTIA graphics enabled.

| Effect | Sampled player ticks | Frames with changed sprite data |
|---|---:|---:|
| Title fireworks | 768–2,919 | 86 of 537 |
| Atari Arena whistle notes | 4,864–5,609 | 145 of 184 |
| Practice ball and accents | 5,992–8,971 | 642 of 738 |
| Profile ribbons and sparks | 9,004–11,966 | 740 of 740 |
| First spiral and organic tunnels | 11,992–14,943 | 353 of 737 |
| Trio, front solo and trio reprise | 15,000–20,399 | 616 of 1,349 |
| Lift and launch fireworks | 20,400–20,941 | 112 of 135 |
| Tunnel cutaway | 20,972–21,671 | 84 of 174 |
| Basketball hero ball and accents | 21,720–23,889 | 464 of 542 |
| Trevor impacts and ball | 26,936–29,643 | 225 of 669 |
| Banana bunch | 29,932–30,275 | 46 of 85 |
| Peeled banana | 30,304–30,651 | 50 of 86 |
| Montage spiral | 31,440–31,735 | 34 of 73 |
| Montage organic | 31,792–32,135 | 42 of 85 |
| Eye-shot ball | 39,384–40,128 | 139 of 186 |
| Credits orbit | 41,904–51,199 | 2,271 of 2,323 |
| Finale orbit | 51,420–51,779 | 88 of 89 |

The title, Trevor impacts and scene transitions include held graphics. The
tunnel overlays commonly held three or four frames between changes.
Front ribbons commonly held two to five frames. Credits and finale orbits
changed almost every frame during the sampled passages.

## Earlier regression baseline

Source commit `a0278f2` was the comparison baseline after numbered
prerelease 183. The build products below identify that snapshot.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `build/hardware-dev.xex` | 1,030,507 | `83ae3f77df0b00429b697c94947ec705f1687cc4db21130ea9ebb84e30075e08` |
| `build/visual-prototype-dev.xex` | 1,108,365 | `b7a9a5ed9bdaa1b76546e4b5092505badf4ee687c1cd56276604cb277b6417d6` |

The hardware package is 18,069 bytes below 1 MiB and contains 66 INIT
wrappers and 64 bank staging clears. The raw prototype and its companion
JSON describe the runtime, allocation and timing.

- **Loader and opening.** The loader uses the full-rate animated star,
  the **INSPIRED BY TAME IMPALA'S MUSIC VIDEO** credit and cycling dots.
  The silent cold-start terminal types two pages before the music.
  The scored title uses procedural plasma, one city panorama, rippling
  water and staggered PMG fireworks. Preserve the loader's raster sync,
  DMA shutdown, title dissolve and SELECT restart.
- **Main acts.** Ten fixed three-ink caption palettes keep their original
  hues with three fewer luminance steps. The cold-start opening and the
  credits sequence, including greetings, keep their own palettes.
  Practice uses the forward eight-phase ball stripe loop with its finger
  mask. The basketball hero uses the earlier cleaned artwork. The redrawn
  poses are preserved in [implemented-poses](../art-review/hero-basketball/implemented-poses/).
- **Music.** The hardware target uses release 122 music with the opening
  kick muted. Preserve the v035 player and its four evenly spaced
  updates per PAL frame. Release 133 audio is a separate packager option.
- **Memory.** The build JSON reports 64 allocated banks, 295 unique shared
  rows and 2,541 bytes of main code. The Atari Arena panorama uses 18 frames
  in slots 33–37 and shares its renderer from slot 33. The run stub
  clears the second framebuffer at startup. The `bank_manifest` records
  logical slots, selector addresses and verified empty ranges with
  exclusive ends. Rebuild the JSON before budgeting memory for changes.

Use the [concise timeline](TIMELINE_MAP.md), [montage cut list](CURRENT_MONTAGE_V330.md)
and [screen text index](README.md#current-screen-text) when comparing scene
behavior. Keep numbered XEX files immutable. Use the baseline hashes to
identify the build under comparison and record new checks against the
exact artifact exercised.

## Releases and hardware evidence

| Artifact | Status |
|---|---|
| [Release 134](../releases/less-i-know-demo-release-134-stereo.xex) | Latest numbered release confirmed working on hardware by the user |
| [Prerelease 218](../releases/less-i-know-demo-prerelease-218-stereo.xex) | Graphics polish baseline confirmed working on hardware by the user |
| [Release 133 / v390](../releases/less-i-know-demo-release-133-stereo.xex) | Previous approved numbered release |
| [Prerelease 165](../releases/less-i-know-demo-prerelease-165-stereo.xex) | Earlier user-accepted prerelease |
| [Prerelease 180](../releases/less-i-know-demo-prerelease-180-stereo.xex) | Includes the experimental hero art and the forward stripe loop. |
| [Prerelease 181](../releases/less-i-know-demo-prerelease-181-stereo.xex) | Restores the earlier hero frames and retains the forward stripe loop. |
| [Prerelease 182](../releases/less-i-know-demo-prerelease-182-stereo.xex) | Earlier comparison build for the opening and caption work. Includes the PMBASE, title dissolve and loader handoff changes. |
| [Prerelease 183](../releases/less-i-know-demo-prerelease-183-stereo.xex) | Includes the animated opening, title water, ten caption pages and the training bitmap fix. |
| [Prerelease 184](../releases/less-i-know-demo-prerelease-184-stereo.xex) | Audited build with the synced main-act terminal. The user reported clean physical playback. Machine and loader details for this run were not recorded. |
| [Prerelease 185](../releases/less-i-know-demo-prerelease-185-stereo.xex) | Adds the credits foot tap on alternate kicks. |
| [Prerelease 186](../releases/less-i-know-demo-prerelease-186-stereo.xex) | Hardware test candidate with a bounded montage swap, shared montage tables and lighter terminal redraws. Retains the credits foot tap. |
| [Prerelease 187](../releases/less-i-know-demo-prerelease-187-stereo.xex) | Numbered baseline with the one-color main-act terminal and the AVG-tested RUNAD handoff. |
| [Prerelease 188](../releases/less-i-know-demo-prerelease-188-stereo.xex) | Graphics-polish candidate with paired PAL emulator captures. |
| [Prerelease 189](../releases/less-i-know-demo-prerelease-189-stereo.xex) | Girl and boy portrait continuity with matched character references. |
| [Prerelease 191](../releases/less-i-know-demo-prerelease-191-stereo.xex) | Basketball sequence developed from the approved illustrated dribble study. |
| [Prerelease 192](../releases/less-i-know-demo-prerelease-192-stereo.xex) | Refined credits and greetings portrait, matching shoe tap, and shared closing shot. |
| [Prerelease 193](../releases/less-i-know-demo-prerelease-193-stereo.xex) | Registered dribble arm with fixed shoulder, torso and knee across all four phases. |
| [Prerelease 194](../releases/less-i-know-demo-prerelease-194-stereo.xex) | Connected wooden court background restored around the credits portrait. |
| [Release 058 / v330](../releases/less-i-know-demo-release-058-stereo.xex) | Documented full run from AVG on Atari 1088 Rambo and immutable loader reference |

The user also reported successful machine playback during later prerelease work.
The available record does not pin that report to an exact XEX hash and machine
configuration. Releases 059 and 060 failed on hardware.

### Prerelease validation history

Prerelease 187 includes the opening, title reflection, caption timing,
profile ribbons, banana playback and ending changes. Its main-act terminal uses
1,120 bytes in RAM under ROM for the double-buffered text rows. The build JSON
reports 64 allocated banks, 295 shared scanline rows and 2,425 bytes of main
code. The numbered package preserves all 66 INIT wrappers, 64 staging clears,
the deferred low RAM at `$4000–$47FF` and the `$4800` bootstrap. The final
RUNAD stub uses `$3FB0–$3FC3`. py65 verified the handoff and all five
low-RAM restore spans. Atari800 7.2.1 on PAL 1088XE recorded identical
stereo POKEY output to the earlier INIT package over the full track.
See the [loader contract](HARDWARE_LOADER_CONTRACT.md) for the exact package
difference and the AVG results.

Prerelease 181 is 1,044,667 bytes. SHA-256:
`2cc75d3444b7754fff7a8277db4314a07e545d14b238c510ef08146320fdc984`.
It restored the hero artwork in its existing bank layout at `$4B80` and
preserved prerelease 180's manually packaged loader raster sync helper.
The build record describes package checks. Playback of this exact build
was not recorded.

Prerelease 182 added the PMBASE shadow at `$0DFD`, the corrected title
dissolve handoff and full-rate loader raster sync in the regular build
recipe. Its final wrapper shuts DMA off before the loader display assets
are overwritten. The 1,044,790-byte package retains 66 INIT wrappers and
64 staging clears. The build and targeted py65 checks passed.

Prerelease 182 SHA-256:
`7e601c30c5558e9354827c83e48d7083b30c1328d373dcd10e71860d8957b369`.

Prerelease 183 is 1,044,796 bytes and matched the hardware development XEX
from commit `47d767e` when it was packaged. It uses the full-rate animated AVG loader. The opening
temporarily uses `$9000–$9BFF`. The act strip and restored training lookup
tables use RAM under ROM. The targeted py65 checks passed, including pixel
comparisons for all three training shots with captions active. The full
Atari800 stereo POKEY recording matched prerelease 182. During the caption
work, the Atari800 PAL 1088XE monitor recorded 185 first-dancer bitmap
publications and a maximum five-frame pose hold, matching prerelease 182.
It recorded 364 front-solo PMG publications versus 363 in prerelease 182.
Those results apply to the monitored prerelease work. Physical playback of
the identified 182 and 183 packages remains unverified.

Prerelease 183 SHA-256:
`91a27f7901b94ea678bb7e2fee9c5a037478a516dc34fefa527887a0b906619b`.

Prerelease 184 SHA-256:
`35eaab64e2b306e55b9ff1da51ce13abcbb96e6e798fbb2fbbfb8dd4bc03baa9`.
Prerelease 185 SHA-256:
`369c187aa71b2b0f0e07165fc9ee6de6185616bef4c7b54ccff4020325abc689`.

Prerelease 186 is 1,020,514 bytes. SHA-256:
`9e0fc6c67a771ba80dd1d3d021c4c8cb948995684c650f7b1949e55431104c21`.
It frees 12,456 bytes across montage bank tails and uses 381 bytes of
unbanked RAM at `$DFC0–$E13C` for the shared tables. The terminal writer
and screen cache remain in their existing RAM-under-ROM window at `$DC00`.
Atari800 stereo POKEY output matched prerelease 185 byte for byte. The
physical playback result is pending.

## Memory and loader constraints

- Treat release 058 as the immutable hardware loader reference.
- Use `make hardware` or `tools/build_hardware_xex.py` for hardware packaging;
  a raw `visual-prototype-*.xex` does not include the confirmed AVG protocol.
- Preserve the high-RAM loading screen, 66 INIT wrappers, 64 staging clears and
  compact bank payloads, deferred low-memory restore and final `$4800`
  bootstrap. INIT counts alone do not establish compatibility.
- Preserve PORTB around NMI and banked callbacks. Confirm ownership with the
  current allocator and generated build JSON before changing memory use.
- Prepare inactive bitmap and PMG buffers, then publish in an early bounded
  blanking window. A late `VCOUNT >= 124` check alone is unsafe for long PMG
  writes.
- PMG spans are `$0980–$0BFF` and `$8980–$8BFF`; clear only those spans.
- Preserve dance PMG double buffering, Trevor impact protections and the
  tunnel renderer's own opaque hole coverage.

## Build and evidence

```sh
make all PYTHON=/path/to/venv/bin/python
make check PYTHON=/path/to/venv/bin/python
```

Both development XEX files and the build JSON were reproduced byte for byte
from the baseline source. The full `make check` run on that baseline reported
**200 passes and 28 failures out of 228 tests**. The startup and framebuffer
clear, title water, main-act terminal and outro palette checks passed.
The failed checks by test module are recorded below for future comparisons.

| Test module | Failures |
|---|---:|
| `test_banana_cache` | 1 |
| `test_basketball_hero` | 3 |
| `test_basketball_v175_restore` | 2 |
| `test_final_pmg_publish` | 1 |
| `test_girl_eyes` | 1 |
| `test_hardware_loader` | 2 |
| `test_mosaic` | 1 |
| `test_outro_text` | 4 |
| `test_post_trevor_director` | 2 |
| `test_practice_pmg` | 1 |
| `test_ribbon_buffers` | 1 |
| `test_ribbon_inbetweens` | 1 |
| `test_sequence` | 1 |
| `test_story_finale` | 4 |
| `test_terminal_typing` | 3 |

`tools/check_playback.py` compares the stereo POKEY stream in Atari800.
py65 exercises 6502 code and does not model ANTIC DMA deadlines. A full
physical run is still needed for playback and raster evidence on this
development build. For hardware reports, record the XEX hash, PAL or NTSC,
Atari model, memory expansion, stereo configuration and loader setup.
