# Arena paved forecourt — prerelease 217

`forecourt-study.png` was edited with the built-in imagegen tool from
`act1_atari_arena_exterior_v151.png`. The exact request is in [prompt.txt](prompt.txt).
The change replaces court arcs and painted lanes with large pink paving slabs
and black joints. The production build uses only native rows 54–63 of the
200 × 64 conversion; generated building, sign, sky and curb pixels are never
installed. Their existing artwork remains exact.

`tools/arena_art.py::forecourt` performs nearest-neighbor reduction and
quantization into the original palette. It requires the ground to use only
indices 0 and 1, preventing pale court markings from reappearing. The older
partial paving overlay is removed. The same plate feeds all arena portraits
and the eighteen walking views at their original camera offsets.

The walking scene now derives its ground-level character mask from all eighteen
registered party frames. It preserves the stable character pixels and replaces
background through the gaps between her arms and body. The face, hair, pose,
building, ATARI ARENA sign, Fuji logo, curb, palette and timing are unchanged.
