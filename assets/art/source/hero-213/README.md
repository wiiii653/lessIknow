# Backboard fracture masks

`fracture-masks.png` was generated with built-in imagegen using the approved
taller court as a reference. The exact [prompt](prompt.txt) is preserved.
The three tiles supply an impact star, an opening jagged hole and a mostly
missing pane. White preserves glass, black removes it, cyan adds glint edges.

`tools/hero_illustration.py` samples coverage into 44 × 22 native pixels and
clips it to the existing pane, preserving the outer frame, rim, net and
foreground player. The target rectangle is painted on the glass and can
break with it. The runtime palette remains black $00, wine $46, cyan $9A
and skin $2A.

The three 48 × 24 runtime patches retain their existing storage and cues.
The five complete character frames and three dribble patches are unchanged.
The generated mask sheet contributes no additional runtime bitmap bytes.

The companion PMG effect in `tools/basketball_hero.py` draws one chipped
wedge and two trailing chips per missile channel. Four ballistic columns
therefore carry twelve fragments. Thirty-seven positions are indexed every
four player ticks; widths change every two steps to suggest rotation.
Fifth-player mode gives the fragments a white/cyan glint and a fading tail
while preserving the character and multicolor ball palettes.
