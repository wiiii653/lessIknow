# Prerelease 214 — party tunnel ring

The release 058 spiral ring is layered over the current spiral artwork.
The original expression `ripple > 0.92`, from `tools/mosaic.py` at commit
`4bf1644`, uses the original centre (79.5, 47.5), vertical factor 1.66,
logarithmic radius and 16 animation phases. It is applied after the current
blade highlights, preserving both those highlights and the black seams/hole.
Only frame IDs 32–47 change. The organic tunnel and all other art are intact.
No new frame IDs, director cuts, palette changes or PMG changes are introduced.

- [Source comparison](ring-source-comparison.png): party / 213 / restored,
  in one illustrative fixed palette; this is not an emulator screenshot.
- [PAL comparison](ring-pal-comparison.png) and [PAL playback](ring-pal-playback.gif):
  81 paired Atari800 7.2.1 captures, ticks 12000–12320, PAL 1088XE, Altirra OS.
- [Validation](validation.json) and [pixel counts](ring-pixel-audit.json).

The complete XEX segment comparison against 213 allows differences only
inside the existing four spiral bitmap banks, slots 25–28, CPU $4000–$7BFF.
Their changed-byte counts are 1,863 / 1,759 / 1,865 / 1,818. All code,
loader segments, palettes and other banks are identical. Resource use stays
at 64 banks, 291 shared rows, 2,425 main-code bytes and 160 × 96 tunnel
bitmaps displayed over 192 scanlines. Extra overscan and runtime memory: zero.

Validation: `make all`, `make check` (248 tests), 300/300 bitmap comparisons,
and 10,815,048 identical aligned stereo POKEY bytes against prerelease 213.
A separate comparison of all 64 source IDs in both variants checked that
only original party highlight pixels were added, every existing highlight
survived, and every other motif was unchanged. GIF duration follows the
four-tick capture samples; this is not a claim of new rendering throughput.
Physical AVG/Rambo playback has not been tested.

Hardware XEX: 1,029,948 bytes. SHA-256:
`2cc5c19d79b522f8c9cf48ca780db0d2e207f47d752f071d5281869884075d92`.
