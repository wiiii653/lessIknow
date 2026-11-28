# Illustrated basketball hero

The user approved the dribble study in art-review/hero-rework before these
production assets were generated with built-in ImageGen. prompts.txt records
the pose, correction, background and fracture prompts. The study and original
v024 character illustration supplied the character reference. The archived
eight-pose sheet supplied the animation guide.

tools/hero_illustration.py converts the RGBA atlas and RGB plates into four
indexed inks. It fits each actor to the existing stage coordinates, uses one
shared court, and limits dribble updates to the original 44 × 28 rectangle.
Prerelease 193 registers the low-palm arm three clocks left at its shoulder.
Each variant contributes only the connected arm below native row 22. The
rest of the figure, including the knee inside the copied rectangle, comes
from pose zero. This corrects the body shifts caused by fitting each full
silhouette and copying its entire rectangle.
Hair and outlines retain opaque black. The fracture atlas supplies crack
coverage inside the stationary board. Its frame and net come from the common
court, and the player is composited afterward.

tools/basketball_hero.py packs five complete 160 × 56 frames, three arm patches
and three 48 × 24 fracture patches into the existing 12,988-byte allocation.
Runtime inks are black $00, wine $44, cyan $9A and peach $2C. The PNG previews
use illustrative RGB inks. Use PAL emulator captures to assess runtime colors
and the displayed proportions.

The source images and prompts are versioned. Rebuild with make all. All PNGs
in this directory are Makefile dependencies. The source illustrations have
more detail than the native resolution can retain.
