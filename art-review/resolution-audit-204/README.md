# Picture resolution audit — prerelease 204

## Result

No additional fitting defect found after the training-panel correction in 204.
No production pixels, scene timing, allocations or release binaries changed
for this audit. The existing native formats intentionally differ; their main
picture destination is 160 Atari color clocks by 192 scanlines.

## Evidence and limits

- Checked all **299 exported assets** in **19 groups** for their declared native
  dimensions, actual PNG dimensions and indexed color range.
- Regenerated the export from the development XEX: **300/300 bank comparisons** passed.
- Inspected **82 Atari800 captures** spanning title, arena, all training shots,
  dancers, tunnels, hero, Trevor, montage, credits, fade and final card. Every
  capture uses the same 672 × 480 viewport; galleries are half-size. Captured
  player ticks are recorded, within four ticks of the requested samples.
- Executed **80 bitmap display lists** in py65: normal-width DMA, 192 bitmap
  scanlines, 40 bytes per row, no bitmap row crossing a 4 KiB ANTIC boundary.
  The other two live samples are the character-mode ending card.
- Source conversion review covered active frame builders and sheet sampling.
  The training comic gutters are removed before per-panel scaling. Dance
  sheets are sampled per pose; hero sprites are fitted to approved registered
  bounds; Trevor panels are cropped before resizing. The wider arena is a
  scrolling source, not a stretched full-screen image. Legacy portraits and
  older Trevor assets are identified separately from active compositions.
- These are geometry checks and sampled PAL visual review, not an exhaustive
  frame-by-frame playback review. Physical display edges and NTSC output were
  not verified. The emulator used PAL 1088XE, Altirra OS and stereo POKEY.

## Expected geometry

| Picture or component | Native size | Destination / interpretation |
|---|---|---|
| Title plasma and city | 80 × 64, GTIA | 160 clocks × 192 lines; twice the horizontal clock width per pixel, three lines per row |
| Title masks | 80 × 32 | Overlay component, not an independent screen; water/terminal have their own rows |
| Arena panorama | 200 × 64 source → 160 × 64 frames | 160 clocks × 192 lines; crop and pan, not squeeze |
| Arena story | 160 × 192 export | Already row-expanded; do not stretch it three times again |
| Training | 3 × 160 × 64 | Separate equal 936 × 547 source crops; each fills 160 clocks × 192 lines |
| Dancers and inbetweens | 160 × 64 | 160 clocks × 192 lines; lift zoom is intentional |
| Profile dancer | 68 × 56 | Masked actor within a 160 × 64 composition; not a full-screen picture |
| Tunnels and bananas | 160 × 96 | 160 clocks × 192 lines; two lines per row |
| Eye close-up | 160 × 64 | 160 clocks × 192 lines; inner eye panel deliberately framed by black |
| Hero and fractures | 160 × 56 | All 56 source rows mapped across 192 lines with the existing floor(y × 56 / 192) table |
| Trevor | 160 × 64 | 160 clocks × 192 lines; same grid for entrance and impacts |
| Credits / greetings / closing portrait | 160 × 64 | 160 clocks × 192 lines; black space above the floor is deliberate |
| Final card and PMG | Character cells / sprite streams | Separate layers, checked in the composite captures rather than stretched as bitmap pictures |

Different native heights are not destination-size errors. Forcing every asset
to 160 × 64 would change the tunnel detail, hero proportions or memory use.
Likewise, removing every black edge would crop deliberate framing and masks.

## Live review sheets

- [Live sheet 1](live-01.png)
- [Live sheet 2](live-02.png)
- [Live sheet 3](live-03.png)
- [Live sheet 4](live-04.png)
- [Live sheet 5](live-05.png)
- [Live sheet 6](live-06.png)

## Asset galleries at display proportions

- [01-intro-plasma](01-intro-plasma.png)
- [01-intro-title-masks](01-intro-title-masks.png)
- [02-school-pan](02-school-pan.png)
- [02-school-portrait](02-school-portrait.png)
- [02-school-practice](02-school-practice.png)
- [02-school-story](02-school-story.png)
- [03-dance-front](03-dance-front.png)
- [03-dance-inbetweens](03-dance-inbetweens.png)
- [03-dance-side](03-dance-side.png)
- [04-kaleidoscope-frames](04-kaleidoscope-frames.png)
- [05-bananas-v0](05-bananas-v0.png)
- [05-bananas-v1](05-bananas-v1.png)
- [06-trevor-legacy](06-trevor-legacy.png)
- [06-trevor-panels](06-trevor-panels.png)
- [06-trevor-tunnel](06-trevor-tunnel.png)
- [07-hero-arena](07-hero-arena.png)
- [07-hero-poses](07-hero-poses.png)
- [07-hero-shatter](07-hero-shatter.png)
- [08-final-scene](08-final-scene.png)

## Reproduce the asset audit

```sh
python tools/dump_bitmap_assets.py --output build/picture-resolution-audit
python tools/audit_picture_resolution.py build/picture-resolution-audit art-review/resolution-audit-204
```

[Per-asset geometry](geometry.json) · [Runtime display-list checks](runtime-geometry.json) · [Captured ticks](live-samples.json)

Audited hardware XEX SHA-256: `ca8a111d9536384dd8a4bc678f183a42f290fbf765d3fccdd6b1f0767e6d7710`.
