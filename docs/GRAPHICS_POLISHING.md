# Graphics polishing plan

Use `graphics-polishing` for integration. Its starting point is `3d56268` on
`feature/graphics-polish`, the documentation update to approved art source
`ce13d64`. Compare with the indexed frames, masks, character sheets and XEX
copies in `build/graphics-polish-baseline/`. To reproduce them on a fresh
checkout, use the export recipe at the approved baseline. [Baseline and hashes](PLAN_STATUS.md#final-polish)

## Character faces

The first scene after the title is **ATARI ARENA**. Preserve that name on the
building and in visible captions throughout future polishing. Its setting is
an arena, not a school; legacy `school_*` source identifiers are historical.

Use the arena profile and the lead ribbon dancer as the girl's model. Carry
her long, swept blonde hair, narrow upper lid and gently arched brow through changes
of scale and gaze. Rear views must retain that long hairstyle to the shoulder
blades; use the shared hair master introduced in prerelease 200 at both sprite
scales. Use the arena boy's neutral, turned and whistling poses
for his fringe, brow shape and eye spacing. In the closing portrait, rotate
those cues with the head and keep the lids closed. Compare the faces in
the live playfield palette at the intended display aspect before merging
future character edits. [Six PAL face crops](../art-review/prerelease-189/face-continuity.png)

## Branches and shot ownership

Each scene has a local branch named `polish/scene/<scene>`. Each shot listed in
the third column has a branch named `polish/shot/<scene>/<shot>` starting from
its scene branch. For example, merge `polish/shot/front-dance/solo` into
`polish/scene/front-dance`, review the three shots together, then merge the
scene into `graphics-polishing`. Before editing shared art or claiming space,
bring the current integration branch into the scene and the scene into the shot.

| Scene | Player ticks (inclusive) | Shot branches | Art direction and dependencies |
|---|---:|---|---|
| `cold-start` | Before music, 928 PAL frames | — | Comparison only. Check the star-to-plasma handoff. Loader and terminal work are outside this pass. |
| `title` | 0–2,991 | `plasma`, `city-reveal`, `song-title` | Read the city silhouette against the plasma at 1,024 and the lettering against fireworks at 1,496. Keep the reflection aligned with the quay. |
| `arena` | 2,992–5,983 | `panorama`, `foreground-pass`, `whistle`, `walk-away`, `doorway` | Match jacket and hair clusters across views. Preserve foreground depth at 4,488, both whistle views at 4,862 and 5,236, visible shoes and the threshold at 5,610. |
| `practice` | 5,984–8,974 | `close-up`, `hoop`, `wall-bars` | Keep fingertips legible across the spinning ball, the hoop clear on the arc, and limbs distinct from the bars. Compare at cuts 5,984, 6,981 and 7,978. |
| `profile-dance` | 8,975–11,966 | — | First polish trial. Read the hand, ribbon root and face against the scrolling gym through a complete cycle. |
| `tunnels` | 11,967–14,958 | `spiral`, `organic` | Own both shared tunnel textures. Check contours through rotation and the opaque hole through every reversal. |
| `front-dance` | 14,959–20,941 | `trio`, `solo`, `lift` | Keep the three silhouettes distinct, test the solo at half-beat cadence, then check hands and overlaps through the returning trio and lift. |
| `pre-dunk-tunnel` | 20,942–21,689 | — | Review the shared tunnel at the cut to the arena. Integrate any texture correction through the tunnels scene. |
| `basketball-hero` | 21,690–23,933 | `dribble`, `dunk` | Develop the approved illustrated dribble study across the sequence. Register poses to ball contacts and keep dribble and glass updates within the existing patch rectangles. |
| `trevor` | 23,934–29,655 | `entrance`, `impact` | Read the face on entrance and the fist/ball separation at 26,925. Check impact words and bubbles over all affected poses. |
| `montage` | 29,656–41,803 | `banana-bunch`, `peeled-banana`, `eyes` | Keep fruit clusters readable through rotation. Compare all four eye phases at 39,379–40,126. Review both cuts around the glance and the recurring shared tunnels against the director sequence. |
| `credits` | 41,804–51,231 | — | The black preparation interval ends at 41,875. Refine the illustrated portrait and matching lifted-shoe source. Check the alternate-kick landing with credits and greetings visible. [PAL comparison](../art-review/prerelease-192/credits-comparison.png) |
| `final-shot` | 51,232–51,979 | — | Review the portrait through the orbit and fade. Coordinate shared portrait edits with credits. |
| `final-card` | 51,980 to end | — | Review star and orbit legibility through a complete card cycle. Retain the character-mode layout and text. |

Repeated frames, reversals and blink phases stay with their shot. The hardware
loader is the fixed reference before cold start. Use the generated
`school_phases`, `practice_cuts` and `post_trevor_cuts` for frame selection.
[Timeline](TIMELINE_MAP.md) · [Montage cuts](CURRENT_MONTAGE_V330.md)

## Canvas and overscan

| Active art | Native authoring grid | Packing and display |
|---|---|---|
| Scored title | 80 × 64 GTIA | Two 4-bit pixels per byte, 40 bytes per row, 2,560 bytes per full image. Each row appears on three scanlines. Keep the existing mode and ink mapping. |
| Story, practice, dancers, Trevor and closing portrait | 160 × 64 ANTIC E composition | Four playfield indices, four pixels per byte, 40 bytes per row, 2,560 bytes per full image. Each row appears on three scanlines. Keep component masks and patches at their original sizes. |
| Basketball hero art | 160 × 56 | 2,240 bytes per full pose plus existing arm and fracture patches. Preserve placement in the scene. |
| Spiral, organic and banana montage frames | 160 × 96 ANTIC E | 40 bytes per row, 3,840 bytes per image, two scanlines per row. |
| Montage eye close-up | 160 × 64 ANTIC E | Three scanlines per row. Four packed frames occupy 10,240 bytes in slot 32. |
| PMG, terminal and ending card | Existing player/missile streams, glyphs and display lists | Review on the composite raster. Retain each layer's own coordinates, masks and palette splits. |

Judge full frames at their displayed proportions on the 160-color-clock by
192-scanline main picture. Inspect native pixels for index and mask errors,
then render with the actual row repeats and PAL aspect setting. The profile
dancer's masked actor is 68 × 56 within its 160 × 64 composition.

Use the existing picture as the framing guide. Allow **zero additional horizontal
clocks and zero additional vertical scanlines**. On title, 11 water rows occupy
29 relative scanlines (201–229), followed by four blank lines. During main acts,
201–202 form the gap and 203–234 hold four eight-line captions. Keep cues such
as the whistle, hand contact and hoop readable in the main picture alone.
Compare both a picture-only crop and the full PAL raster including its footer.
Use the same viewport for before/after captures. Physical edge visibility
depends on the display and requires a recorded hardware observation.
[Title raster](TERMINAL_OPENING_IMPLEMENTATION.md) · [Caption raster](TERMINAL_MAIN_ACTS_IMPLEMENTATION.md)

## Memory budget per change

Start each shot with **zero additional banks, buffers, frames or runtime code
bytes**. Replace pixels in the existing assets first. A fixed-size drawing can
still grow its packed patches, inbetweens or shared row pool. Record before and
after sizes on the shot branch and again after merging sibling shots.

| Resource | Verified baseline and limit |
|---|---|
| Banked RAM | 64 of 64 logical 16 KiB slots allocated, each mapped at $4000–$7FFF. The manifest lists 18,871 free bytes in separate ranges. Budget a proposed increase against one specific slot and half-open address range after rebuilding. |
| Main code | 2,425 of 2,560 bytes at $1400–$1DFF. The 135-byte arithmetic margin is reserved for code. |
| Shared rows | Pool begins at $1E00 and uses several allocator regions. 289 unique 40-byte rows, 11,560 bytes unpacked and 11,346 stored after overlap packing. Validate placement and ANTIC row boundaries with the builder. |
| Framebuffers and PMG | Inactive bitmap bases $9000 and $B000. PMG clears are confined to $0980–$0BFF and $8980–$8BFF. Preserve inactive preparation and each renderer's bounded blanking window. |
| Shared bank owners | Practice shares slot 7 with music. Front dance uses slots 8–13 and shared ribbon resources. Hero uses 15. Panorama uses 33–37. Trevor, title and ribbon data share slots 38–53. Slot 54 holds title plasma. |
| Recurring montage and profile | Banana slots 17–24 and 55–62 also carry profile ribbon data. Tunnel slots 25–31 have 545 verified bytes each. Slot 32 has separate 5,120- and 491-byte gaps. Ribbon-related gaps in slots 46–49 total 6,059 bytes. All are included in the 18,871 total. |

Use `bank_manifest[].verified_free_ranges` from the current merged build. For
any growth, record slot, owner, start, exclusive end, bytes consumed and bytes
left in that range. Recheck overlap assertions, PORTB restoration and the four
v035 music updates per PAL frame. [Bank map](BANK_MAP_187.md)

## Review order and acceptance

1. **Calibrate on the dancers.** Treat the current dance as 80–90% complete.
   Begin with one profile cycle and the front solo. Pick a visible issue in a
   paired capture, such as a hand merging into the ribbon or a highlight
   flickering on an inbetween. Change the smallest cluster that resolves it.
   Accept a modest improvement when the feature reads at playback size and
   speed across adjacent poses. Use that pair as the target for the other scenes.
2. **Polish the narrative shots.** Work through arena, practice, hero and
   Trevor. For each shot keep a native indexed before/after, a composite at
   the same tick and a short PAL 1088XE replay spanning both cut boundaries.
   Compare pose, silhouette extent, framing, PMG anchors and timing with the
   approved source. Inspect the neighboring shot whenever an asset is shared.
3. **Review opening, effects and ending.** Apply the same standard to title,
   repeating tunnels, bananas, eyes and closing art. Review one whole animation
   cycle and every distinct reuse with captions, palette changes and PMG active.
4. **Integrate and verify.** Run `make all` and `make check` with the project's
   virtual-environment Python. Compare against the 234-pass prerelease 193 baseline,
   inspect the build JSON and run the full Atari800 stereo POKEY comparison
   with the saved baseline hardware XEX. Keep the existing loader contract for
   a hardware candidate. Record exact XEX hash, video standard, model, memory,
   stereo and loader for any physical run. Label native, emulator and hardware
   observations separately. [Loader contract](HARDWARE_LOADER_CONTRACT.md)
