# Video ShotCraft styles: Interaction

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Interaction (13 styles)

### `autolayout-gap-dial`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/autolayout-gap-dial.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/autolayout-gap-dial.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/autolayout-gap-dial/AutolayoutGapDial.tsx) · Calm: use as it is

- **What you see:** On a dark stage a row of five nav blocks appears inside a selection box, under a huge "12 px" readout and ruler. The gap dips to 6, then the blocks slide apart to 104 while the numbers count up in gold. It holds, snaps back past the start, and settles at 12 in white.
- **How it works:** One gap value drives block x, measure lines, badges, ruler and readout. Gap 12 to 6 to 104 by ramp, back by spring damping 9, stiffness 80, mass 1.1, with overshoot scaled 0.45 so the gap never goes negative. Readout rounds to steps of 2 and turns gold with speed. Horizontal motion blur follows each block speed. Camera pushes 2.5%.
- **Timing (30 fps):** 150f. Dip f22-32, widen f32-66 (swift ease), hold to f86, spring back, settled about f118, then hold. Blocks enter 2f apart.
- **Use for:** Design tool or no-code feature: change one number and the layout obeys.
- **Combine with:** `segmented-thumb-hero` (another control close-up); `panel-to-canvas` (then place content on the board)
- **Choose it instead of:** before-after-slider-scrub compares two states; this shows one value moving a layout live.
- **Needs:** Fixtures: Polish, Look
- **Watch out:** Number and positions must come from the same value in the same frame. Change only one parameter per shot. Small gap changes are invisible, so go at least 4 to 5 times.

### `panel-to-canvas`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/canvas-materialize-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/panel-to-canvas.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/canvas-materialize-moves/PanelToCanvasMaterialize.tsx) · card `canvas-materialize-moves` · Calm: use as it is

- **What you see:** A cursor ticks three rows in a "Shot recipes" panel and presses Add to board. The rows lift out, fly left in blurred arcs and become tilted cards on the empty board. Their old slots turn into dashed "On board" gaps, a count reads "3 shots pinned", and it holds.
- **How it works:** Each row flies on a quadratic bezier with its middle raised 220px, spring damping 17, stiffness 95, mass 0.9. Size morphs 608x104 to 486x300, radius 18 to 24, and runs 3f behind the position. Row content fades at size progress 0.08-0.4, card content in at 0.5-0.8. SpeedBlur 0.32, max 14.
- **Timing (30 fps):** 150f. Ticks at f14, 24, 34. Press f52. Rows lift f56, 62, 68 (4f), then fly about 15f each. Small 3% squash 22f after take-off. Tilts -2.5, 1.8, -1.2 degrees. Slow 2.5% push from f56.
- **Use for:** Bulk import, add to board, or AI suggestions landing in a workspace.
- **Combine with:** `cast-ensemble` (teammates appear on the board); `diagram-cascade` (board then grows a structure)
- **Choose it instead of:** diagram-cascade creates new nodes from a prompt; this moves existing items from list to canvas.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Slots must collapse to dashed gaps or it reads as copying. Row and card content must not both show mid-flight. Clamp opacity because the spring overshoots.
- **Recipe, code and clip disagree:** The comment says 40f flights landing at f104-112. The 40f value is never used: the spring is 98% there after about 14f, so cards land near f75, 81 and 87.

### `diagram-cascade`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/canvas-materialize-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/diagram-cascade.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/canvas-materialize-moves/DiagramCascadeBuild.tsx) · card `canvas-materialize-moves` · Calm: use as it is

- **What you see:** On a dark purple stage a prompt bar types "Map the data model for Shotcraft" and lights up. A glowing dot drips down and a Project card opens; lines with bright heads run to two children, then four grandchildren, as the camera pulls back. The bar ends with "7 tables, 6 links".
- **How it works:** SVG elbow paths start 10f ahead of each node with a glowing comet dot at the tip. A dotted line drips from the prompt bar to the root first. Nodes scale .7 to 1 from the top edge on a spring (damping 14, stiffness 190). Camera scale 1.3 to 1.0. The finished tree breathes 1 to 1.03 to 1.
- **Timing (30 fps):** 180f. Typing f8-46, submit f50, camera out f52-124 smooth, drip f56, root f64, levels 22f apart, siblings 5f apart, lines 16f ease-out, last node f123, breathe f145-173.
- **Use for:** AI product turning one sentence into a diagram, schema or plan.
- **Combine with:** `glass-pill-dictation-typing` (prompt entry before the tree); `integration-hub-map` (follow with connected tools)
- **Choose it instead of:** panel-to-canvas moves existing items; integration-hub-map shows a finished network. Use this for structure being generated.
- **Needs:** Fixtures: Polish, Look
- **Watch out:** Lines must lead the nodes. Scale from the top port, not the centre. Breathe from the tree centre, or the whole screen seems to zoom.

### `chip-grid-single-select-blackout`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/chip-grid-single-select-blackout.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/chip-grid-single-select-blackout.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/chip-grid-single-select-blackout/ChipGridSingleSelectBlackout.tsx) · Calm: use as it is

- **What you see:** "How would you like to pay?" rises above five white pills. A cursor clicks Annual billing: it turns black with a tick while the others fade but stay put. They vanish, the black pill moves to top centre, &#36;42.00 is struck out, &#36;34.44 rises and a blue Save 18% pill pops in.
- **How it works:** One-frame grey press overlay, then a 5f linear change from white to a #1d2438 to #0b1020 gradient while a tick grows in. Bounce is 1 + sin(p*pi)*0.04. Other chips drop to 18% opacity with transform none. Chosen chip moves to centre y 330 and scale 0.88 using fixed chip widths.
- **Timing (30 fps):** 165f. Chips from f8, 3f apart, 16f each. Press f56, black f57-62, bounce and fade f57-66, collapse f101 for 18f, old price f108, new price f116-136, strike f118-126, saving f128-142, hold from f142.
- **Use for:** Pricing, plan or option choice showing what the choice gives you.
- **Combine with:** `segmented-thumb-hero` (a second choice control); `hit-counter` (extend the price payoff)
- **Choose it instead of:** picker-carousel-feature-cycle scrolls through options; segmented-thumb-hero is a two-way switch. This picks one of several.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Never let unselected chips reflow. Update the fixed width table when text changes. Keep the grey flash to one frame.
- **Recipe, code and clip disagree:** The comment says everything is still from 134f; the saving badge runs until 142f.

### `cast-ensemble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/collab-cursor-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/cast-ensemble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/collab-cursor-moves/CursorCastEnsemble.tsx) · card `collab-cursor-moves` · Calm: use as it is

- **What you see:** Named coloured cursors fly onto a whiteboard with sticky notes and a blank brief card; name tags and avatars follow. One of them types the title "Ship a launch film by Friday." letter by letter. The status turns green, the progress bar moves on, and the cursors gather round the card.
- **How it works:** Five named cursors fly in on springs (damping 15, stiffness 80, mass .9), then drift on two sine waves (.055 and .021 rad/f, 40 and 26px in x), each with its own phase. The typing cursor hangs on a zero-width inline anchor at the caret, so it follows line wraps. Matching avatars pop at the same time. Slow push 1 to 1.045.
- **Timing (30 fps):** 156f. Entries f2, 7, 11, 16, 22; name tags 10 to 12f later over 12f; typing f48-108 at 1.6 to 2.4f per letter, plus .9f after spaces; status flips f106; gather f98 for 28f.
- **Use for:** Team collaboration products.
- **Combine with:** `panel-to-canvas` (cards land on the board)
- **Choose it instead of:** cursor-flyover operates the UI; here cursors are the cast.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Do not cover text; keep 25% of the drift after gathering, or the cursors look frozen. The typing cursor must not drift while it types. In the demo the status starts to flip about 2f before the last letter: start it after typing ends.
- **Recipe, code and clip disagree:** The code header says typing ends at f104; the calculated letter times end at f108.

### `glass-pill-dictation-typing`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/glass-pill-dictation-typing.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glass-pill-dictation-typing.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/glass-pill-dictation-typing/GlassPillDictationTyping.tsx) · Calm: use as it is

- **What you see:** A blurred glass bar lands over a warm orange glow and a caret types "Cut a launch film for my app". The glow fades as the sentence finishes, the caret disappears, and it holds.
- **How it works:** Fixed 1240x132 pill, scale 1.25 to 1 on snappy, blur 6 to 0, backdrop blur 26px with saturate 1.3. Warm gradient inside the glass, faint left to strong right. One value g (1 to 0) fades the inner light, the glow behind, the floor glow and the voice button from solid to outline.
- **Timing (30 fps):** 100f. Opaque in 2f, land 20f, blur clears in 14f, caret in f2-4, type f8-64 at 2f per letter, glow fades f10-72 on smooth, caret out f66-74, then hold.
- **Use for:** AI or voice prompt box entrance.
- **Combine with:** `diagram-cascade` (prompt produces a result)
- **Choose it instead of:** voice-waveform-live shows recording; this is a quiet input.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Keep width fixed and put the glow behind the glass.

### `hashtag-to-pill-materialize`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/hashtag-to-pill-materialize.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/hashtag-to-pill-materialize.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/hashtag-to-pill-materialize/HashtagToPillMaterialize.tsx) · Calm: use as it is

- **What you see:** On white, "#shots" types beside a steady red cursor. It instantly becomes a wide grey pill with a clapperboard icon, holds, then shrinks and slides left. Another instant cut reveals a cream note page titled "My favorite shots" with the pill in place, now green.
- **How it works:** Two one-frame hard cuts around one move. Text stays 132px across the first cut; an icon replaces the #. Pill 740x236 settles 1.03 to 1 in 3f, then translate and scale to 0.554 share bezier(0.5,0,0.25,1). transformOrigin is 0 0. The pill's 10px lift shadow drops to 0 as it lands. SpeedBlur (max 7) during the slide.
- **Timing (30 fps):** 120f. Typing from f8 at 4-6f per letter. Cut to pill f48, move f66-80, cut to page f83, then still.
- **Use for:** Tags, labels or categories in notes and organising apps.
- **Combine with:** `type-and-filter` (search by the new tag); `document-typewriter-reveal` (continue writing the page)
- **Choose it instead of:** input-morph-assemble is the smoother morph family; choose this for crisp hard cuts.
- **Needs:** Fixtures: Polish; Futura or similar font
- **Watch out:** Do not soften the cuts into fades. Keep transform origin at 0 0 or the pill lands off target. Do not blink the cursor.

### `picker-carousel-feature-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/picker-carousel-feature-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/picker-carousel-feature-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/picker-carousel-feature-cycle/PickerCarouselFeatureCycle.tsx) · Calm: use as it is

- **What you see:** On pale grey, a white pill beside a logo tile stays still while feature names roll up through it, each stopping sharply and resting. The centre name is bold with an icon; neighbours are grey and fade out.
- **How it works:** The pill stays fixed and the list moves through it with translateY, one 34px row per step, outQuint. By distance from centre: opacity 1/.55/.18, size 17 to 14px, icon only near the focus. After each landing the pill pulses scaleY 1 to 1.06 to 1. Light vertical SpeedBlur on the fast part. Top and bottom fade with an alpha mask.
- **Timing (30 fps):** 108f. 5 steps between f5 and f102, about 19f each: 12f move, then 7f still (5/14 of the step). The pill pulse uses the first 4f of the still part.
- **Use for:** Naming features one by one.
- **Combine with:** `segmented-thumb-hero` (another control)
- **Choose it instead of:** chip-grid-single-select-blackout shows all options at once.
- **Needs:** Fixtures: Motion, Polish, Brand
- **Watch out:** Without the rest it reads as a loader. Pixel values are on a 480x270 stage: multiply by 4 at 1080p. Do not move the pill, only the list.
- **Recipe, code and clip disagree:** Code comment says 4 to 5f of stillness per step; the numbers give about 7f.

### `segmented-thumb-hero`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/segmented-thumb-hero.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/segmented-thumb-hero.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/segmented-thumb-hero/SegmentedThumbHero.tsx) · Calm: use as it is

- **What you see:** A large Prompt / Film switch floats up on pale grey. A big cursor glides in and clicks Film; the white thumb stretches and slides across, and a new icon pops in beside the word. It holds.
- **How it works:** Control rises 200px on spring damping 14, stiffness 120. Thumb edges run separately: front ease-out power 4, back ease-out quad, so it stretches up to 25% mid-slide, then a small 1.5% bounce. Label colours follow the thumb. New icon pops on spring damping 10, stiffness 220, mass .6. Cursor shrinks 14% on click; ripple grows to 260px.
- **Timing (30 fps):** 110f. Control from f0. Cursor 20-44 ease-out cubic, click f48, ripple 48-60, thumb slide 52-60, old icon shrinks 52-58, new icon from f60, bounce 60-66. Hold to 110.
- **Use for:** Mode switch close-up.
- **Combine with:** `theme-sweep-toggle` (switch then changes theme)
- **Choose it instead of:** chip-grid-single-select-blackout suits many options.
- **Needs:** Fixtures: Fixtures, Polish
- **Watch out:** Collapse the old icon's width as well as its scale, or the label stays off centre. Drive both thumb edges from the same start and end frames. Put the ripple at the cursor tip.
- **Recipe, code and clip disagree:** Code comment says the thumb stretches about 10%; the two curves give up to 25%.

### `theme-sweep-toggle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/theme-switch-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/theme-sweep-toggle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/theme-switch-moves/ThemeSweepToggle.tsx) · card `theme-switch-moves` · Calm: use as it is

- **What you see:** Close on a calendar app, a cursor clicks a sun switch that becomes a moon. While the camera pulls back to the whole app, a slanted dark edge with a warm glow crosses it from right to left, and everything behind the edge is in dark theme. It then holds.
- **How it works:** One layout component is drawn twice, day and night palette. A clip-path polygon with a 15deg edge reveals night right to left, from the switch side, on (.3,0,.35,1). Edge: 3px white line, orange band 70-240px wide by speed, cool blue glow. Camera zoom 2.0 to 1.0. Knob spring 16/210 while the sun masks into a moon.
- **Timing (30 fps):** 140f. Pointer in 0-8, click f8, icon turns 9-21, camera 10-40, sweep 14-78, then date pill, now line and window rim light up in turn 76-96. 2% push from f40 to the end.
- **Use for:** Dark mode reveal.
- **Combine with:** `segmented-thumb-hero` (control before it)
- **Choose it instead of:** palette-theme-ripple spreads as a circle.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Share one layout component and swap colours by hand, never an invert filter, or the edge shows a jump. Paint the stage 260px past the frame for the close-up. Split the vignette along the same edge.
- **Recipe, code and clip disagree:** Site says 38-frame sweep; code runs f14-78 (64f). Code comment says a 2px core line; it is drawn 3px.

### `palette-theme-ripple`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/theme-switch-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/palette-theme-ripple.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/theme-switch-moves/PaletteThemeRipple.tsx) · card `theme-switch-moves` · Calm: use as it is

- **What you see:** A colourful light gallery app blurs and darkens as a white command palette opens. "dark" is typed and the first row turns red. The panel closes, and from its centre a circle of dark theme spreads until the whole app is dark. Nothing in the layout moves.
- **How it works:** Command panel drops on a spring (17/190). On enter it collapses like an old TV: scaleY to .012, then scaleX to .008, then a white dot holds 5f. The dark page sits on top, clipped by circle() growing 6 to 1260px on bezier(.2,.55,.3,1), and settles 1.035 to 1. A 3px bright ring follows the edge, a fainter one 4f later. Same layout in both themes.
- **Timing (30 fps):** 156f. Panel f12, typing f24-37 at uneven gaps, enter f46, line f48-52, dot f52-56, held to f61, ripple f61-95, dark glow f95-112, then hold with 1.2% push.
- **Use for:** Command menu changing the theme.
- **Combine with:** `type-and-filter` (more keyboard control)
- **Choose it instead of:** theme-sweep-toggle uses a straight edge.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Ripple centre, panel centre and dot must be one point (960,452). Fade the panel content in the first 3f of the squash. The largest radius must reach the far corner.

### `type-and-filter`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/type-and-filter.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/type-and-filter.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/type-and-filter/TypeAndFilter.tsx) · Calm: use as it is

- **What you see:** Close on a real project page, "nano-lab" is typed in the search box. The camera pulls back, the other cards fade out and one card moves up into first place. A cursor clicks it, its outline turns amber, and the camera moves in on it. The page in the clip is partly in Chinese.
- **How it works:** Camera zoom 2.0 on the search box, out to 1.0 for the filter, in to 2.2 on the click. 25 cards fade, sink 8px and blur, .4f apart. The match moves to the first slot over 10f by bezier(.35,0,.2,1), lifting midway. Pointer travels on an arc at constant screen size. Two click rings, then an outline.
- **Timing (30 fps):** 73f. Type from f10 at 3f per letter, last letter f31. Pull back f34-46, filter from f42, 5f per card, pointer f46-57, click f58, second ring f61, push in f56-72.
- **Use for:** Search feature demo.
- **Combine with:** `flash-cut` (covers the page change)
- **Choose it instead of:** autolayout-gap-dial changes spacing, not results.
- **Needs:** Fixtures: PageCam2D, Polish, live-layout.json, live card screenshots
- **Watch out:** Match must land in a real grid slot. Cover the placeholder in the screenshot with a patch before typing over it. Leave about 11f between the last letter and the filter. Keep the caret solid while typing.
- **Recipe, code and clip disagree:** The card's frame numbers (128, 160, 176) come from the full template; subtract 118 to get the demo frames.

### `voice-waveform-live`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/voice-waveform-live.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/voice-waveform-live.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/voice-waveform-live/VoiceWaveformLive.tsx) · Calm: use as it is

- **What you see:** A cream recording capsule appears under "Describe your next shot...". Spoken words appear one by one in orange and turn dark while small bars scroll from the right and flatten in the pause. At the end the text shrinks into an orange sent bubble and the button becomes a tick.
- **How it works:** 64 bars, gap 5px. Bar i reads the signal at f-(63-i)*1.6, so history flows left. Height = talk envelope x syllable noise x sin^.8 centre weight x jitter, max 150px, floor 6px dots. Words rise .22em from 10px blur, accent colour then ink. Submit: button 1 to .82 to 1, bars collapse to .06, text scales to .72 into a bubble. Seeded noise only.
- **Timing (30 fps):** 172f. Entry 14f. Speech f15-57 and f80-124, silent between; envelope rise 5f, fall 7f. Each word 8f. Submit f126: button 9f, collapse 12f ease-in, bubble f128-150, Sent line and idle capsule from f140. Hold about 18f.
- **Use for:** Voice assistant or dictation.
- **Combine with:** `glass-pill-dictation-typing` (quiet prompt variant)
- **Choose it instead of:** glass-pill-dictation-typing has no live waveform.
- **Needs:** _fixtures Polish, Look, Brand; mic, arrow and tick are inline SVG
- **Watch out:** The wave is synthetic and word times are typed by hand: with a real voice, match both to its audio. The pause must truly fall to dots. Under 40 bars looks like an equaliser. Never use Math.random.
