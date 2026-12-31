# Video ShotCraft styles: Opening & Brand

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Opening & Brand (11 styles)

### `brand-ink-open`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/brand-ink-open.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/brand-ink-open.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/brand-ink-open/BrandInkOpen.tsx) · Calm: use as it is

- **What you see:** On warm paper white a small gold cross-hair draws itself. The serif wordmark prints below it letter by letter, each letter landing from large and blurred to sharp, with short gold glints under them. A tiny spaced subtitle types on with a block cursor. The lockup rests, then lifts slightly, shrinks and fades.
- **How it works:** SVG strokes drawn with dashoffset make the cross-hair. Each letter goes from scale 1.6 to 1 (origin centre bottom) with blur 6px to 0, opacity, and an amber glint under it. Subtitle is a character count per frame. Exit moves the whole lockup up 40px, minus 12% scale, fade.
- **Timing (30 fps):** 104f in the code. Cross-hair: vertical line 0-9, horizontal 8-18, both fade 24-34. Letter i starts at 10+3i, 12f each on (.2,.7,.25,1). Subtitle from f28 at 0.7f per character, complete title still about f64-97. Exit 97-104.
- **Use for:** Quiet first shot of a brand or product film, before any interface is shown.
- **Combine with:** `crane-rise-reveal` (calm name first, then the product); `ui-strip-away-outro` (brand closes the film as it opened); `spotlight-hero-card` (handover from name to one feature)
- **Choose it instead of:** letterspace-materialize draws the letters as strokes; blur-slide is a plain sentence entrance. Choose this one for a printed, paper feel with a serif name.
- **Needs:** _fixtures/Brand only; a serif font
- **Watch out:** Hold under 1 second reads as rushed: keep 30f. Cross-hair must fade out or it competes with the name.
- **Recipe, code and clip disagree:** Demo sits in the typography folder although the category is opening. The code's own comment gives an older, shorter hold (46-76); the running code holds until f97.

### `crane-rise-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/crane-rise-reveal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/crane-rise-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/crane-rise-reveal/CraneRiseReveal.tsx) · Calm: use as it is

- **What you see:** A tight view of a white data table with one blue highlighted row. The camera pulls back and up until the whole dashboard stands in the frame with a margin, while a big total counts up. Last, that row's bar fills and its status changes from Rendering to Rendered. It rests.
- **How it works:** One camera progress drives scale 3.0 to 1 and the focus point together. Other rows go 38% to 100%. Each off-screen row gets a soft colour wash when the camera edge passes it, drawn outside the motion blur. Header number counts along, dot grid moves at .35. CameraMotionBlur (shutter 150) only for the fast part. Chip change on spring damping 16, stiffness 190.
- **Timing (30 fps):** 165f. Hold 24f with a 1.5% push, rise 102f on bezier(.2,0,.25,1), landing and rest 39f. Rows brighten f22-50. Wash 3f in, then 18f out from 6f after the start. Motion blur f26-63. Chip flips f134, tick done f148.
- **Use for:** From one detail to the full product: dashboards, trackers, admin tools.
- **Combine with:** `brand-ink-open` (name first, then the reveal); `spotlight-hero-card` (after the overview, pick one card); `value-stagger-gradient` (figures arrive once the page is wide)
- **Choose it instead of:** pull-back-isolation isolates the subject; drone-dive-landing goes the other way, in. Use this to go from one row to the entire screen.
- **Needs:** @remotion/motion-blur; shared _fixtures: Polish, Look, Brand
- **Watch out:** Under 80f the row wash cannot keep up, over 130f drags. On white, brightening is invisible: darken or tint instead.
- **Recipe, code and clip disagree:** Card gives start scale 3.0 in values and 3.2 in its traps; code uses 3.0. Card asks 30f still; only about 17f are left after the chip finishes.

### `dataviz-landscape-open`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/dataviz-landscape-open.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/dataviz-landscape-open.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/dataviz-landscape-open/DatavizLandscapeOpen.tsx) · Adapt: tone it down first

- **What you see:** In the dark, one green stream of light runs toward the horizon like a road; thinner streams then join it from the sides. Small labels hover over the lines while the camera glides slowly forward. A two-line title, "Every shot, one film.", rises at the top left and it settles.
- **How it works:** Hand-written perspective projection (no 3D library): focal length 1100, camera height 220, horizon y 420. A sine-curved main path plus 11 bezier branches are projected per frame; width and fog follow depth, and near lines go to an 11px blur layer. Vanishing point about one third from the right (x 1279). Labels appear with a 6px blur to 0.
- **Timing (30 fps):** 180f. Main line 0-36. Branches start f4 to f47, 3-5f apart, 34f each. Six labels f44-96. Title from f104, settled about f146; end glow 118-168. Camera travels 950 units on bezier(.3,.3,.55,1): steady start, slow stop.
- **Use for:** Mood opening for data, finance, AI or infrastructure brands. Once per film.
- **Combine with:** `text-column-converge` (many sources, then the message); `bezier-source-converge-merge` (same idea explained with real sources); `brand-ink-open` (light resolves to the name)
- **Choose it instead of:** bezier-source-converge-merge is a flat diagram with sources; flyline-arc links points. Choose this for atmosphere, not explanation.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Heavy to redraw live on a web page: use it as rendered video. It is a backdrop, so do not ask viewers to read data in it.
- **Recipe, code and clip disagree:** Code comment says branches grow over f8-70, 4-6f each; the code runs f4-81, 34f each.

### `fracture`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/fracture.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/fracture.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/fracture/Fracture.tsx) · Loud: only on request

- **What you see:** On a dark empty stage 25 blue tiles tumble in from different depths and lock into one poster with a logo, from the centre outward. It rests for about a second, then every tile flies off while spinning and the stage is empty again.
- **How it works:** 5x5 tiles, each a crop of one 380x230 poster, perspective 900, all in a 480x270 design space scaled up. Seeded start offsets up to 450/300/490px and 180 degrees on three axes. Delay = ring distance x .045. A 2.5 degree damped wobble marks landing. Exit pushes tiles out with up to 150 degrees extra spin. Tiles darken as they turn. CameraMotionBlur only in flight.
- **Timing (30 fps):** 156f. Gather f0-81 on bezier(.42,0,.3,1), 53f per tile, centre first, corners last. Text lights f65-81. Hold to f108 with a 3% push. Exit f108-150, 28f per tile, cubic ease-in.
- **Use for:** Loud poster or event reveal on a strong music hit.
- **Combine with:** `trailer-bumper` (fast hook before the poster forms); `flash-cut` (hard exit into the next shot)
- **Choose it instead of:** drift-assembly brings parts together gently; exploded-view separates parts with meaning. Choose those for a calm film, this for an explosion.
- **Needs:** @remotion/motion-blur; shared _fixtures: Motion, Polish, Brand
- **Watch out:** Tiles that exit too late stay stuck at the frame edge: finish by t=.97. Never fade them out; move them off. Keep the logo off the seams.
- **Recipe, code and clip disagree:** Card text and code use bezier(.42,0,.3,1) for landing; the card's table says inOutCubic. The card gives exit distance as 620-880px; the code uses that sideways but 470-690px vertically.

### `icon-field-colorize`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/icon-field-colorize.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/icon-field-colorize.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/icon-field-colorize/IconFieldColorize.tsx) · Adapt: tone it down first

- **What you see:** On a dark warm stage small grey icon tiles pop up from the centre outward until they fill the screen. After a pause, waves of colour run down the rows, amber at the top to red at the bottom. Then the centre darkens and a title rises there.
- **How it works:** 170 key-like tiles of 66px on a 108x106 grid, alternate rows shifted half a cell. They appear from the centre outwards with seeded noise: scale .6, 1.06, 1, 10px rise. Four colour waves (gold, amber, orange, coral) start from rows 0, 3, 5, 8 and run down. Each tile is wiped top to bottom with clip-path inset, 1.22 pop, then a white flash and glow.
- **Timing (30 fps):** 170f. Entry: 10 batches 4.4f apart, starts to about f45. Dim 12% f56-66. Waves start f66, 72, 78, 84: 1.4f per row, .25f per column, 4f per tile, done about f95. Dark veil f118-140, title from f124.
- **Use for:** Show the breadth of features, apps or integrations, then brand it in one move.
- **Combine with:** `integration-hub-map` (from many icons to how they connect); `logo-shrink-wordmark-lockup` (coloured field gives way to the name); `bento-light-up` (next: the few features that matter)
- **Choose it instead of:** chip-grid-single-select-blackout picks one out of many; bento-light-up lights a few large cards. Use this for sheer number.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Fading colour in looks muddy on dark: wipe it. All rows in one frame reads as a swapped picture. Calmer: one colour, no pop.
- **Recipe, code and clip disagree:** Card header says a rest of about 10f, its text and the code comment say 18f.

### `letterspace-materialize`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/letterspace-materialize.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/letterspace-materialize.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/letterspace-materialize/LetterspaceMaterialize.tsx) · Calm: use as it is

- **What you see:** A violet dusk landscape over still water. Tiny white marks appear across the sky at the same moment and grow into one widely spaced wordmark, all letters finishing together, with a soft glow and a faint reflection. Then stillness.
- **How it works:** Every letter is one stroke path with pathLength 1, drawn by dash offset from the same progress on bezier(.5,0,.3,1), no stagger. Thin 5.5px lines, 30px gaps. Glow rises in the last 30% of the drawing and falls after it. Faint mirrored copy in the water. The word stays still while the vector dusk scene pushes in slowly: far 1.02, near 1.035.
- **Timing (30 fps):** 105f. Rest 16f, drawing f16-68 with no stagger, glow falls f68-82, final hold 37f.
- **Use for:** Premium brand opening, calm trailer title, chapter card.
- **Combine with:** `text-as-mask` (name first, then a window to the product); `crane-rise-reveal` (slow name, slow camera); `sheen-sweep` (one light pass on the next card)
- **Choose it instead of:** draw-svg-trace traces a drawing or logo; brand-ink-open prints letters one by one. Use this when the name should appear as one object.
- **Needs:** shared _fixtures: Polish; letter paths must be redrawn for your own name
- **Watch out:** Staggering the letters was rejected by the author: a name is one object. Needs stroke paths, not a normal font.

### `magician-card-flourish`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/magician-card-flourish.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/magician-card-flourish.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/magician-card-flourish/MagicianCardFlourish.tsx) · Loud: only on request

- **What you see:** A blue starburst flashes on black and a tiny card leaves it, spinning along an arc toward the viewer. It stops facing front and nearly fills the height. A sheen crosses it once and a headline rises on the right.
- **How it works:** Card flies from scale about .10 with true perspective scale F/(F+z), F 900, z 14000 to 0, on an arc (470px right, 230px up) back to x 700. Spins 13 whole turns around its diagonal axis with rotate3d, perspective 1300x1.72. Final scale 1.72. CameraMotionBlur (shutter 150, 7 samples) wraps only the flight. Sheen is a clipped screen-blend band.
- **Timing (30 fps):** 156f. Flash 0-9 (tail to 12), flight 9-57 with slow first 7f, freeze at f57 without bounce, light pulse 57-79, sheen 65-91, headline 67/74, subline 86, then hold.
- **Use for:** Showy launch of a card, ticket, pass or collectible.
- **Combine with:** `sheen-sweep` (same card, one calm light pass); `paparazzi-flash` (award mood after the freeze)
- **Choose it instead of:** card-flip-reveal turns once with meaning; tilt-reveal is quieter still. Choose this only when a trick is wanted.
- **Needs:** @remotion/motion-blur; shared _fixtures: Polish, Look, Brand
- **Watch out:** Turns must be a whole number or the card stops at an angle. Lay the card out at final size or the text is soft. Stop dead, no bounce.

### `orbit-ring-title-open`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/orbit-ring-title-open.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/orbit-ring-title-open.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/orbit-ring-title-open/OrbitRingTitleOpen.tsx) · Adapt: tone it down first

- **What you see:** Eight dark product cards spread from the centre into a wide oval ring and circle slowly while their contents start to play. In the middle a headline (in Chinese in the clip) sharpens letter by letter and a lime marker block sweeps over the key phrase.
- **How it works:** Cards 400x225 on an ellipse 720x380, constant .3 rad/s, never tilted. sin(angle) drives depth: scale +/-12%, z-order, blur up to 1.6px, dimming. Remotion Freeze holds card content. Letters: blur size/6 to 0, drop in the first third. Marker block grows by scaleX on spring damping 20, stiffness 190; two clipped text copies flip the letter colour at its edge.
- **Timing (30 fps):** 150f. Ring .62 to 1 in 24f, card content plays from f24. Line 1 letters from f10, 1f apart; line 2 from f18, 2f apart, clear by f58. Marker from f50, settled about f64. Small line 60-76. Push 2.5% from f40.
- **Use for:** Opening for a gallery, template library, multi-feature app or agency reel.
- **Combine with:** `title-demote-to-label` (headline becomes a label for what follows); `spotlight-hero-card` (from all cards to one); `mosaic-reframe` (ring gives way to an ordered layout)
- **Choose it instead of:** carousel-3d makes the cards the content and steps through them; here they are the backdrop of a title.
- **Needs:** shared _fixtures: Polish, Look, Brand; Freeze from remotion; custom card contents
- **Watch out:** Faster than .5 rad/s strobes; more than 15% depth scale becomes a tunnel. Replace the neon marker with weight or brand colour.
- **Recipe, code and clip disagree:** An exit at f118 exists in the code but is switched off (HANDOFF_EXIT = false).

### `spotlight-hero-card`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/spotlight-hero-card.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/spotlight-hero-card.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/spotlight-hero-card/SpotlightHeroCard.tsx) · Calm: use as it is

- **What you see:** A page lies in the dark. A soft round light visits a few cards and settles on one. The camera moves in at an angle and the card lifts off the page, brightly lit, with a thin warm light running along its edge. A headline appears beside it and a yellow marker block sweeps over its second line. At the end the card sinks back slightly and rests.
- **How it works:** Page darkened .90-.94 with multiply; after the lock, a card-shaped soft hole in page space. PageCam2D: zoom .8 to 2.6, rotateY 34, rotateX 8, rotateZ 2, perspective 1200, then locked. Card lifts translateZ 110px on bezier(.2,1.25,.3,1); 4px float, 40f period; press .997 just before landing. Shadow is a separate box-shadow that grows with height. A 3D note uses the same camera.
- **Timing (30 fps):** 172f. Lamp on f1-6. Light rests 6f at each of 3 stops, 3f moves, locks f34. Camera f40-58. Lift f56-66, float 58f, edge light f68-82 then weaker f88-108, note f70, re-seat f124-142, 30f hold.
- **Use for:** Point at one feature on a real page: the hero feature of a launch film.
- **Combine with:** `crane-rise-reveal` (overview first, then this one card); `sheen-sweep` (alternative light, not both at once); `title-demote-to-label` (name the feature beside it)
- **Choose it instead of:** corner-spotlight-reveal and spotlight-sweep light a whole surface; contact-shadow-lift only lifts. Use this for the full arc on one card.
- **Needs:** shared _fixtures: Polish, Look, Brand, PageCam2D; page screenshot and _textures/live-layout.json with card positions
- **Watch out:** Glints on every card were rejected: one hero only. No slow zoom in the hold. On the web use rotateY 8-14, not 34.
- **Recipe, code and clip disagree:** Card says 2-3f pauses at each light stop; the code does the reverse: 6f rests with 3f moves.

### `stroke-segment-build`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/stroke-segment-build.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/stroke-segment-build.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/stroke-segment-build/StrokeSegmentBuild.tsx) · Loud: only on request

- **What you see:** On a dark wall, separate pink neon tube pieces flicker on in a scrambled order and make no sense yet. After a short silence the last pieces strike and the word SHIP is suddenly readable, with a surge of light and a long rest.
- **How it works:** The word is cut into 16 stroke segments, started from a fixed ORDER list; unlit ones are not rendered. Each flickers through opacity 0, 1, .12, .95, .4, 1, then rests at .58 with a 3.5% hum. The last three are the key pieces. At the reveal all go to 1 and surge to 1.25, scale 1.02. A blurred mirror copy gives a reflection.
- **Timing (30 fps):** 165f. First 13 segments start f12-72, gaps shrinking; 14f silence; key pieces at 86, 93, 99; 7f per strike; reveal f105; surge 3f up, 19f down; subtitle f113-129; hold to 165.
- **Use for:** Teaser for a one-word message or launch date.
- **Combine with:** `white-flash-logo-simplify-cut` (tension, then the clean mark); `neon-frame-orbit-drop` (same neon world)
- **Choose it instead of:** draw-svg-trace draws in reading order with no suspense; letterspace-materialize is the calm version. Use this to hide the word until the end.
- **Needs:** shared _fixtures: Polish, Look, Brand; hand-drawn letter segments
- **Watch out:** If the word can be guessed early the shot is dead: keep the key strokes for last. Without the neon look, thin plain strokes suit calm brands.

### `text-as-mask`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/text-as-mask.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/text-as-mask.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/text-as-mask/TextAsMask.tsx) · Calm: use as it is

- **What you see:** The huge word SCALE acts as a window: a blue chart moves inside its letters. The word draws in slightly like a breath, then grows until one letter covers the frame and the dashboard inside it takes over the full screen.
- **How it works:** Text mask at 470px, weight 900, about 72% of the width. Reveal scale 1.04 to 1 with a clip wipe. Picture at 1.32 drifts 300px on bezier(.3,0,.7,1) and is counter-scaled. Mask dips to .965, then opens in log space: s0*(46/s0)^(t^1.8), origin in the L stem, which slides to centre. A full-screen layer fades in when t^1.8 is .86 to .95.
- **Timing (30 fps):** 165f. Entrance 16-18f, drift f18-96, breath f96-104, opening f104-128, full-screen layer takes over at about f127, picture settles at f132 (4f after the mask), hold 33f.
- **Use for:** Turn a brand name or one-word promise into the product itself.
- **Combine with:** `crane-rise-reveal` (full-screen product continues); `letterspace-materialize` (name first, then the window); `blur-slide` (short line after landing)
- **Choose it instead of:** letterform-zoom flies through a letter to the next scene; mask-wipe changes scenes by shape. Choose this when footage must live inside the word.
- **Needs:** shared _fixtures: Polish, Look, Brand; your own footage or screen; a very bold font
- **Watch out:** Zoom origin must be inside a solid stroke, not a letter's hole. Pale content looks like white text: use dark, rich content.
- **Recipe, code and clip disagree:** Card gives 46x in its values and 26x in its traps; code uses 46x. Card and comments say the text wipes up from the baseline; the clip in the code opens from the top down.
