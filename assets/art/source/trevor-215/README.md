# Trevor entrance studies — prerelease 215

Generated with the built-in imagegen tool, using the existing first two
panels of `act4_trevor_polished_v043.png` as the identity/pose reference and
the actual 160 × 64 distant frame as the legibility reference.
Both exact requests are recorded in [prompt.txt](prompt.txt).

- `entrance-study.png`: two-panel refinement. The production build samples
  coherent interior fur colors and the near face from this image.
- `face-study.png`: deliberately simplified head study for the distant shot.
  The production build samples the inner brow/eyes/muzzle region only.

`tools/trevor_entrance_art.py` owns crop registration, nearest-neighbor
sampling and quantization to the existing four inks. The distant face crop
is registered to X 74–85, Y 34–40. The near face window is X 65–95,
Y 18–30. Original outer hair/ear silhouette, hand contacts and body
contours are retained; fur changes only re-ink existing pink/purple pixels.
The approved gym is composited by the existing entrance mask. The generated
backgrounds are never installed. Punch, raised-fist and mirrored poses are
unchanged. No extra runtime memory, timing or palette changes are introduced.
