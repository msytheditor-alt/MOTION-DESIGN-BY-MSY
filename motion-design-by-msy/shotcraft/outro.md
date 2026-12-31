# Video ShotCraft styles: Outro

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Outro (7 styles)

### `grain-dissolve`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/grain-dissolve.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/grain-dissolve.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/grain-dissolve/GrainDissolve.tsx) · Adapt: tone it down first

- **What you see:** On a dark stage with thin corner marks sits { video-shotcraft. Now Live }. The line breaks into boiling grain inside a selection frame with pixel corners, holds as a cloud, then condenses into the larger bold wordmark video-shotcraft, first soft and glowing, then sharp.
- **How it works:** SVG feTurbulence (frequency .9 to 1.3, 2 octaves, seed changing in steps) drives displacement of the text, 0 to 52 and back, plus two-layer bloom. The old line crossfades to the short wordmark while both are noise. 150 sand dots blow out, then get sucked back (ease-in). Hatched frame opens from the centre, one light streak, wordmark scale 1.06 to 1.
- **Timing (30 fps):** 60f, all set as % of the clip length. Break-up 13-28% (outCubic), frame closes 55-64%, condense 60-71% (inOutCubic), sharpen 68-90%, glow settles 88-100%.
- **Use for:** Turning a launch line into the logo at the end of a dark film.
- **Combine with:** `pull-back-isolation` (its black field leads into this); `sheen-sweep` (one quiet light pass on the finished logo)
- **Choose it instead of:** icon-flip-bloom and input-morph-assemble change shape; this changes through noise.
- **Needs:** _fixtures Motion, Polish, Brand; SVG filters
- **Watch out:** Keep the per-instance filter ids (useId) or two copies clash. SVG displacement is slow in Safari. A longer composition stretches every phase, so add the hold outside: the clip ends as the logo gets sharp.

### `logo-shrink-wordmark-lockup`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/logo-shrink-wordmark-lockup.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/logo-shrink-wordmark-lockup.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/logo-shrink-wordmark-lockup/LogoShrinkWordmarkLockup.tsx) · Adapt: tone it down first

- **What you see:** A big glowing violet ring with two gaps spins and shrinks to a small white O, which turns into the brand mark as a thin circle ripples out. The mark moves left, the wordmark appears beside it letter by letter, and a tagline fades in below.
- **How it works:** Outer layer handles x and scale, inner layer the ring rotation (150deg, slowing), so the logo never spins. Ring scale 5.4 to 1 with a 6% settle bump and two ghost copies while fast. Neon arcs crossfade to a white circle, then to the mark. Letters slide 8px with 2.5px blur. Drawn in a 480x270 space, so multiply px by 4.
- **Timing (30 fps):** 132f. Fractions of the shot: ring shrinks .02-.28 on in-out cubic, heals .10-.28, mark swaps in .24-.32, settle .26-.37, ripple .28-.46, move left .34-.47, letters start .46-.70 (each .10), tagline .72-.86.
- **Use for:** End card with logo, name and tagline.
- **Combine with:** `ui-strip-away-outro` (clears the UI first); `sheen-sweep` (one light pass on the finished lockup)
- **Choose it instead of:** icon-flip-bloom flips an icon into the logo; this builds icon, name and tagline from a ring. Best for a round mark.
- **Needs:** _fixtures Motion (DesignStage), Polish, Brand
- **Watch out:** The left shift depends on the measured name width (172px): measure again for your name and font. Swap neon for a plain white ring in calm films.
- **Recipe, code and clip disagree:** Description says the white O slides left; in the clip the O becomes the brand mark before it moves.

### `neon-triple-marquee`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/neon-triple-marquee.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/neon-triple-marquee.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/neon-triple-marquee/NeonTripleMarquee.tsx) · Loud: only on request

- **What you see:** On a dark brick wall seen at an angle, three rows of neon outline letters flicker on: FRAME in cyan, CRAFT in pink, SHIP in amber. The rows scroll while only one at a time is lit, taking turns. Then they switch off and the wall is dark.
- **How it works:** Three repeated text rows on a wall in perspective 1700, rotateY -17 to -9 over the whole clip. Rows scroll at constant speed (9, 11, 9 px per frame), alternating direction. Each tube has a dim glass state, a coloured stroke with three drop-shadow glows and a near-white core. Light spills on the wall; the wet floor mirrors only the bottom row.
- **Timing (30 fps):** 150f. Power-on f0-18, rows 5f apart with a 6f flicker; from f18 a 42f cycle, one row starts every 14f and stays lit 16f (2f overlap); power-off f124-142, 6f apart; dim glass hold to f150.
- **Use for:** Loud recap of three words for nightlife, music or gaming.
- **Combine with:** `trailer-bumper` (same high-energy trailer tone); `logo-shrink-wordmark-lockup` (neon ring continues into the logo)
- **Choose it instead of:** neon-frame-forerun is about a neon frame, not text; word-relay-geometry shows three words calmly. Choose this only for a real neon look.
- **Needs:** _fixtures Polish, Look; condensed bold font (Avenir Next Condensed, macOS)
- **Watch out:** Word widths are measured on a canvas and cached, so load the font before the first frame or the spacing is wrong. Without a DOM the width is only a guess. Flicker can trouble sensitive viewers.

### `outro-group-photo-launch`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/outro-group-photo-launch.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/outro-group-photo-launch.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/outro-group-photo-launch/OutroGroupPhotoLaunch.tsx) · Adapt: tone it down first

- **What you see:** A pale app page blurs and fades; a nav bar, cards, paper strips, a search bar and stats fly in with streaks from all sides and rest slightly tilted round an empty centre. The wordmark, a line and a tagline then land in the middle with light and gold dust, and it fades out.
- **How it works:** Nine screenshot pieces, each with its own offset (up to 500px), scale .48-.9 and tilt up to 5 degrees, doubled in flight. Page behind blurs to 14px. Crane: perspective 1400, rotateX 4 to 0, scale 1.06 to 1, then a slow push. SpeedBlur. Logo letters drop from scale 1.35 with blur; pieces dim 12%. Light sweep, stage light, 20 dust motes, 6 bokeh dots.
- **Timing (30 fps):** 145f. Pieces start f4-28, 3f apart, 12f each on (.34,1.4,.44,1). Crane f0-40. Logo mark f38, letters from f42, 1.8f apart, 8f each, done f75. Pieces step back f42-50, line f58-70, tagline f68-80, fade-out over the last 12f.
- **Use for:** Final frame that gathers everything the film has shown.
- **Combine with:** `cast-ensemble` (another gathering of product parts); `blur-slide` (soft tagline under the wordmark)
- **Choose it instead of:** ui-strip-away-outro removes the UI to reach the logo; this collects it round the logo.
- **Needs:** _textures screenshots and live-layout.json; _fixtures PageCam2D, Polish, Brand
- **Watch out:** The code overshoots every piece: use a plain ease-out for a premium look. Keep the centre free for the logo. Letter spacing breathes at f62-66, before the last letters land at f75: move it later for a long name.
- **Recipe, code and clip disagree:** Card gives stage light 0.5 then 0.25; code uses 0.55 then 0.32. The code header mentions a landing glow, but the code only tightens the shadow and squashes 1.5%.

### `ui-strip-away-outro`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/ui-strip-away-outro.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/ui-strip-away-outro.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/ui-strip-away-outro/UiStripAwayOutro.tsx) · Calm: use as it is

- **What you see:** The cursor clicks Publish in an editor; panels, cards and toolbar leave in layers and the screen goes near-black. Only the button remains, glides to the centre and grows, then fades as the logo and name take its place.
- **How it works:** Six UI layers each move 40-140px in their own direction, fade and blur to 7px. Background goes to #0b0c10. Button moves from top right to 960,540 and scales to 1.5; press spring 220/12. Logo spring 90/14 from .86, wordmark 3f later.
- **Timing (30 fps):** 144f. Click f34; layers 4f apart, 14f each on ease-in quad; background 20f; button 18f in-out cubic; button fades f86-98; logo from f96; hold at least 1s.
- **Use for:** Closing a demo on its last action: Publish, Ship, Send, Done.
- **Combine with:** `cursor-flyover` (product tour before the final click); `logo-shrink-wordmark-lockup` (fuller logo ending after the clear-out)
- **Choose it instead of:** input-morph-assemble turns the control into the logo; here the button only hands over. outro-group-photo-launch does the opposite.
- **Needs:** _fixtures Fixtures, Polish, Brand; UI built in separate layers
- **Watch out:** Ease-out exits seem to float: use ease-in. A black gap over 20f feels like the end.
- **Recipe, code and clip disagree:** Card says background #111110, code uses #0b0c10. Card asks for outward exits, but the code moves the right properties panel 90px left.

### `icon-flip-bloom`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/ui-to-brand-morph.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/icon-flip-bloom.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/ui-to-brand-morph/IconFlipBloomLogo.tsx) · card `ui-to-brand-morph` · Adapt: tone it down first

- **What you see:** A smiling laptop icon pops in, rocks twice, then turns thin like a coin seen from the side. At its thinnest it becomes the brand mark, which opens out, its amber cut slices in, and the mark moves left as the name appears.
- **How it works:** Icon scaleX 1 to .04, swap, then the mark goes .04 to 1 on spring 130/11, mass .9. Entry spring 140/13, mass .8; rock 0, -12, 14, -18, 0. Ghost copies and up to 5px blur at the flip. Mark 300px, moves x -471; letters lose 14px blur.
- **Timing (30 fps):** 130f. Rock f12-34 on in-out sine (-12, 14, -18); flip f34-46 on ease-in cubic; mark opens f46; amber cut f53 (spring 170/16); mark shifts f64-82 on ease-out cubic; letters from f66, 2.6f apart, 12f each, done about f114.
- **Use for:** App icon or product symbol turning into the company logo.
- **Combine with:** `contact-shadow-lift` (gives the icon weight before the flip); `sheen-sweep` (one light pass on the finished logo)
- **Choose it instead of:** input-morph-assemble starts from a real UI field and builds the mark in parts; this is a simple coin flip.
- **Needs:** _fixtures Fixtures, Polish, Brand (logo as SVG)
- **Watch out:** Swap only at the thinnest frame or both pictures show. Bouncy spring: use damping about 20 and skip the rocking for a calm look.
- **Recipe, code and clip disagree:** The comments say swings of -10 and +14 and letters finished by f100; the code swings -12, 14, -18 and finishes near f114.

### `input-morph-assemble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/ui-to-brand-morph.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/input-morph-assemble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/ui-to-brand-morph/InputMorphsIntoLogo.tsx) · card `ui-to-brand-morph` · Calm: use as it is

- **What you see:** The cursor clicks send in a chat box; the text flies off, near-black ink spreads from the button, and the box shrinks into an upright bar. Dashed outlines appear and the other logo parts drop into them. The finished mark moves left and the name comes in.
- **How it works:** One spring (95/15) drives x, y, width, height and radius from 1040x132 r34 to about 89x330 r0. The fill spreads as a circle from the send button. Three parts drop 760px on spring 120/13, mass .9, into guides drawn 10f earlier. At f108 the bars are swapped for one single logo path, so no seams show. Mark scales to .7 and moves -466px.
- **Timing (30 fps):** 168f. Click f20, text leaves f21-32, fill f28-40, morph f30-60, parts at f58, 72, 86, shift f108-128 on swift, name letters f114-151, tagline words f130-161. Only about 7f are fully still.
- **Use for:** AI, chat or search product whose input box becomes the brand.
- **Combine with:** `glass-pill-dictation-typing` (typed prompt before the send click); `voice-waveform-live` (spoken input before the box closes)
- **Choose it instead of:** icon-flip-bloom flips one picture into another; this keeps the same object on screen. Choose it for a mark made of simple bars.
- **Needs:** _fixtures Polish, Look, Brand (MARK_PATHS: logo split into parts)
- **Watch out:** Works only if one logo part is a simple bar; 3-4 parts at most. Damping about 19 removes the bounce.
- **Recipe, code and clip disagree:** A code comment says blue spreads from the button; the fill is near-black ink. Comments say the text is done by f140; the code runs to about f161.
