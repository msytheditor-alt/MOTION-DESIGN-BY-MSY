# Video ShotCraft styles: Typography

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Typography (25 styles)

### `blur-slide`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/blur-slide.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/blur-slide.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/blur-slide/BlurSlide.tsx) · Calm: use as it is

- **What you see:** Warm paper page with a huge faint 07 behind. A red label appears, then big serif words rise one by one out of soft focus: Make every launch / feel cinematic. The last word is red italic and settles last. A small subtitle follows word by word, starting before the title is done. A thin line draws at the bottom, the text creeps closer and holds. No exit.
- **How it works:** One progress p per word drives opacity, y (1-p)*64px and blur (1-p)*18px on bezier(.22,1,.36,1). Subtitle 26px and 9px. Hero word also tightens tracking .03 to -.025em. Inline-block words in a flex row. Text group scale 1 to 1.03 from the left edge; the 07 drifts 24px the other way. Title 170px serif, subtitle 46px sans.
- **Timing (30 fps):** 120f. Label 4-22. Line 1 at 10/14/18, 22f each; 'feel' at 26, 'cinematic.' 30-60. Subtitle 34 to about 73, 2.4f apart, 20f each (overlaps title). Bottom line 72-98. Text is in by f73; 22f remain after the bottom line, slow push still running.
- **Use for:** The default text reveal: hero line plus subtitle, chapter headings, quiet premium statements.
- **Combine with:** `marker-underline-title` (Underline one word after the words land); `spotlight-hero-card` (Headline first, then the product card)
- **Choose it instead of:** paper-title-card presses words in by scale; split-text-stagger lifts letters from a mask; lead-word-zoom-assemble makes one word huge first. Choose blur-slide when text supports, not stars.
- **Needs:** _fixtures Look, Polish, Brand; a serif and a sans font
- **Watch out:** Separate curves leave a word arrived but still blurred: use one p. Over 8 words cut the gap to 2-2.5f. Split by word, not letter. Blur above 12% of font size smudges.
- **Recipe, code and clip disagree:** Card warns against blur above about 12% of font size, but the subtitle uses 9px on 46px text, about 20%. The title stays inside the rule (18px on 170px).

### `brace-expand`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/brace-expand.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/brace-expand.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/brace-expand/BraceExpand.tsx) · Adapt: tone it down first

- **What you see:** Dark navy stage with blue light from above. A small blue {} pops into the centre, then springs apart and grows; the white title is uncovered between the braces like a curtain. The braces overshoot once and settle. A small teal code comment appears above and a tagline comes in word by word below. Holds with a tiny push. No exit.
- **How it works:** One spring (damping 14, stiffness 130, about 9% overshoot) = ex. Shared scale mix(.4,1,ex). Half gap x = 612*ex*scale; braces at +/-(x+64*scale). Title in an overflow-hidden box of width 2x with 14px feather mask, same scale. Braces 300px mono, glow, horizontal speed blur .22 max 16. Title 164px/800, tracking relaxes -.05 to -.03em.
- **Timing (30 fps):** 120f. Cursor blink 0-6, hard cut to {} at 6, rest 8f, spring from 14, overshoot peak about 24, still by 38. Tracking 40-64. Comment 44-64, tagline words from 54 (16f, 3f apart) to about 82. Push to 1.012 f70-120.
- **Use for:** Title card for developer tools, APIs, code products; a one-symbol chapter opener.
- **Combine with:** `type-and-filter` (Follow the code title with a real command or search); `terminal-3d` (Same developer world: title, then terminal)
- **Choose it instead of:** text-as-mask uses letters as the window; barn-door-split opens the whole frame. Choose this when one symbol does the reveal and the product is about code.
- **Needs:** _fixtures Look (springAt), Polish (SpeedBlur), Brand; a mono font
- **Watch out:** Title must nearly fill the 1224px inside: too long is cut, too short shows early. Braces and text share one scale. No flex, it reflows. Calm brand: damping 18 or more.
- **Recipe, code and clip disagree:** The editor dot grid described in the card is hardly visible in the clip.

### `countdown-arc-scatter`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/countdown-arc-scatter.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/countdown-arc-scatter.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/countdown-arc-scatter/CountdownArcScatter.tsx) · Adapt: tone it down first

- **What you see:** A warm paper dial with big numbers sweeps past and stops with 5 at the top. The other numbers blur away in place while the 5 slides down, grows and becomes the first character of the headline 5 min to install. The other words fade in, the last turns red, a command line rises below. Holds, no exit.
- **How it works:** Numbers on a circle R=700 centred (960,1150), 24deg apart, rotated tangentially. Dial: +3deg wind-up, then spring damping 12 / stiffness 60 from 99 to 0deg (about 2deg over). Opacity (70-|angle|)/22. The 5 lerps to a fixed .6em slot, 112 to 150px, on (.4,0,.2,1). Others blur 6px, no move. Red needle turns at .35 speed. Speed blur .16, max 14.
- **Timing (30 fps):** 100f. Wind-up 0-5, spin 5 to about 34. Others out 28-44. The 5 flies 32-52. Words 42-56, 46-60, 50-66. Last word red 64-76. Command line 62-78. Hold 22f.
- **Use for:** Time or price promises: 5 min setup, 3 clicks. One number that needs proof.
- **Combine with:** `needle-sweep-selftest` (Same instrument language, more gauges); `type-and-filter` (Then show the short setup for real)
- **Choose it instead of:** tape-scroll-fixed-pointer moves a tape under a pointer; hit-counter only counts. Use this when the winning number must join the sentence.
- **Needs:** _fixtures Look, Polish, Brand; Helvetica Neue with tabular numbers
- **Watch out:** The hero number must have dial angle 0 or it misses the top. New headline needs a new width estimate (TITLE_EM). Equal number size and weight. Overshoot above 4deg looks like a toy.
- **Recipe, code and clip disagree:** Card says a 96deg sweep; with the wind-up the code travels 99deg.

### `document-typewriter-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/document-typewriter-reveal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/document-typewriter-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/document-typewriter-reveal/DocumentTypewriterReveal.tsx) · Calm: use as it is

- **What you see:** A real document in a floating window on a dark stage writes itself behind one glowing cursor, seen first from an angle. Names get a violet highlight, two side columns wipe open and history entries drop into the side list. The camera pulls back to the full window, then leaves room for a tagline.
- **How it works:** A finished page is covered by background-coloured patches that shrink on (.4,0,.6,1); one 3px cursor rides the edge. Entries fall 48px on (.2,1.15,.3,1). A 3D window camera runs smoothly through set points: zoom 1.42, 1.24, .86, .74, with rotY -18 and rotX 8 easing out.
- **Timing (30 fps):** 150f. Blocks in pairs every 4.4f from f8, 9f each, done about 57. Columns at 54 and 62, 10f each. Entries from 66, 5f apart, 9f each. Tagline from f100.
- **Use for:** Document, report, notes or AI writing features: the densest shot of the film.
- **Combine with:** `paper-title-card` (Announce it with one sentence first); `scanline-annotate-focus` (Then mark the important lines)
- **Choose it instead of:** error-retype types one line; list-reveal brings rows without writing. Use this for a full page.
- **Needs:** _fixtures; a real page texture with measured text blocks
- **Watch out:** Only one cursor at a time. Patches must reach past bold text and list dots. Copy must be real quality; no private names.
- **Recipe, code and clip disagree:** Demo lives under demos/ui-entrance although listed as typography. The sample page in the clip is partly in Chinese.

### `flying-words`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/flying-words.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/flying-words.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/flying-words/FlyingWords.tsx) · Loud: only on request

- **What you see:** A dark blue tunnel: feature words start tiny far away, grow, fly outward past the camera and vanish, with thin rings and light streaks rushing by. A small label and a big static title stay readable in the middle. It never stops and loops without a seam.
- **How it works:** Projected by hand: s = 4400/(4400-z), z -7000 to 3200, spread .5+1.35u. 22 words at golden-angle positions, radius 330-990. Opacity over life [0,1,.5,.2,0] at [0,.25,.6,.85,1]. Far fog blur, near defocus after 86%, 6 text-shadow trail copies. 10 rings, 56 streaks, roll +/-2.5deg. Words behind the title drop to 20%.
- **Timing (30 fps):** 180f loop, 2 full cycles, each word lives 90f, phases evenly spaced. Linear depth motion. No entrance, exit or hold; the last frame joins the first.
- **Use for:** Busy background behind a title: everything it can do, feature list, integrations.
- **Combine with:** `icon-field-colorize` (Icons instead of words for the same claim); `letterspace-materialize` (From noise to one quiet wordmark)
- **Choose it instead of:** pill-slot-cycle and vertical-word-roll-blur-cycle show features one at a time and stay readable. Use this only when the feeling of many matters more.
- **Needs:** _fixtures Look, Polish, Brand
- **Watch out:** Cycles must be a whole number or the loop jumps. Keep 12-30 words of similar length. Dark ground only. Motion-sick risk on websites: switch off for reduced motion.
- **Recipe, code and clip disagree:** Card quotes values from a 480px layout (perspective 1100); the code is native 1920 with everything x4.

### `glitch-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/glitch-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glitch-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/glitch-cycle/GlitchCycle.tsx) · Loud: only on request

- **What you see:** A dark purple screen with one line of big monospace capitals in corner brackets. Four status phrases take turns: random characters with pink and blue split, shake and torn strips become clean, then break up into the next. A progress bar fills below. READY TO SHIP stays clean, glows once and a signature rises.
- **How it works:** One noise value g from keyframes [1,0,0,.1,0,0,1] per phrase drives all: letter swap per slot, row shake up to 18px x and 5px y, RGB shadow split g*10px, torn band when g>.25, pixel blocks when g>.45. Re-rolled every 2f. 17 fixed slots of .64em at 104px. The last phrase ends at 0. Progress bar 1100px, linear.
- **Timing (30 fps):** 168f. 38f per phrase: 0, 38, 76, 114. Peaks at each change. Last clean from about 139. Progress 0-140. RENDERED at 140, signature 142-158, hold to 168.
- **Use for:** Build, deploy or render status in a hacker, security or developer film.
- **Combine with:** `type-and-filter` (Command first, status run next); `glitch-displace` (Same glitch family as the cut out)
- **Choose it instead of:** error-retype is the calm typed version; pill-slot-cycle and vertical-word-roll-blur-cycle change words cleanly.
- **Needs:** _fixtures Look, Polish, Brand; a mono font
- **Watch out:** The last phrase must use the keyframes ending in 0. Phrases of similar length (12-17 characters). Re-roll every 2f: 1f is mush, 4f reads as another word. Dark ground only.
- **Recipe, code and clip disagree:** Card table calls 42f per phrase the reading minimum; the demo uses 38f.

### `gradient-word-sweep`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/gradient-word-sweep.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/gradient-word-sweep.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/gradient-word-sweep/GradientWordSweep.tsx) · Loud: only on request

- **What you see:** On near black, two white italic lines rise in. A blue, violet, pink and amber gradient runs quickly through the word Supercharged, brightest at its front edge. When full, thin magenta lightning flickers between the letters a few times, then the word keeps a soft glow. No exit.
- **How it works:** Stacked copies of the word: white base, gradient copy cut by clip-path, blurred copies (46, 18, 6px) at .55/.62/.72 with soft masks. A bright trail 34% wide follows the front. Blurred layers sit in a box padded by 90px so the glow is not cut square. Lightning: seeded SVG zigzags, 3 strokes (6, 2.4, 1.4px). Lines enter y 36px, blur 10px.
- **Timing (30 fps):** 105f. Lines at 0 and 4, 14f each. Fill 12-30 (18f, ease-out quad). Trail fades 30-40. 7 flashes from 35 to about 92, 3-4f each. Push 1 to 1.025.
- **Use for:** One power word in a slogan (faster, AI, supercharged) at the energy peak of a dark film.
- **Combine with:** `sheen-sweep` (A calmer light pass for the same emphasis); `letterform-zoom` (Dive through the charged word to the next shot)
- **Choose it instead of:** karaoke-fill-sync fills at reading speed without glow; marker-underline-title marks quietly; outline-word-fill switches in one frame.
- **Needs:** _fixtures Polish, Brand; Avenir Next bold italic; lightning is fitted to the word Supercharged
- **Watch out:** Fill slower than 28f looks like a progress bar. Pad the glow box or it is cut square. Glow under .75. A new word needs new lightning positions. Calm version: drop the lightning.
- **Recipe, code and clip disagree:** Code comment promises at least 9f between flashes; the last two start 4f apart.

### `lead-word-zoom-assemble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/lead-word-zoom-assemble.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/lead-word-zoom-assemble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/lead-word-zoom-assemble/LeadWordZoomAssemble.tsx) · Calm: use as it is

- **What you see:** One word, Introducing, stands very large on a pale frame and creeps closer. It shrinks into its place at the left of the line while the product name is pushed in beside it in indigo. The line moves up as a grey subline fades in below. It rests, then everything zooms in, blurs and half fades into the next shot.
- **How it works:** Line scale 2.3 creeping to 2.44, then 1 on (.5,0,.05,1); translateX from lineWidth*(.5-leadRatio) to 0 on the same curve, twice as long. transform-origin = measured first-word centre and real baseline (zero-size inline-block ruler, delayRender). Later words x .5em to 0 on (.22,.8,.36,1), opacity in 2f. Blur 8 to 0 at start, max 3.5px while shrinking. 96px/600.
- **Timing (30 fps):** 84f. Fade 0-6, creep 0-12, shrink 12-24, slide 12-36, next word from 18 (12f, 4f apart). Up 56px plus subline 32-46. Still 26f. Exit 72-83: scale 1.2, blur 9px, opacity .45, ease-in.
- **Use for:** Introducing <product> card, second shot of a launch film, one sentence with one key word.
- **Combine with:** `text-as-mask` (Next: the product seen through the name); `spotlight-hero-card` (The exit push hands over to one lit card)
- **Choose it instead of:** blur-slide treats all words equally; title-demote-to-label ends as a small label; text-column-converge joins two halves. Use this when one word must be read first.
- **Needs:** _fixtures Polish; measures text at mount, so the final font must be loaded
- **Watch out:** Wrong origin makes the baseline jump. First word max 14 letters. Keep spaces outside the inline-block words. As a last shot replace the exit push with a hold.
- **Recipe, code and clip disagree:** Card gives the second beat as f32-46 with 26f still and also f34-50 with 22f still. The code uses f32-46 and 26f. Card says the first word nearly overflows the frame; in the clip it is about 57% of the width.

### `marker-underline-title`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/marker-underline-title.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/marker-underline-title.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/marker-underline-title/MarkerUnderlineTitle.tsx) · Calm: use as it is

- **What you see:** A bold two-line title, Meet the new / video-shotcraft, rises softly into focus on a pale grey-white page. After a short pause a rough black marker stroke is drawn left to right under the italic word new, thicker in the middle and climbing slightly. Then it rests. No exit.
- **How it works:** Lines: y 36px, blur 8px, opacity on one (.16,1,.3,1) progress. Stroke: generated polygon 252px wide, seeded wobble, thin ends, revealed by a growing clip rect with 1-(1-t)^2.2. SVG filter adds rough edge (displacement 1.8) and dry-brush gaps; multiply blend; bottom -20px. Title 118px/700.
- **Timing (30 fps):** 75f. Line 1 0-22, line 2 4-26. Stroke 32-42 (10f). Still 42-75 (33f) with a push to 1.015.
- **Use for:** Stress one word (new, free, AI) for a warm, human or editorial brand.
- **Combine with:** `blur-slide` (Reveal the line first, then underline); `scanline-annotate-focus` (More annotation marks on a real page)
- **Choose it instead of:** draw-svg-trace draws any outline; karaoke-fill-sync underlines while reading; paper-title-card uses a clean straight rule.
- **Needs:** _fixtures Polish, Brand; the stroke is generated in code
- **Watch out:** Left end low, right end high; the reverse looks fake. Slower than 14f looks like a loading bar. Too low reads as a divider. Refit the stroke length per word.

### `outline-word-fill`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/outline-word-fill.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/outline-word-fill.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/outline-word-fill/OutlineWordFill.tsx) · Adapt: tone it down first

- **What you see:** A huge outlined word, Faster, snaps down to normal size on warm black. A dashed circle slowly closes around it and dashed lines reach in from both sides with before and after figures. The outline warms, then in one frame the word turns solid white, lines turn orange, a glow and one ring flash and die. Small lines rise.
- **How it works:** Two stacked words, 2px text-stroke and solid white, swapped hard at frame 54. Word scale 3.2 to 1 on (.16,1,.3,1) with speed blur. SVG circle r=410, dash 22 18, scale 2.8 to 1, rotates .22deg/f, then glides 6deg more and stops by 68; inner 72-tick ring keeps turning back. Flash: white 14px and orange 60px shadows; ring grows 160px. 220px/500.
- **Timing (30 fps):** 90f. Word 2-13 (11f). Circle 8-52 (44f). Side lines 28-46. Outline warms 44-53. Switch at 54 in 1f. Glow gone by 62, ring by 68. Small lines 56-73. Hold about 17f.
- **Use for:** One short benefit word on a strong beat: Faster, Safer, Done.
- **Combine with:** `before-after-slider-scrub` (Prove the before and after figures); `blur-slide` (Calm sentence after the hit)
- **Choose it instead of:** word-relay-geometry hands over three words; gradient-word-sweep fills gradually; stroke-segment-build is slower suspense.
- **Needs:** _fixtures Look, Polish, Brand; static Helvetica Neue (variable fonts show inner outlines)
- **Watch out:** Fill must be one frame; over 3f becomes a soft wipe. One short word only, about 6 letters. Weight 500, not 800. Dark ground only.

### `paper-title-card`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/paper-title-card.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/paper-title-card.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/paper-title-card/PaperTitleCard.tsx) · Calm: use as it is

- **What you see:** Cream paper with a soft warm centre. A serif sentence is pressed in word by word, each word starting slightly larger and blurred: Direct the film. / Let the agent shoot it. The word shoot is amber italic. While words still arrive, a short amber line grows below, a small line with a rolling number appears, then all fades to black.
- **How it works:** Per word one value: opacity, scale 1.28 to 1, blur 7 to 0 on (.2,.75,.3,1). Rule 220x6px scaleX 0 to 1 on (.3,0,.2,1). Digit roll: column of digits, translateY on (.25,.8,.25,1). 116px serif 600, flex wrap with a forced break.
- **Timing (30 fps):** 55f. Word i at 4+4i, 9f each, last lands at 41. Subline 10-22, digits 12-34 and 16-38. Rule 16-34. Fade out 47-55. Only about 6f fully still.
- **Use for:** Breathing card between two busy product shots: what comes next and what it is worth.
- **Combine with:** `brand-ink-open` (Same paper world, right after the logo); `document-typewriter-reveal` (Announce the document, then show it)
- **Choose it instead of:** blur-slide lifts words and holds longer; brand-ink-open is per letter for a name. Use this as a short pause with its own fade out.
- **Needs:** none; a serif and a mono font
- **Watch out:** One accent word only. The number must finish rolling before the fade. Concrete copy, no metaphors. 8 words need more than 55f to be read calmly.
- **Recipe, code and clip disagree:** The fade out lowers the opacity of the whole card, background included, so in the clip it goes to black, not to paper.

### `pill-chip-slot-cycle-handled`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/pill-chip-slot-cycle-handled.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/pill-chip-slot-cycle-handled.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/pill-chip-slot-cycle-handled/PillChipSlotCycleHandled.tsx) · Calm: use as it is

- **What you see:** On white, the bold line Your [chip] Handled. The dark chip holds an emoji and a word that rolls up to the next: Shots, Camera, Sound, Renders. The chip grows or shrinks for each word and pushes the side words apart or lets them close in. Faint grey words show above and below. Starts and ends still.
- **How it works:** Column in an overflow-hidden chip moves -pos*48px; pos adds three in-out cubic windows. Chip width lerps between measured word widths +74px; flex centring moves the side words. Ghost words at -38/+58px, opacity up to .13, half speed. Drawn at 480x270, scaled x4: at 1920 the chip is 192px high, side text 120px.
- **Timing (30 fps):** 150f. Changes start at 25%, 47%, 69% (about f37, 70, 103), 18f each, about 15f rest between, about 29f rest at the end.
- **Use for:** We handle ___ for you: services, agents, SaaS feature lists on a light page.
- **Combine with:** `chip-grid-single-select-blackout` (Then pick one of the features); `product-card-progressive-assemble` (Show the handled thing being built)
- **Choose it instead of:** vertical-word-roll-blur-cycle: bare word, fixed width. pill-slot-cycle: pill at the end, sentence gets finished. Choose this when the changing word sits in the middle.
- **Needs:** _fixtures/Motion (DesignStage); system emoji; measured word widths
- **Watch out:** Measure after the font loads or the chip width is wrong. Side words need flex:none. Word lengths within 2x. Replace emoji with own icons.

### `pill-slot-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/pill-slot-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/pill-slot-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/pill-slot-cycle/PillSlotCycle.tsx) · Calm: use as it is

- **What you see:** The bold words One skill to stay fixed on the left while a white pill beside them flips upward through six actions, each with a small icon. After the last one flies off, do it all. lands with a small bounce, the finished sentence slides to the centre and rests.
- **How it works:** New pill: y 120 to 0, rotateX -38 to 0, scale .94 to 1 on (.16,1,.3,1); old pill: y to -130, rotateX 34, scale .94, fade on (.7,0,.84,0). Perspective 1400, vertical blur by speed (max 14 in, 12 out). A hidden pill reserves the width. Final words y 90 to 0 with back(1.4), the only overshoot. Text 96px/800, pill 64px.
- **Timing (30 fps):** 200f. Stem 0-12. Six pills of 21f: 8f in (old one out in 7f), 13f still. Final words 138-152, then the whole line centres 150-176. Hold to 200.
- **Use for:** Feature list in one sentence: One tool to ___, then the conclusion.
- **Combine with:** `product-card-progressive-assemble` (Then show one of the actions for real); `blur-slide` (A calm statement after the list)
- **Choose it instead of:** pill-chip-slot-cycle-handled: word in the middle, width changes. vertical-word-roll-blur-cycle: bare word. Choose this when the list ends in a finished sentence.
- **Needs:** _fixtures Fixtures, Polish; six inline SVG icons
- **Watch out:** Anchor the stem left, never centre with flex, or it jitters. 5-7 phrases of similar length. Under 16f per word is unreadable.
- **Recipe, code and clip disagree:** Card says pills enter on ease-out cubic; the code uses the sharper (.16,1,.3,1).

### `text-column-converge`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/text-column-converge.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/text-column-converge.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/text-column-converge/TextColumnConverge.tsx) · Calm: use as it is

- **What you see:** On near black, small monospace text: NEW is fixed on the left, feature names swap by hard cut on the right. After the product name appears, both sides slide together once and lock into one phrase in the centre. A soft glow and a small italic line appear below. Ends still.
- **How it works:** NEW pinned by its left edge at x 618, the other word by its right edge at 1302. One in-out cubic slide to positions computed from the mono advance (.6em + 3px). NEW brightens from grey. Horizontal speed blur max 4px. One bright frame per swap. 42px mono.
- **Timing (30 fps):** 180f. Black 0-8. Words hold 16/12/9/8/7/8/10/12f. Last word at 90, waits 10f, slides 100-136. Small line at 154 in 4f. Still about 22f.
- **Use for:** Recap or version reveal: NEW x many features, then the product name.
- **Combine with:** `logo-shrink-wordmark-lockup` (Phrase first, then the final logo); `ui-strip-away-outro` (Clear the interface, then this reveal)
- **Choose it instead of:** word-relay-filmstrip pairs words with pictures; pill-slot-cycle is friendlier. Use this when two halves becoming one phrase is the point.
- **Needs:** _fixtures Polish; a monospace font
- **Watch out:** No gradual closing before the end. Margins equal within 2px. Proportional fonts break the join. Slide under 24f snaps, over 50f drags.

### `title-demote-to-label`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/title-demote-to-label.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/title-demote-to-label.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/title-demote-to-label/TitleDemoteToLabel.tsx) · Calm: use as it is

- **What you see:** On warm paper a giant word, Frame., rises letter by letter and stands. It shrinks and flies to the top left, becoming a small numbered label while text and three cards grow below. The content leaves, the label goes grey, and Craft. does the same with a red text selection first.
- **How it works:** One tween drives all: scale 1 to .22 (220 to 48px), position (960,540) to (216,196), centring -50% to 0, origin left centre, on (.6,0,.18,1). Speed blur .2, max 12. Blocks: clip from 30% to 100% width, y 30px, ease-out. Letters rise 16f each, 1.6f apart. Old label: up 68px, scale .7, grey.
- **Timing (30 fps):** 246f, two rounds. Letters from 0; stand 16-36; flight 36-62; content 54-94; hold to 112; exit 12f. Second: letters 118, selection 136-164, flight 166-192 while the old label moves up (166-182), content 184-238, then only 8f still.
- **Use for:** Chapter openings, feature sections, scroll sections on a website.
- **Combine with:** `blur-slide` (For supporting copy in the section); `product-card-progressive-assemble` (Content that grows under the new label)
- **Choose it instead of:** lead-word-zoom-assemble shrinks a word into a sentence; this one shrinks it into a page label that stays.
- **Needs:** _fixtures Look, Polish, Brand
- **Watch out:** Never shrink and then fly in two steps. Title stands at least 18f. Nothing else on the flight path. Title 3 words at most.
- **Recipe, code and clip disagree:** Card headline says .3x; its table and the code use .22. Code comment says the old label moves at 124-140 and the hold starts at 226; the code does 166-182 and 238.

### `split-text-stagger`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-assembly-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/split-text-stagger.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-assembly-moves/SplitTextStagger.tsx) · card `type-assembly-moves` · Calm: use as it is

- **What you see:** On a light page the letters of FRAME MOTION. rise one after another out of an invisible line, go slightly too high and drop back into place. An indigo line grows below from left to right. Then everything stays still.
- **How it works:** Each letter in an overflow-hidden box. Inner span translateY 115% to -10% (ease-out cubic), then to 0 (ease-out quad). Vertical blur by speed, max 10. Line width 0 to 100% on (.16,1,.3,1), 3px. 136px/700.
- **Timing (30 fps):** 130f. Empty 0-12. Letter i at 12+2i, 14f up plus 6f back; last settles at 56. Line 12-42. Still 74f.
- **Use for:** General title entrance: short headlines, section names, app launch text.
- **Combine with:** `blur-slide` (Subtitle in blur after the letters land); `marker-underline-title` (Another way to accent the next title)
- **Choose it instead of:** blur-slide is softer and per word; letter-drop-physics is playful; drift-assembly is more dramatic. This is the neutral letter version.
- **Needs:** _fixtures Fixtures, Polish
- **Watch out:** For a premium look drop the 10% overshoot. Leave head room in the box or the overshoot is cut; letters with tails need room below.

### `drift-assembly`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-assembly-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/drift-assembly.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-assembly-moves/LetterformDriftAssembly.tsx) · card `type-assembly-moves` · Adapt: tone it down first

- **What you see:** On a light page the letters of Shotcraft float in from different directions, blurred, turned and a little too large, and settle one by one. Each darkens and thickens for a moment when it locks. The word swells slightly, relaxes and stays still above a faint shadow.
- **How it works:** One value p per letter (ease-out cubic) drives offset 260-360px in a seeded direction, rotation up to 24deg, scale 1.22 to 1, blur 8 to 0, opacity .35 to 1. All letters are visible, faint and scattered, from f0. Lock pulse: colour to black, stroke 0-3-0px. Word scale 1 to 1.04 to 1. Soft ground shadow fades in. 148px/700.
- **Timing (30 fps):** 150f. Letters 3f apart, 45f each; last of nine locks at 69. Pulse 8f. Ground shadow 63-93. Word swell 80-104. Still 46f.
- **Use for:** Brand name appearance at the start of a film; title sequence mood.
- **Combine with:** `paper-title-card` (Then say what the brand does); `letterspace-materialize` (Quieter alternative for the same moment)
- **Choose it instead of:** split-text-stagger is cleaner and faster; fracture does it with picture tiles; letterspace-materialize draws letters in place.
- **Needs:** _fixtures Fixtures, Polish, Brand
- **Watch out:** All properties share one p or letters arrive still blurred. No camera move at the same time. Calmer: shorter distance, no rotation.

### `text-on-path`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-assembly-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/text-on-path.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-assembly-moves/TextOnPath.tsx) · card `type-assembly-moves` · Adapt: tone it down first

- **What you see:** On a dark blue chart, the sentence UP AND TO THE RIGHT rides up a growing blue curve like a train, letters tilting with the line. At the top it pauses, then the letters lift off from left to right and straighten into a headline at the top left. A value badge appears by the curve. Holds.
- **How it works:** A cubic bezier sampled by arc length. Text moves as one rigid string at real letter spacing, each letter turned to the tangent; the line is drawn up to the leading letter. Lift: y on (.3,1.22,.6,1), x on (.4,0,.2,1), rotation 2f later. 92px. Badge spring 190/15.
- **Timing (30 fps):** 160f. Ride f4-64 on (.42,0,.12,1), pause 8f, letters straighten 18f each, 1.1f apart, f72 to about f112. The rest of the line draws f60-90. Badge from f98. 1.5% push f100-160.
- **Use for:** Growth or revenue message, a process line: when the curve itself means something.
- **Combine with:** `axis-rescale-shock` (Continue with a chart that breaks its scale); `timeline-travel` (Same idea of following a line)
- **Choose it instead of:** split-text-stagger and drift-assembly have no path; draw-svg-trace draws a line without text.
- **Needs:** _fixtures Look, Polish; curve defined in code
- **Watch out:** Move the string as one piece; separate letter timing bunches up. Large letters collide in tight bends. Always straighten at the end.
- **Recipe, code and clip disagree:** The official text says letters straighten over 12 frames; the code uses 18 per letter.

### `letter-drop-physics`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-entrance-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/letter-drop-physics.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-entrance-moves/LetterDropPhysics.tsx) · card `type-entrance-moves` · Loud: only on request

- **What you see:** Letters of Shotcraft fall from above one after another, faster and faster, onto a thin floor line. Each squashes, bounces twice and stays a little crooked with a small shadow. Then on one beat all letters swell slightly and snap straight together, and a subtitle appears below. Ends still.
- **How it works:** Fall y = -720 + 720*(t/24)^2; bounces are parabolas of 30% (16f) and 9% (8f). Stretch by speed, squash on 3 impacts. Seeded tilt +/-6deg. Vertical speed blur .26, max 16. Shadow widens and fades with height. Snap: scale 1.06 to 1, rotation to 0 with slight overshoot. 176px/800.
- **Timing (30 fps):** 150f. Letter i starts at 4+36*(1-(1-i/8)^1.5): gaps shrink 6.5f to 1.6f. Each lands 24f later. Swell 108-110, snap 110-118. Subtitle 114-132. Still 18f.
- **Use for:** Playful ice-breaker title for casual consumer, kids or game brands.
- **Combine with:** `attention-bounce` (Same playful physics for an icon); `blur-slide` (Calm down after the joke)
- **Choose it instead of:** split-text-stagger is the clean letter entrance; drift-assembly gathers letters from around. Use the drop only for humour.
- **Needs:** _fixtures Fixtures, Polish, Brand
- **Watch out:** Avoid letters with tails (g, j, p, q, y): they sink into the floor. Max 2 bounces. Snap all letters together, not staggered.
- **Recipe, code and clip disagree:** Code comment claims 34f of stillness; the subtitle moves until 132, so it is 18f.

### `font-weight-pump`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-rhythm-sync.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/font-weight-pump.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-rhythm-sync/FontWeightPump.tsx) · card `type-rhythm-sync` · Loud: only on request

- **What you see:** On a dark purple stage the thin word LOUDER jumps to heavy weight on each beat (glowing pink on accents) and springs back thin. Later outlined copies above and below join in. A row of beat boxes lights up underneath. On the final drop the word stays bold in a violet to pink gradient with one light streak.
- **How it works:** font-weight = 250 + 650*env, env = (1-t/D)^.8, D 9f in the middle letters up to about 12f at the edges. Letters sit in slots measured at weight 900 so the line never reflows. First beat of a bar stretches scaleX 6%, the drop 8%. Echo rows: outline copies, 2f late, pushed 26px per beat, 60px on the drop. 240px.
- **Timing (30 fps):** 165f. 128 BPM: beats at 16, then every 14f to 114, drop at 128, settles at weight 780. Echo rows from 64. Streak 128-144.
- **Use for:** Music driven event, sport or audio brands with a clear drum track.
- **Combine with:** `jump-cut-punch-in` (Cut on the same beat grid); `beat-step-list-theme-cycle` (Continue the beat with real UI)
- **Choose it instead of:** karaoke-fill-sync follows a voice and is calmer; gradient-word-sweep has no beat.
- **Needs:** _fixtures Look, Polish; a variable font (SF Pro)
- **Watch out:** Without a variable font it jumps in steps. Hit frames must match the drum. Beat gap must exceed the decay. Once per film.
- **Recipe, code and clip disagree:** Official text says 8% widening on accents. The code uses 6% on accents and 8% only on the final drop. Card says edge letters decay in 13f; the code gives about 12f.

### `karaoke-fill-sync`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-rhythm-sync.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/karaoke-fill-sync.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-rhythm-sync/KaraokeFillSync.tsx) · card `type-rhythm-sync` · Calm: use as it is

- **What you see:** On a light page two lines, FRAME MOTION / CRAFT SHOTS, stand in pale grey. Word by word they fill from left to right in indigo as if being read, with a short line growing under the active word. Read words turn dark. A small voice waveform moves below. Ends still.
- **How it works:** Two copies per word: pale base and a top copy revealed with a linear-gradient mask, 4% soft edges, linear progress. Active word in accent, back to ink after. 8px underline width = progress, then retracts from the left. 48-bar waveform is made from the word times and a fixed hash, not real audio. 150px type.
- **Timing (30 fps):** 150f. Words at 20-38, 42-75, 85-103, 107-130, pauses 4-10f. Colour settles in 10f, underline leaves in 6f. Still from 140.
- **Use for:** Voice-over lines, manifesto text, scroll-linked statements on a website.
- **Combine with:** `voice-waveform-live` (Real voice interface before or after); `blur-slide` (Bring the pale line in first)
- **Choose it instead of:** font-weight-pump follows drums; gradient-word-sweep is one glowing word; marker-underline-title marks after reading.
- **Needs:** _fixtures Fixtures (G colours), Polish
- **Watch out:** Fill times must match the voice; equal lengths sound robotic. At most 6 words per screen.
- **Recipe, code and clip disagree:** Code comment claims stillness from 130; the colour finishes at 140.

### `error-retype`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/typewriter-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/error-retype.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/typewriter-moves/TypewriterErrorRetype.tsx) · card `typewriter-moves` · Calm: use as it is

- **What you see:** Under a small line Introducing video-shotcraft, a cursor types just a slideshow, stops and blinks twice, deletes a slideshow, keeps just and types your cinematic crew faster. A soft marker colour runs behind the last words. The cursor blinks and disappears. Then stillness.
- **How it works:** Text is cut by frame, no easing. Fixed 60px slot per character at 100px monospace, left edge fixed. Cursor solid while typing or deleting, 4f on/off while hesitating. Highlight grows from the left on (.16,1,.3,1).
- **Timing (30 fps):** 160f. Type 2f per letter (f2-32), pause 16f, delete 1.5f per letter f48-63, short gap, retype 1.5f per letter f68-95. Highlight f96-110. Cursor blinks once more and is gone from f110. Still 50f.
- **Use for:** Not this, but that messages: the old way against your product.
- **Combine with:** `type-and-filter` (Typing continues in the real product); `blur-slide` (Follow with a calm statement)
- **Choose it instead of:** document-typewriter-reveal writes a full page; glass-pill-dictation-typing shows voice input. Choose this for one slogan that changes its mind.
- **Needs:** _fixtures (Polish, Brand, Fixtures); a monospace font
- **Watch out:** The three speeds must differ clearly or it looks like a bug. Fixed letter slots or the line jitters. Once per film.

### `vertical-word-roll-blur-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/vertical-word-roll-blur-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/vertical-word-roll-blur-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/vertical-word-roll-blur-cycle/VerticalWordRollBlurCycle.tsx) · Calm: use as it is

- **What you see:** The bold words Crafted for stay still on pale grey while the last word rolls upward like a drum: Launches, Demos, Promos, Every Shot. Rows above and below are grey and blurred. A word turns indigo as it reaches the centre. At the end the whole line fades out.
- **How it works:** Reel translateY by p rows (44px) in a 3-row mask with soft edges. Curve = .7 outQuint + .3 outBack. By distance d: vertical-only SVG blur 3d, max 5, plus up to 4 from roll speed; opacity 1-.65d; scaleY down to .86; accent colour only when d<.42. Drawn at 480x270, multiply px by 4 for 1920. 30px/800.
- **Timing (30 fps):** 150f. Changes start at 16%, 36%, 56% (about f24, 54, 83), about 16f each, 13f rest. Last word holds from about f100. Fade out 90-98.5% (about f134-147).
- **Use for:** Built for ___ lines: audiences, use cases, on a clean light page.
- **Combine with:** `picker-carousel-feature-cycle` (Same wheel, with product pictures); `blur-slide` (Short proof line after the last word)
- **Choose it instead of:** pill-chip-slot-cycle-handled changes width in a dark chip; pill-slot-cycle ends the sentence. Choose this for a bare word on a soft wheel.
- **Needs:** _fixtures/Motion (DesignStage, E, seg), Polish (Backdrop, FONT, Grain)
- **Watch out:** Mask width is fixed: refit it for the longest word. The time windows must not overlap or the wheel skips.

### `word-relay-filmstrip`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/word-relay-filmstrip.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/word-relay-filmstrip.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/word-relay-filmstrip/WordRelayFilmstrip.tsx) · Calm: use as it is

- **What you see:** Dark editorial layout. Left: a column of page cards. Right: a big serif Shotcraft alone at first, then with an italic verb. When the verb changes, the strip steps up exactly one card, the next page comes into focus and a thin gold line reconnects picture and word. Between changes all is still.
- **How it works:** Cards 940x530, gap 105; strip moves one card on (.4,0,.2,1) with vertical speed blur (.22, max 10). Neighbours dim .68 x distance, scale .94, blur 3px. Fixed noun above; old verb leaves up through a mask, new verb rises letter by letter, gold full stop last. Gold line links card to word. Both centre on y 540. Whole frame pushes 1 to 1.02.
- **Timing (30 fps):** 180f. Steps start f16, 66, 114, 18f each. Old word greys 10f before the step, leaves in 8f; new word starts 7f after it, letters 16f, 1.2f apart. Link line retracts 6f, redraws from step+10 over 16f. Hold from about f141.
- **Use for:** One product, several abilities, each with a real screenshot; portfolio overview.
- **Combine with:** `title-demote-to-label` (Open the section, then relay its points); `list-reveal` (Go deeper into one of the pages)
- **Choose it instead of:** text-column-converge has no pictures and ends in a reveal; pill-slot-cycle is a single line.
- **Needs:** _fixtures Polish, Look, Brand; a Didone serif (Didot). Demo cards are hand-built pages; use real screenshots.
- **Watch out:** Step only on the word change; constant scrolling kills it. Old and new verb must never overlap. 8px misalignment is visible. Alternate dark and light cards or the step is hard to see.
- **Recipe, code and clip disagree:** Card says the scroll starts as the old word greys and ends as the new one settles. In code greying starts 10f earlier and the last letters land about 12f after the scroll ends.

### `word-relay-geometry`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/word-relay-geometry.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/word-relay-geometry.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/word-relay-geometry/WordRelayGeometry.tsx) · Adapt: tone it down first

- **What you see:** On a graphite stage three big words take turns. Faster has a spinning dashed circle with a comet arc. Tighter has three circles that draw themselves, then move closer and lock. Stronger has only a metal shine before it turns pure white with a light under it.
- **How it works:** Outline first, then a white fill wipes in with a soft mask. Enter scale 1.06, blur 10px; leave to .86, blur 12px. Dashed circle r=400 grows from .4 and brakes; comet 7.5deg/f. Three circles r=218, spacing 340 to 300, with small lights where they cross. Sheen is a moving gradient. Camera 1 to 1.025.
- **Timing (30 fps):** 180f. Words 2-62, 56-122, 116-180. In 14f, out 10f. Fill 18f from 10f after the word enters. Circles at 58, 64, 70, 22f each; close 92-106; crossing lights about f100. Sheen 124-148, white 146-158, hold 22f.
- **Use for:** Three-benefit statements: faster, better, stronger, in a dark brand film.
- **Combine with:** `blur-slide` (Calm sentence explaining the three words); `sheen-sweep` (Repeat the final shine on the product)
- **Choose it instead of:** outline-word-fill is one word with a hard switch; do not use both. pill-slot-cycle lists more items with less drama.
- **Needs:** _fixtures; static Helvetica Neue
- **Watch out:** Special light only on the last word. Under 3f overlap reads as a cut, over 12f words fight. Geometry must be dimmer than the type.
