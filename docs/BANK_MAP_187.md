# Prerelease 187 expansion RAM map

The map covers all **64 × 16 KiB banks** in [stereo prerelease 187](../releases/less-i-know-demo-prerelease-187-stereo.xex).
All 64 banks have assigned owners. The loader maps each bank into the CPU
window `$4000–$7FFF`. SHA-256 is `89af0d1babcc4d5f820f2cdf5a999c67be152f31c1ff9d4bf1868fa0c5bb39d3`.

- **7,746 bytes** are already free in ranges tracked by the allocator and
  verified in this XEX. The largest contiguous ranges are 582 bytes each in
  slots 34–36 and 545 bytes each in slots 25–32.
- **3,945 more bytes** occupy four unused ribbon payloads in slots 46–49.
  Each payload occupies a separate bank. The largest is 1,006 bytes.

## Bank contents

A slot is the zero-based load order. Slots 0–13 use the original v035
selector table. Subtract 14 from slots 14–63 to obtain the additional
loader index used by the asset builders. Selector values and backing
indices below come from Atari800 7.2.1 on PAL 1088XE with Altirra OS.
Code should read the selector at its listed RAM address because the loader
detects the mapping on startup.

Addresses in the tables are inclusive. The last column lists only ranges
explicitly tracked in the build's `bank_manifest`. A dash means no free
range was certified for that bank. Zero-filled bytes elsewhere can belong
to bitmaps, padding or runtime scratch.

| Slot | Selector address | Stored PORTB | Rambo index in Atari800 | Contents | Verified free ranges |
|---:|---|---|---:|---|---|
| 0 | `$26FC` | `$80` | 32 | Stereo stream, block 1 | — |
| 1 | `$26FD` | `$82` | 33 | Stereo stream, block 2 | — |
| 2 | `$26FE` | `$84` | 34 | Stereo stream, block 3 | — |
| 3 | `$26FF` | `$86` | 35 | Stereo stream, block 4 | — |
| 4 | `$2700` | `$88` | 36 | Stereo stream, block 5 | — |
| 5 | `$2701` | `$8A` | 37 | Stereo stream, block 6 | — |
| 6 | `$2702` | `$8C` | 38 | Stereo stream, block 7 | — |
| 7 | `$2703` | `$8E` | 39 | Stereo stream tail, practice atlas and PMG helpers | — |
| 8 | `$2704` | `$A0` | 40 | Ribbon dance base frames 0–5 | — |
| 9 | `$2705` | `$A2` | 41 | Ribbon dance base frames 6–11 | — |
| 10 | `$2706` | `$A4` | 42 | Ribbon dance base frames 12–17, kiss effect | — |
| 11 | `$2707` | `$A6` | 43 | Ribbon dance base frames 18–23 | — |
| 12 | `$2708` | `$A8` | 44 | Ribbon dance base frames 24–29 | — |
| 13 | `$2709` | `$AA` | 45 | Ribbon dance base frames 30–35 | — |
| 14 | `$24B3` | `$AC` | 46 | Atari Arena portrait, whistle notes, terminal font, ending card pages, music attacks | — |
| 15 | `$24B4` | `$AE` | 47 | Basketball hero art and controller | — |
| 16 | `$24B5` | `$C0` | 48 | Tunnel ball and Trevor rebound, montage director, ribbon selector and frames 37–43 | — |
| 17 | `$08C3` | `$C2` | 49 | Banana bunch frames 0–3, profile PMG midpoint 0, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 18 | `$08C4` | `$C4` | 50 | Banana bunch frames 4–7, profile PMG midpoint 1, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 19 | `$08C5` | `$C6` | 51 | Banana bunch frames 8–11, profile PMG midpoint 2, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 20 | `$08C6` | `$C8` | 52 | Banana bunch frames 12–15, profile PMG midpoint 3, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 21 | `$08C7` | `$CA` | 53 | Banana bunch frames 16–19, profile PMG midpoint 4, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 22 | `$08C8` | `$CC` | 54 | Banana bunch frames 20–23, profile PMG midpoint 5, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 23 | `$08C9` | `$CE` | 55 | Banana bunch frames 24–27, profile PMG midpoint 6, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 24 | `$08CA` | `$E0` | 56 | Banana bunch frames 28–31, profile PMG midpoint 7, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 25 | `$08CB` | `$E2` | 57 | Spiral tunnel frames 0–3, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 26 | `$08CC` | `$E4` | 58 | Spiral tunnel frames 4–7, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 27 | `$08CD` | `$E6` | 59 | Spiral tunnel frames 8–11, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 28 | `$08CE` | `$E8` | 60 | Spiral tunnel frames 12–15, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 29 | `$08CF` | `$EA` | 61 | Organic tunnel frames 0–3, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 30 | `$08D0` | `$EC` | 62 | Organic tunnel frames 4–7, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 31 | `$08D1` | `$EE` | 63 | Organic tunnel frames 8–11, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 32 | `$08D2` | `$00` | 0 | Girl’s eyes frames 0–3, mosaic renderer | `$7DDF–$7FFF` (545 B) |
| 33 | `$08D3` | `$02` | 1 | Arena panorama frames 0–3, panorama renderer, Trevor ball flight | — |
| 34 | `$08D4` | `$04` | 2 | Arena panorama frames 4–7, star phases 0–7, title mask pages | `$7000–$7245` (582 B) |
| 35 | `$08D5` | `$06` | 3 | Arena panorama frames 8–11, star phases 8–15, title mask pages | `$7000–$7245` (582 B) |
| 36 | `$08D6` | `$08` | 4 | Arena panorama frames 12–15, star phases 16–23, title mask pages | `$7000–$7245` (582 B) |
| 37 | `$08D7` | `$0A` | 5 | Arena panorama frames 16–17, star phases 24–31, title mask pages, terminal log and profile ribbon controller | `$5DA7–$5DAF` (9 B)<br>`$5FB5–$5FFF` (75 B)<br>`$7172–$7245` (212 B) |
| 38 | `$08D8` | `$0C` | 6 | Trevor action phase 0, profile dancer art and masks, banana impact helpers | — |
| 39 | `$08D9` | `$0E` | 7 | Trevor action phase 1, profile dancer art and masks | — |
| 40 | `$08DA` | `$20` | 8 | Trevor action phase 2, profile dancer art and masks | — |
| 41 | `$08DB` | `$22` | 9 | Trevor action phase 3, profile dancer art and masks | — |
| 42 | `$08DC` | `$24` | 10 | Trevor action phase 4, profile dancer art and masks | — |
| 43 | `$08DD` | `$26` | 11 | Trevor action phase 5, profile dancer art and masks | — |
| 44 | `$08DE` | `$28` | 12 | Trevor action phase 6, profile dancer art and masks | — |
| 45 | `$08DF` | `$2A` | 13 | Trevor action phase 7, profile dancer art and masks | — |
| 46 | `$08E0` | `$2C` | 14 | Trevor action phase 8, ribbon frame 44 and decoder, unused ribbon frame 51 | — |
| 47 | `$08E1` | `$2E` | 15 | Trevor action phase 9, ribbon frame 45 and decoder, unused ribbon frame 52 | — |
| 48 | `$08E2` | `$40` | 16 | Trevor action phase 10, ribbon frame 46 and decoder, unused ribbon frame 53 | — |
| 49 | `$08E3` | `$42` | 17 | Trevor action phase 11, ribbon frame 47 and decoder, unused ribbon frame 54 | — |
| 50 | `$08E4` | `$44` | 18 | Trevor action phase 12, ribbon frame 48 and decoder, title mask pages | — |
| 51 | `$08E5` | `$46` | 19 | Trevor action phase 13, ribbon frame 49 and decoder, title mask pages | — |
| 52 | `$08E6` | `$48` | 20 | Trevor action phase 14, ribbon frame 50 and decoder | — |
| 53 | `$08E7` | `$4A` | 21 | Trevor action phase 15, credits portrait and shoe patch | — |
| 54 | `$08E8` | `$4C` | 22 | Title plasma, city reveal, water and fireworks resources | — |
| 55 | `$08E9` | `$4E` | 23 | Peeled banana frames 0–3, profile PMG midpoint 8, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 56 | `$08EA` | `$60` | 24 | Peeled banana frames 4–7, profile PMG midpoint 9, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 57 | `$08EB` | `$62` | 25 | Peeled banana frames 8–11, profile PMG midpoint 10, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 58 | `$08EC` | `$64` | 26 | Peeled banana frames 12–15, profile PMG midpoint 11, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 59 | `$08ED` | `$66` | 27 | Peeled banana frames 16–19, profile PMG midpoint 12, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 60 | `$08EE` | `$68` | 28 | Peeled banana frames 20–23, profile PMG midpoint 13, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 61 | `$08EF` | `$6A` | 29 | Peeled banana frames 24–27, profile PMG midpoint 14, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 62 | `$08F0` | `$6C` | 30 | Peeled banana frames 28–31, profile PMG midpoint 15, copy code | `$7DE2–$7DFF` (30 B)<br>`$7FCA–$7FFF` (54 B) |
| 63 | `$08F1` | `$6E` | 31 | Quiet Trevor poses, dance and finale controllers, ribbons and PMG data | — |

## Unused ribbon payloads

The current selector uses midpoint frames during the front solo and never
selects frames 51–54 during the dance. Their compressed streams are still
present beside live inbetweens. The ranges below give the exact address of
each stream.

| Slot | Frame | Live compressed frame | Reclaimable range | Bytes |
|---:|---:|---:|---|---:|
| 46 | 51 | 44 | `$4DB0–$5186` | 983 |
| 47 | 52 | 45 | `$4DAC–$5199` | 1,006 |
| 48 | 53 | 46 | `$4DE2–$51BB` | 986 |
| 49 | 54 | 47 | `$4F17–$52E0` | 970 |

## Development build after reclaiming the streams

The development build omits frames 51–54. The allocator verifies the
entire range between each remaining stream and `$5400`. That includes
3,945 bytes from the retired streams and 2,114 bytes of adjoining padding.
The alternate poses remain in the [source art](../assets/art/source/act2_ribbon_inbetweens_v173.png).

| Slot | Verified free range | Bytes |
|---:|---|---:|
| 46 | `$4DB0–$53FF` | 1,616 |
| 47 | `$4DAC–$53FF` | 1,620 |
| 48 | `$4DE2–$53FF` | 1,566 |
| 49 | `$4F17–$53FF` | 1,257 |

## Development eye portrait bank

Slot 32 now holds four 160 × 64 eye frames at `$4000–$67FF`. Its
triple-row renderer starts at `$7C00`. The two verified gaps below bring
the current manifest to 18,871 free bytes across all banks.

| Slot | Verified free range | Bytes |
|---:|---|---:|
| 32 | `$6800–$7BFF` | 5,120 |
| 32 | `$7E15–$7FFF` | 491 |

## Verification

The packaged bank images were reconstructed from the XEX staging segments,
with omitted runs restored as zeros. All 64 matched the music-patched raw
prototype in load order and Atari800's extended RAM at the first silent
opening frame. The selector bytes were read from the same emulator capture.
Every allocator gap and each listed ribbon payload was checked against the
packaged bytes. The backing indices describe the emulator capture.

See the [allocator](../tools/build_bitmap_sequence.py),
[loader](../tools/school_portrait_bank.py) and
[ribbon payload placement and selector](../tools/ribbon_inbetweens.py).
