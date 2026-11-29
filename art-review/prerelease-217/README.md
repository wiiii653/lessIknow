# Prerelease 217 — consistent arena forecourt

The old exterior combined pale sports-court markings with a later black paving
overlay. The shared plate now has one paved pedestrian forecourt: broad slabs
with restrained perspective joints, below the retained curved entrance curb.
Only native rows 54–63 change. The source plate is still 200 × 64; each scene
uses its original 160 × 64 view over 192 scanlines.

The walk's previous row-wide character protection trapped court fragments
between the arm and torso. The new ground mask is recovered from all 18
registered party views: its 374 actor pixels have identical values in every
view. This also restores 36 actor-edge pixel samples across the animation
that the old paving overlay had darkened. Character poses and framing remain.

- [PAL before/after](arena-pal-comparison.png) and [animation excerpts](arena-pal-excerpts.gif).
- [Native walking comparison](native-pan-comparison.png).
- [Source study and exact prompt](../../assets/art/source/arena-217/README.md).
- [Validation record](validation.json).

The 32 paired PAL captures span ticks 3016–5856, including opening portraits,
all 18 walking frames, foreground pass, whistles and doorway approach.
All pixels above the ground match 216 in every paired capture. The GIF joins
excerpts with shortened gaps. Atari800 configuration: 7.2.1, PAL 1088XE,
Altirra OS. Stereo POKEY output matches 10,863,504 aligned bytes against 216.
All 250 regression tests and 300 bitmap comparisons passed.

Expansion-bank changes are confined to walking art in slots 33–37.
The unbanked story scanline pool and its address references are regenerated.
The pool grows from 291 to 292 unique rows, 11,389 to 11,419 stored bytes
(+30). Main code remains 2,425 bytes and all 64 banks remain allocated;
no new buffer, overscan or runtime effect is introduced. The allocator and
build assertions pass. Physical AVG/Rambo playback is pending.

Hardware XEX: 1,030,320 bytes. SHA-256:
`6ea979ed812a6202979b734ecef56524bd0b764a3e698922a729f106276be3f2`.
