# Arena profile refinement

`profile-study.png` is an ImageGen face study generated on 2026-11-29.
References: `act1_girl_arena_walk_v176.png` for character identity and a crop
of the current native panorama for orientation and placement.

Requested: a right-facing adult blonde profile with a readable narrow eye,
natural nose, defined chin, closed lips, peach skin and warm shadows, designed
for very low resolution. No text, NORTH lettering, or body redesign.

`tools/arena_profile.py` crops the face/neck and reduces it to an 11 × 17
indexed patch. Explicit native-pixel brow/lid/pupil corrections keep the eye
readable after reduction. It follows the existing eighteen face offsets.
Transparent pixels beyond the old facial contour reveal the correct moving
arena plate. All pixels outside the patch are unchanged, including the long
hair, body, clothing and sleeve treatment. The rear-view XL/XE lettering and
long hair from prerelease 200 remain unchanged.
