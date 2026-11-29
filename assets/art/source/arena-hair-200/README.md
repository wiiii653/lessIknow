# Arena rear-hair continuity

`rear-study.png` is an ImageGen edit of `act1_north_girl.png`, using
`act1_girl_arena_walk_v176.png` as the long blonde hairstyle reference.
Generated 2026-11-29. The request was to replace only the short bob with long,
wavy blonde hair reaching the shoulder blades, keeping pose and framing.

The complete generated figure is a study, not a replacement sprite.
`tools/arena_hair.py` extracts its hair and black outline on the existing
96 × 128 foreground grid, then derives the 48 × 64 distant layer from that
same master. All original body pixels outside the hair layer are retained.
Interior strands use the existing warm shadow ink so the distant reductions
do not turn into isolated black dots. The outer outline stays black.
The overlay is applied after jacket lettering so hair occludes it naturally.
The arena sign, boy, side-view arrival art and scene timing are untouched.
