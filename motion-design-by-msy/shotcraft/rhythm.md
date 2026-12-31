# Video ShotCraft styles: Rhythm

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Rhythm (8 styles)

### `paparazzi-flash`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/beat-cut-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/paparazzi-flash.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/beat-cut-moves/PaparazziFlash.tsx) · card `beat-cut-moves` · Loud: only on request

- **What you see:** An award card on a dark logo wall, seen through a camera viewfinder, while small flashes twinkle. Focus brackets close, a white flash fires and the picture cuts closer; twice more until only 'Take 1' fills the frame. It then rests, and a small SAVED mark appears.
- **How it works:** Pushing live scene (1.04 to 1.1), then hard cuts between three frozen crops using CSS zoom 1.0, 1.6, 2.8. White layer .95 to 0, 2px seeded shake while it fades, new view settles from scale 1.03 and 16px above. Stills are slightly desaturated with more contrast. Focus brackets shrink from 1.3x to the next target and turn gold 3f before the flash.
- **Timing (30 fps):** 140f. Live 30f, flashes at 30, 52, 70. White and shake 4f, settle 6f, exposure 7f. Brackets start 8-9f before each flash, close in 6f. Final hold 70f, push 1 to 1.015 from f76; SAVED label f84.
- **Use for:** Awards, a key number, a big claim.
- **Combine with:** `sheen-sweep` (quiet light after the flashes); `title-demote-to-label` (number becomes a label)
- **Choose it instead of:** flash-cut is one flash between two scenes; jump-cut-punch-in has the same three steps without flashes.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Needs shutter sounds on the cuts. Once per film. Flash fade over 6f loses the shutter feel. Flashing light can harm sensitive viewers.

### `beat-step-list-theme-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/beat-step-list-theme-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/beat-step-list-theme-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/beat-step-list-theme-cycle/BeatStepListThemeCycle.tsx) · Adapt: tone it down first

- **What you see:** 'Make it' stands beside a pill holding a word in a vertical list. On each beat the list jumps up one row, the pill catches the next word, and pill colour, background and typeface change: modern, playful, expressive, BOLD, yours. It rests on yellow with a small tagline.
- **How it works:** The pill stays fixed and the list moves by 176px rows. One clock drives list, colours and pill width: 1-(1-t)^3.2. Pill squash 1.14, .96, 1. The pill is a clipped copy of the list, so words change colour and font at its edge. Speed blur on the jump.
- **Timing (30 fps):** 140f. Lead-in 30f, then beats at 30, 48, 66, 84 (18f each): 6f jump, 12f still. Closing line rises word by word from f90 to about f115, then about 25f still apart from a 3% push.
- **Use for:** Themes, styles, moods or audiences of one product, cut to music.
- **Combine with:** `palette-theme-ripple` (then show the theme on real UI); `blur-slide` (calm closing line)
- **Choose it instead of:** pill-slot-cycle and vertical-word-roll-blur-cycle change only the word; here the whole scene changes with it.
- **Needs:** shared _fixtures: Polish, Look, Brand; system fonts
- **Watch out:** Beat under 12f is unreadable, jump over 10f turns into scrolling. Keep backgrounds equally dark. Leave words below the last one.

### `comic-panel-split`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/panel-grid-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/comic-panel-split.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/panel-grid-moves/ComicPanelSplit.tsx) · card `panel-grid-moves` · Loud: only on request

- **What you see:** A camera lens stands in the dark, then slanted cuts split the frame into three comic panels, each a different framing of the same lens, with small caption boxes. After a beat the last panel sweeps across the frame and becomes a poster with a two-line title.
- **How it works:** Panels are clip-path shapes over one SVG lens with three camera transforms. Slanted seams (12 degrees) are a paper core with ink edges, 18px, drawn downward in 3f. Panels pop from 1.07 to 1 with a cream flash. In the freeze the lens still works: focus ring turns 26deg, aperture closes. Panel three's left edge then sweeps to fill the frame, with speed blur.
- **Timing (30 fps):** 156f. Full view 20f, one cut every 4f (20, 24, 28), pop 5f, captions 7f later, hold f35-64, sweep f64-80 including 2f pull back, title from f82, poster hold about 50f.
- **Use for:** Several angles of one physical product, playful brands.
- **Combine with:** `exploded-view` (then look inside the product); `paper-title-card` (printed look continues)
- **Choose it instead of:** quad-split-parallel-scenes shows four different events; mosaic-reframe rearranges tiles. Here all panels show one subject.
- **Needs:** shared _fixtures: Polish, Look, Brand; vector drawing of the product
- **Watch out:** Different content in each panel reads as a layout, not a comic. Use vector or high resolution art: zoom reaches 2.45x.

### `quad-split-parallel-scenes`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/quad-split-parallel-scenes.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/quad-split-parallel-scenes.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/quad-split-parallel-scenes/QuadSplitParallelScenes.tsx) · Adapt: tone it down first

- **What you see:** Four tiles run at once: a browser types an address and opens a page, a terminal runs a command and zooms hard into "promo.mp4 ready", three big words drop in on orange, and a cursor clicks through Approve and Publish. All four stop on their end state and form one poster.
- **How it works:** Four 948x528 tiles with 8px gaps, each on its own schedule from ramp calls. Browser pushes 1 to 1.1 over the whole shot; terminal zooms 1 to 1.85 with a 5px blur in the middle; words overshoot; cursor follows a quadratic curve.
- **Timing (30 fps):** 90f. Main action 0-62f. Heavy events never share a frame: words 14/30/49, clicks 25/52, terminal zoom 37-47, page 44, notice 56. End hold 62-90; view counter runs to 86.
- **Use for:** Many things happening at the same time: the dense middle of a film.
- **Combine with:** `blur-slide` (one quiet line after the density); `logo-shrink-wordmark-lockup` (dense beat, then the name)
- **Choose it instead of:** comic-panel-split is one subject; bento-light-up shows calm cards.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Never let two tiles make a big move on the same frame. Rebuild the schedule if you swap content. Over 2s needs new events.
- **Recipe, code and clip disagree:** The card says heavy events are 3 to 6f apart. In the code the gaps between the main events run from 3f to 11f.

### `jump-cut-punch-in`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/rhythm-interrupt-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/jump-cut-punch-in.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/rhythm-interrupt-moves/JumpCutPunchIn.tsx) · card `rhythm-interrupt-moves` · Adapt: tone it down first

- **What you see:** A dashboard is shown whole and still. The picture jumps closer to one card, then closer again, with no movement between the steps. In the last step the card gains an outline and its neighbours are greyed. It stays there.
- **How it works:** CSS zoom (not transform, so text stays sharp) switches between 1.0, 1.6 and 2.6 around one fixed origin, the card centre (1071, 817). No tween on the jumps. Inside each step a slow .8% push by transform scale. A 2f brightness dip to .92 marks each jump. The target card's ring gets stronger at the last jump; vignette .10, .14, .18.
- **Timing (30 fps):** 135f. Jumps at f35 and f70: 35f wide, 35f medium, 65f close. Push runs through each of the first two steps, but only 16f in the last, then 49f fully still.
- **Use for:** Push attention to one number without a flashy effect.
- **Combine with:** `hit-counter` (the number then counts); `marker-underline-title` (mark what was found)
- **Choose it instead of:** crash-zoom-punch moves through the zoom; paparazzi-flash adds flashes. This one is plain cuts.
- **Needs:** shared _fixtures: Fixtures, Polish
- **Watch out:** Steps under 1.5x look like a glitch. Keep one origin: left and top must be recalculated for each zoom. Freeze the grain too, or the end is not still. Needs a tick sound or it reads as lost frames.

### `sakuga-timing-shift`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/sakuga-timing-shift.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/sakuga-timing-shift.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/sakuga-timing-shift/SakugaTimingShift.tsx) · Loud: only on request

- **What you see:** A tilting card crosses drawing paper in jerky hand-drawn steps under the label "ON 3s". For two frames the picture flips to black with white rays, the label changes to "ON 1s", and the card dashes smoothly back to the centre and settles.
- **How it works:** Time is quantised with floor(f/3)*3 for the first part, x 140 to 1180, tilt up to 5 degrees, hop and squash per step. At the switch, two impact frames invert the page to ink with radial focus lines. Then raw frames back to centre (x 660) with Easing.out(poly(4)), 40px overshoot, stretch up to 1.3 and speed lines from speed, landing squash .92/1.07.
- **Timing (30 fps):** 150f. Steps 0-48 (about 69px each), impact frames 48-49, dash 48-68, settle to 74, landing squash 72-80, label motion stops at 108, hold about 70f with a 2% push.
- **Use for:** Animation, craft or illustration brands; proof of smoothness.
- **Combine with:** `wireframe-draw-on` (sketch first, then motion); `anime-impact` (same anime language)
- **Choose it instead of:** freeze-annotate stops time; this changes the frame rate. Only one time trick per shot.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Steps under 30px look like dropped frames. The switch must take one frame and needs a label or sound.

### `freeze-annotate`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/speed-ramp-freeze.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/freeze-annotate.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/speed-ramp-freeze/FreezeAnnotateReal.tsx) · card `speed-ramp-freeze` · Adapt: tone it down first

- **What you see:** White cards slide left under a LIVE timecode. A row of project cards slides past, then stops at once like a paused video. A blue marker circles one card, an arrow and a short note appear, then the row moves on and a pin stays on the card.
- **How it works:** Output frames are remapped to source frames: slope 1, then 0, then smootherstep. Rail moves 26px per source frame with speed blur. In the freeze the target lifts 16px at scale 1.03; other cards fade to .5 and lose 90% colour. Circle is an SVG superellipse drawn by dashoffset, turbulence wobble 6. Spring stiffness/damping: brackets 260/16, pin 240/13.
- **Timing (30 fps):** 158f. Flow 0-45, freeze 45-112 (67f), resume 112-134 (one card, 22f), hold to 158. White flash 4f, circle 54-64, arrow 64-73, note from 66, ink fades and pin lands from 104 (8f).
- **Use for:** Explain or review one item in a moving list.
- **Combine with:** `list-reveal` (list first, then the note); `spotlight-hero-card` (then a closer look)
- **Choose it instead of:** brake-reticle-lock and changelog-scroll-brake brake on an item; here time stops and a hand marks it.
- **Needs:** shared _fixtures: Polish, Look, Brand; _textures/live-layout.json and card images
- **Watch out:** Freeze under 45f is too short. Without a pause signal it looks like a stall. At most twice per film.

### `trailer-bumper`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/trailer-grammar-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/trailer-bumper.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/trailer-grammar-moves/TrailerBumper.tsx) · card `trailer-grammar-moves` · Adapt: tone it down first

- **What you see:** Three very quick, very different shots cut one after another: a dashboard, a project list, one card close up. The screen goes fully black for a beat, then a pale page appears with a large opening title and one line below, and it rests.
- **How it works:** Frame ranges switch views with no transition. Each shot pushes 1 to 1.04 linearly; the third is a 2.2x close-up made with CSS zoom, so text stays sharp. Title: opacity ease-out quad, 44px rise out-cubic, letter spacing .05em to -.012em. Light background fades up from black in 12f. All shots share one vignette and grain.
- **Timing (30 fps):** 140f. Cuts at 0, 9, 18; black 27-33; title 33-49, label from 35, subtitle 39-57, letter spacing done at 63; still 77f.
- **Use for:** Cold open that hooks before the film starts.
- **Combine with:** `brand-ink-open` (title handled more quietly); `crane-rise-reveal` (slow shot after the hook)
- **Choose it instead of:** white-flash-logo-simplify-cut goes through white; flash-cut joins two shots. This one uses black silence.
- **Needs:** shared _fixtures: Fixtures, Polish, Brand
- **Watch out:** Black must be empty. The three shots must look clearly different, and need the small push or they read as slides.
