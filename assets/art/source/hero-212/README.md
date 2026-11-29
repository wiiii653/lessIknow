# Taller basketball backboard

The user approved the prerelease 211 artwork and requested only a taller
backboard, cropped beyond the top edge, plus the pre-rework scene palette.

`court.png` was edited with built-in imagegen using the approved
`../hero-210/court.png`. The exact request is preserved in [prompt.txt](prompt.txt).
The converter imports only native rectangle X 108–157, Y 0–6 from this image.
All other court pixels and all character source art remain from hero-210.
The board's width, lower edge, rim and net stay registered for the dunk.

The runtime palette is restored to prerelease 209: black $00, wine $46,
cyan $9A and warm skin $2A. Source-classification inks remain unchanged so
the approved shapes and details retain their palette indices.

The eight poses, dribble patches, ball paths and timing are preserved.
The 160 × 56 bitmap still displays across 192 scanlines. The artwork fits
the existing 12,988-byte allocation in bank 15, with no added runtime memory.
