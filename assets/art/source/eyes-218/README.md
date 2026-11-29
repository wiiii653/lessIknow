# Eye close-up studies — prerelease 218

Both studies were created with the built-in imagegen tool. The existing
full-screen eye portrait was the edit target; the bottom-right launch/kiss
portrait from `act2_ribbon_overhead_v145.png` supplied the style and identity
reference. The precise open and closed-eye requests are in [prompt.txt](prompt.txt).

- `open-study.png`: the new full-screen master, with round brown irises,
  smaller pupils, tapered lashes, shaped brows and restrained cheek shading.
- `blink-study.png`: closed lids derived from the open master.

`tools/girl_eyes_art.py` samples both studies to 160 × 64 and the same four
runtime inks. It uses the open master for all four phases. Left and right
looks translate the same iris layer by six native pixels within fixed eye
apertures. The blink imports only the two eyelid windows: X 8–63 / 96–151,
Y 22–39. All pixels outside those windows are identical across every phase.
Generated changes outside the blink windows are never used.

The original phase sequence, four-frame allocation, 192-scanline display,
palette ($00, $2C, $36, $1E), PMG overlay and montage timing remain unchanged.
No extra runtime memory is required. The old 96-row procedural reconstruction
in `girl_eyes.py` remains an archival export path; runtime uses the new 64-row
artwork.
