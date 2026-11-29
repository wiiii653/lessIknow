# Credits and closing portrait

Built-in ImageGen refined the original act8_boy_floor_v145 illustration using
the approved basketball study as the face and clothing reference. The second
generation changes the bent leg's sneaker into its lifted tapping pose.
prompts.txt contains both prompts.

tools/credits_illustration.py reduces coverage of the four source inks to
144 × 56 and places the figure at (8, 6) in the existing 160 × 64 composition.
Black ink receives additional coverage weight in the face to preserve brows
and closed eyelids. The generated alpha keeps the black hair opaque and
separates the figure from the court. Connected plank seams, staggered end joints, short reflections and a contact
shadow are drawn at the native resolution. Prerelease 194 restores this court
structure after the sparse dashes in 192 were rejected.

The resting figure supplies the full bitmap. Only the existing rectangle
(112, 33) to (136, 43), exclusive of its right and bottom edges, is copied
from the lifted pose. The update remains 60 bytes. credits_foot retains its
existing attack schedule, blanking checks and code layout.

The runtime portrait palette and text animation are retained. Assess the
colors and proportions in the PAL captures, since the source PNGs use
illustrative RGB inks. This portrait is shared by credits, greetings and
the closing orbit and fade.
