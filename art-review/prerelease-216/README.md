# Prerelease 216 — luminous tunnel ring

The spiral ring now brightens and fades back over a 256-player-tick cycle:
64 PAL frames / 1.28 seconds. A 32-sample cosine envelope is quantized to
Atari's even luminance steps and sampled every eight player ticks. The early
spiral goes from $08 to $0E and back; the late spiral starts at its original
$0A and saturates at $0E. The existing hue cycle remains independent.

The ring shares PF2 with the polished spiral blade highlights, so those
edges brighten with it. PF0/PF1, the two main tunnel colors, are unchanged.
The organic tunnel skips the pulse; eyes and banana colors retain their
existing behavior. All bitmaps, PMG, scene timing and music data are intact.

- [Peak brightness comparison](ring-pulse-comparison.png).
- [PAL animated comparison](ring-pulse-pal.gif), 81 paired samples at ticks
  12000–12320 in Atari800 7.2.1, PAL 1088XE with Altirra OS.
- [Validation record](validation.json).

Only the shared renderer in tunnel slots 25–31 changes. It grows from
479 to 543 bytes, occupying $7C00–$7E1E: 64 added bytes per bank, 448 total,
within the existing allocations. There are still 64 banks, 291 shared rows
and 2,425 main-code bytes. All bitmap bytes are identical to 215; the
160 × 96 tunnel frames still fill 192 scanlines with no added overscan.

Targeted py65 checks cover every PAL sample in one full rise/fall, unchanged
hue selection, the late spiral peak, and the unaffected organic tunnel.
All 249 regression tests and all 300 bitmap comparisons passed. The full-track stereo comparison matched
10,629,648 aligned POKEY bytes against 215. Physical AVG/Rambo
playback has not been tested. The PAL images at baseline ticks 12032 and
12288 match 215 pixel-for-pixel; the peak at 12160 changes 53,304 rendered
pixels in the shared highlight ink.

Hardware XEX: 1,030,368 bytes. SHA-256:
`070d11091fbe869d7f952c544b0a5ff14848d37553a4909fb7c2cc12abdcef8d`.
