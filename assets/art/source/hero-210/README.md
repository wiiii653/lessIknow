# Basketball hero refinement, shipped in prerelease 211

Generated with the built-in imagegen tool. The previous eight-pose atlas
provided the animation guide, the training storyboard provided character
identity and graphic style, and the ribbon dancer sheet provided the clean
illustration reference. The gym plate uses the training palette and a larger
backboard. The rim correction keeps the dunk aligned with the existing ball.

Sources are `poses.png` (RGBA) and `court.png` (RGB). Reproducible request
records are [actor prompt](heroPrompt.txt), [court prompt](courtPrompt.txt),
and [rim correction](courtCorrection.txt). Image generation itself is not
deterministic. The checked-in PNGs are the build inputs.

The converter in `tools/hero_illustration.py` classifies actor colors before
nearest-neighbor reduction to preserve black facial and clothing details.
Alpha uses coverage sampling. Floor joints use a separate black-coverage
threshold so their perspective survives the native raster. The registered
arm masks preserve the fixed shoulder, torso and knee across dribble phases.

The court's backboard spans approximately native X 108–157, compared with
113–139 previously. The larger glass surface uses the existing fracture
source at `../hero-191/fractures.png`, resampled across 44 × 22 pixels.
Damage stays inside the existing 48 × 24 patch; the rim and net are protected.

GTIA colors are black $00, teal $96, violet $68 and skin $2A, matching the
training scene's display colors. The 160 × 56 bitmap still expands to 192
scanlines. Five full frames, three arm patches and three fracture patches
still occupy 12,988 bytes. Timing, PMG ball paths, bank count and overscan
are unchanged.

Prerelease 210 was an intermediate package with an unintended credits
palette conversion caused by the previously shared converter. Prerelease
211 fixes that dependency and changes only bank 15 against prerelease 209.
Use 211 for review.
