# Video ShotCraft styles: Transitions

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Transitions (19 styles)

### `bottom-push-stack-wipe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/bottom-push-stack-wipe.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bottom-push-stack-wipe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/bottom-push-stack-wipe/BottomPushStackWipe.tsx) · Adapt: tone it down first

- **What you see:** A near-black title page is shoved up and out by a full-screen cobalt page rising from the bottom edge. Its headline rises line by line and a chat card plays. An orange page, then a lime page, push up the same way, each with its own headline and UI card. It ends holding on the lime page with three steps ticked.
- **How it works:** Four full-frame layers share one value: y=(1-own push)*1080 - next push*1080, so old and new move at the same speed. Ease bezier(0.12,0.9,0.2,1). The stack gets vertical blur from speed (0.1, max 22). The new top edge has a 56px contact shadow and a 2px light edge. Message pops with a spring (damping 18, stiffness 200), ticks with 14/240.
- **Timing (30 fps):** 170f. Pushes start at 22, 66, 110, each 26f but about 95% done after 12f. Headline starts 12f after the push begins; UI moments 14 to 32f after it. About 18f of rest per chapter. Last 28f hold with a 1.5% push-in.
- **Use for:** Backbone of a multi-chapter product film: one selling point and one brand colour per page.
- **Combine with:** `beat-step-list-theme-cycle` (Same colour-per-beat idea with words); `split-text-stagger` (Headline reveal inside each chapter); `logo-shrink-wordmark-lockup` (Calm brand end after the last chapter)
- **Choose it instead of:** blinds-slice and mask-wipe replace a page that stands still; here both pages physically move. barn-door-split suits one old-to-new swap. Use this for 2 to 4 repeated chapters.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Any speed difference makes the pages slide through each other: drive both from one value. Keep content animation out of the fast part of the push. Same direction all film; more than 4 pushes tires.

### `card-flip-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/card-flip-reveal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/card-flip-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/card-flip-reveal/CardFlipReveal.tsx) · Calm: use as it is

- **What you see:** Three dark feature cards stand on a reflective black floor under a title. One after another they lean back slightly, spin around their vertical axis, go thin as a line, and land as bright white cards with a huge number (3.2x, -41%, 0.2s). Before/after bars then shorten. The white row holds.
- **How it works:** Perspective 1600, preserve-3d, two faces with hidden backs. rotateY 0 to -10, to 194 (bezier 0.55,0,0.3,1), then spring damping 15 stiffness 190 back to 180. translateZ lifts 60px on a sine. Faces darken by 1-|cos|; a light band peaks at 90deg. Number scales 1.08 to 1 (spring 18/160). A mirrored copy at opacity 0.22 is the reflection.
- **Timing (30 fps):** 150f. Flips start at 22, 34, 46 (12f stagger): 4f anticipation, 16f turn, about 10f settle. Number spring starts 2f before landing, label 2f and bar 4f after. Last bar ends f88, then about 62f hold. Camera 1 to 1.03 throughout.
- **Use for:** Feature to result: each feature card turns over to show the number it delivers.
- **Combine with:** `list-reveal` (Introduce the features before they flip); `value-stagger-gradient` (Follow with one hero metric); `sheen-sweep` (One light pass on the finished row)
- **Choose it instead of:** icon-flip-bloom swaps one logo at the thin moment; this turns a row of cards into results. blinds-slice flips strips of a whole page. bento-light-up reveals cards without turning them.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Numbers over about 160px spill off the card (-41% already nearly touches the edge). Front and back must be a real pair: feature, then its result. Under 14f the thin edge is never seen.
- **Recipe, code and clip disagree:** Code comments say the card lifts by scale +6% and the label comes 4f late; the code uses translateZ 60px (about 4% at this perspective) and 2f.

### `card-flock-tumble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/card-flock-tumble.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/card-flock-tumble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/card-flock-tumble/CardFlockTumble.tsx) · Loud: only on request

- **What you see:** A thin white sliver stands in a dark violet scene. It swings open into three overlapping app windows that tumble into a stepped stack and keep turning slowly. They are sucked into the centre with a glow; one smoky pink and violet ring grows out and the giant italic word CINEMATIC lands across it, with logo above and tagline below.
- **How it works:** Perspective 1400. Each card follows a 3-pose Catmull-Rom spline under Easing.out(cubic), then drifts ry 0.34deg/f until collapse by Easing.in(quad). No blur on cards. Flash: radial core plus 12% white, exp(-t/3.2). Ring: SVG circles with feTurbulence and feDisplacementMap (60 to 150), radius 46 to 376. Word scales 1.22 to 1, tracking 0.06 to -0.025em.
- **Timing (30 fps):** 135f. Tumble 10-54, slow turn until 62, collapse 62-72, flash at 70 (about 6f), ring from 70 to the end, word lands 74-88, logo from 82, tagline from about 92. Ring and word keep growing slightly in the hold.
- **Use for:** The energy peak of a film: several product screens collapse into one brand word.
- **Combine with:** `page-waterfall-wall` (Show many screens before the collapse); `outline-word-fill` (Quieter follow-up for the brand word); `logo-shrink-wordmark-lockup` (Calm end card after the peak)
- **Choose it instead of:** fracture and impact-burst-kit are impact without product screens. deck-deal-flyin deals cards and leaves them readable. Choose this when screens must turn into a slogan.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx; UI cards are drawn in code
- **Watch out:** Do not freeze the cards after they land, blur them, or add particles or extra rings: all rejected by the author. UI is laid out at 1.75 zoom so text stays sharp when scaled up.
- **Recipe, code and clip disagree:** The recipe says cards stay fully opaque for the first 60% of the collapse; the code uses 55%.

### `circle-match-iris`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/circle-match-iris.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/circle-match-iris.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/circle-match-iris/CircleMatchIris.tsx) · Calm: use as it is

- **What you see:** A leaderboard dims except one row, whose lime avatar circle pulses twice with ripples. The avatar hollows out into a ring that grows and pushes a circular opening over the frame. Inside, the same circle has become a goal ring that sweeps to 87% while the number counts, with a headline on the right.
- **How it works:** One centre (540,540) drives avatar, ripples, clip-path circle and ring. Match: a stroke as wide as the disc thins from 65 to 44px while its radius goes 32 to 300, ease (0.16,1,0.3,1). Iris radius = ring edge + 10 + 2400px, bezier(0.62,0,0.32,1). Old page scales 1.03 to 1.22 and dims to 0.45. Sweep to 87% is strokeDasharray, bezier(0.4,0,0.12,1).
- **Timing (30 fps):** 165f. Rows 0-18, dimming 14-32, pulses at 18 and 30, squeeze to 0.9 at 40-47, disc to ring 47-75, iris fills 54-84, sweep and count 60-118, headline 76-104, hold 118-165.
- **Use for:** From a person or product icon to its own data: avatar to goal ring, app icon to usage chart.
- **Combine with:** `scan-bracket-sweep` (Pick out the row before the circle opens); `needle-sweep-selftest` (Continue with more round gauges); `hit-counter` (Hand over to a big total)
- **Choose it instead of:** mask-wipe opens a rectangular card into its detail page; this needs a circle on both sides. letterform-zoom goes through a letter. Use this when the shape itself carries the story.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Both circles must be concentric; more than 10px off is obvious, so share one set of constants. The anchor must be a true circle, not a rounded square.

### `gradient-transition`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/gradient-transition.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/gradient-transition.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/gradient-transition/GradientTransition.tsx) · Calm: use as it is

- **What you see:** A full-screen violet, magenta and ice-blue background keeps changing: bands turn behind "Bend light.", a glow wanders diagonally behind "Focus it.", then a three-colour wheel turns and slows behind the logo and tagline. A small line at the bottom prints the live gradient values.
- **How it works:** Three CSS gradients on a 480x270 layer scaled 4x. Linear: 18 to 198deg, stops mixed in HSL. Radial: centre 24%,72% to 68%,38%, radius 48 to 80% of 480px. Conic: centre 64%,54%, from 0 to 250deg, first colour repeated last, blur 9px on the small layer. Opacity cross-fades between types. Dark scrims protect the text; grain hides banding.
- **Timing (30 fps):** 200f. Linear 0-68 (0.4,0,0.2,1), radial 56-132, conic 118-200 with bezier(0.45,0,0.2,1). Cross-fades 56-68 and 118-132. Lines in at 6 and 66, out at 52 and 114, logo from 128, tagline 142-162.
- **Use for:** Living background for title cards, section openers and brand statements without a product shot.
- **Combine with:** `gradient-word-sweep` (Same colours moving through the headline); `blur-slide` (Quiet text change on top); `sheen-sweep` (One light pass on the closing logo)
- **Choose it instead of:** aurora-bloom-bg-flip changes the background on one beat; this never stops moving. glow-orb-ambient is a single drifting light. Use this for a long, calm background.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** A radial circle accepts only a length: "circle 45%" turns the layer black. Keep stop brightness well apart or the turn is invisible. Repainting each frame is heavy on a live page.
- **Recipe, code and clip disagree:** The on-screen read-out prints the radial radius as a percentage, which is not valid CSS for a circle. The code itself uses pixels.

### `line-carry-transition`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/line-carry-transition.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/line-carry-transition.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/line-carry-transition/LineCarryTransition.tsx) · Calm: use as it is

- **What you see:** A render card fills its black progress bar to 100% and gets a tick. The line runs out of the card with a terracotta dot at its tip and the camera travels sideways with it. It turns three corners, closes a rectangle, and a flat poster grows inside, beside a rising title.
- **How it works:** One SVG path (length 4944) grows by dash offset. The world is 3840px wide and moves by translateX. During the pan drawn length = 1144 + camera x, so the tip stays at screen x 1480. 8px line, square corners. World gets horizontal speed blur (0.28, max 16); line and tip stay sharp. Tick: spring damping 14 stiffness 220.
- **Timing (30 fps):** 190f. Bar 4-40 (ease-out), 6f pause, run out 46-56, pan 1920px in 56-112 (0.65,0,0.35,1), frame closes 112-136, dot fades 136-142, poster 136-166, title from 100, hold 166-190.
- **Use for:** Signature link between two scenes: progress bar to picture frame, underline to chart axis.
- **Combine with:** `draw-svg-trace` (Same line look for icons before or after); `marker-underline-title` (The underline can be the line that departs); `bezier-source-converge-merge` (Continue with lines that join up)
- **Choose it instead of:** whip-pan also moves sideways but hides the change in blur; here nothing is cut and one line leads. draw-svg-trace only draws an element.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Line growth and camera must run at the same speed or the tip leaves the frame. Start from a real element. Fill the frame only after it closes. Once per film.

### `mosaic-reframe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/mosaic-reframe.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/mosaic-reframe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/mosaic-reframe/MosaicReframe.tsx) · Calm: use as it is

- **What you see:** Twelve warm photos rise into a neat grid. A pill switch slides from Grid to Mosaic and the photos glide into a layout with one large picture and a caption. It slides to Cascade and they fan out as tilted white-bordered prints down a diagonal, leaving room for a headline.
- **How it works:** Each tile interpolates centre, width, height and rotation separately, not one scale. Move ease bezier(0.75,0,0.15,1); size trails 2f, rotation 4f with bezier(0.45,0,0.3,1.22). In flight a sine lifts the tile: scale +3.5%, bigger shadow. Cascade rotates -15deg plus 3deg per tile. z-order flips only when nothing overlaps.
- **Timing (30 fps):** 214f. Rise 0-28, hold, switch at 52 (12f), tiles start 4f later: 26f each, 10f total stagger, to 92 (size 94). Hold to 128, second switch, 30f each with 14f stagger, to 176 (rotation 180). Headline from 158, subline done at 190, hold to 214.
- **Use for:** Shows flexible layouts: portfolio, gallery, templates, photo products. Same content, many views.
- **Combine with:** `autolayout-gap-dial` (Another layout control that drives content); `bento-light-up` (Highlight tiles once the mosaic rests); `drift-assembly` (Bring the pieces in before the grid)
- **Choose it instead of:** autolayout-gap-dial only changes spacing. page-waterfall-wall shows a wall of pages. card-stack keeps one pile. Pick this when the layout change itself is the message.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx; photos are drawn as SVG in code
- **Watch out:** Do not swap width/height for a scale: corners and pictures distort. Use object-fit cover for real photos. Change stacking order only while tiles do not overlap.

### `barn-door-split`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/page-turn-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/barn-door-split.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/page-turn-transitions/BarnDoorSplit.tsx) · card `page-turn-transitions` · Adapt: tone it down first

- **What you see:** A cold grey page for version 3 gets a hairline of light down its middle. The crack opens, light spills through, and the page splits into two halves that slide off left and right. The new black and orange page for version 4 settles into place and its numbers roll to better values.
- **How it works:** Two 960px overflow-hidden halves hold the same old page; the right one is offset -960px. translateX: 16px gap (ease-in), then 1000px each with bezier(0.42,0,0.8,0.25) and speed blur (0.09, max 22). Inner edges carry a 10px lit strip and a 620px screen-blended glow. New page scales 1.08 to 1 with (0.16,1,0.3,1) under a fading beam.
- **Timing (30 fps):** 150f. Hairline 20-30, crack 30-40, doors leave 40-64, new page settles 42-78, light fades by 76, subtitle words from 64, stats appear from 66 (4f apart) and count 72-110. Push-in of 1.8% runs 78-150.
- **Use for:** Old gives way to new: a redesign, a version launch, before to after at chapter level.
- **Combine with:** `hit-counter` (Continue the improved number); `before-after-slider-scrub` (Then compare both versions in detail); `spotlight-hero-card` (Focus one thing on the new page)
- **Choose it instead of:** versus-slam brings two halves together; this takes them apart. blinds-slice uses 12 strips. mask-wipe enters one card. Choose this for a single ceremonial old-to-new swap.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** The halves must join invisibly while closed; watch odd widths in real screenshots. Same layout on both pages or replacement is not understood. At most twice per film.

### `ink-bleed-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/print-texture-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/ink-bleed-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/print-texture-transitions/InkBleedReveal.tsx) · card `print-texture-transitions` · Adapt: tone it down first

- **What you see:** A cream book-like page with a serif title sits still. A small drop of dark ink lands left of centre and spreads with ragged, feathery edges, eating the page. Behind the dark rim a clean dashboard appears sharp, fills the frame and stays completely still.
- **How it works:** SVG mask circle at 800,420 passes through feTurbulence (0.02, 3 octaves, seed 7) and feDisplacementMap 60 to 160. Radius 0 to 1450, Easing.out(quad), wobbling 8%. Outer ink leads by 20-42px (opacity .42, blur 3.2), dense ink by about half that (.86, blur 1), plus a halo 110px further (.12, blur 34). Next page sits in a foreignObject, scale 1.035 to 1 from the drop point.
- **Timing (30 fps):** 130f. Still 0-14, drop lands 14-22, ink spreads 20-98, wobble fades out 78-98, mask removed at 100, fully still 100-130.
- **Use for:** Editorial, craft or heritage brands; paper to product; a slow chapter change with a handmade feel.
- **Combine with:** `paper-title-card` (Paper title page to be eaten by ink); `brand-ink-open` (Shares the ink language at the start); `document-typewriter-reveal` (Fits the same paper world)
- **Choose it instead of:** light-leak-burn is the warm film version of a material change. circle-match-iris is a clean circle with a meaning. grain-dissolve breaks up text, not a scene.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Fixtures.tsx (FakeDashboard)
- **Watch out:** Remove the mask once full: turbulence shimmers and the end never becomes still. Keep the seed fixed. Avoid faces or logos in the old scene; they break up like a fault.

### `flash-cut`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/shot-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/flash-cut.mp4) · no demo file · card `shot-transitions` · Adapt: tone it down first

- **What you see:** A search result card with a gold outline is clicked (a ring spreads) and the camera moves in on it. The picture washes out to a warm cream-white, and as it clears a different page, the detail page of that project, is in place. The camera then drifts slowly while table rows drop in one by one and a small caption fades in below.
- **How it works:** The outgoing shot scales in on the clicked card while a full-screen light layer rises and falls across the hard cut, so the swap happens inside the flash. The recipe places a reusable FlashCut component at cut minus 5 frames, but that file is not in the repo copy; opacity values unknown.
- **Timing (30 fps):** Recipe: flash about 10f, from 5f before the cut to 5f after it, taken from the neighbouring shots. Exact schedule of the preview clip: unknown (no code for it in the repo).
- **Use for:** Quick link between two product screens of similar energy, usually right after a click.
- **Combine with:** `cursor-flyover` (A click gives the flash its reason); `crash-zoom-punch` (Push-in energy leading into the cut); `list-reveal` (Clean next page after the flash)
- **Choose it instead of:** light-leak-burn is the warm, slower version. white-flash-logo-simplify-cut turns one logo into another. invisible-cut hides the change behind an object. Choose this for a plain, fast cut.
- **Needs:** FlashCut component named in the recipe is missing from the repo copy; rebuild as a simple full-screen fade. Needs two page screenshots.
- **Watch out:** Flash only to cover a real cut, never as decoration. One transition per seam: do not add it to a whip or window move. Avoid repeated flashes for photosensitive viewers.
- **Recipe, code and clip disagree:** The recipe names assets/lib/FlashCut.tsx and template/src/aifl/Main.tsx; neither is in the repo copy, and demos/ has none for this style. Recipe says white flash; TEMPLATE.md says warm white, which matches the warm cream in the clip.

### `whip-pan`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/shot-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/whip-pan.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/shot-transitions/WhipBrakeReal.tsx) · card `shot-transitions` · Adapt: tone it down first

- **What you see:** A row of project cards with a ruler below and a big serif index number stands still. It shoots sideways in a horizontal smear while the number spins from 02 to 09, brakes, and glides slowly into place. The target card grows, the others fade back, and its label rises.
- **How it works:** Track translateX covers 7 cards x 524px. Position is the integral of one speed curve: smoothstep over 3f times exp(-6u/60). Directional blur is speed x 0.085, about 26px at the peak (the 64 cap is never reached). The digit wheel follows the same position, blurring vertically. On landing the target scales 1 to 1.2 and lifts 12px; others go to 45% opacity and scale 0.96.
- **Timing (30 fps):** 130f. Hold 0-24, speed peaks at f27 (about 310px per frame) and then only falls; about 65% of the way by f36, long glide to f84. Card lifts 80-98, label 88-104, still to 130.
- **Use for:** Jump fast through a catalogue or between two feature screens, then land on something to read.
- **Combine with:** `tape-scroll-fixed-pointer` (Same fixed pointer idea for a number); `spotlight-hero-card` (Hold on the chosen card); `changelog-scroll-brake` (Vertical sibling for lists)
- **Choose it instead of:** changelog-scroll-brake is the vertical list version. timeline-travel stops at each milestone. invisible-cut hides the change behind an object. Use this for a fast sideways jump with a readable landing.
- **Needs:** fixtures: Polish.tsx, Look.tsx, demos/_textures/live-layout.json; card screenshots textures/live incl. card4-hires.png
- **Watch out:** Use one continuous speed curve; separate eased parts make it jump twice. Well under 300px per frame the blur does not hide the swap. Keep the glide under 60f.
- **Recipe, code and clip disagree:** The official text describes a change to a new scene; the demo code stays in one long row of cards and lands on another card.

### `mask-wipe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/shot-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/mask-wipe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/shot-transitions/PortalWipeV2.tsx) · card `shot-transitions` · Calm: use as it is

- **What you see:** A light workspace shows six project cards. One blue card lifts while its neighbours fade slightly, then grows until it is the whole screen. Its cover becomes a deep blue world: a glass forecast panel whose curve draws itself and two floating number cards. Everything comes to rest.
- **How it works:** An overflow-hidden window mixes position, size and radius from the card to 1920x1080 with bezier(0.7,0,0.3,1). The world inside scales 0.42 to 1 on the same t. The card face fades by 1-3.6t. Two depth layers spread by 0.08 and 0.3 with Easing.out(cubic). Before that the card lifts 10px and scales 1.03; others dim to 0.82.
- **Timing (30 fps):** 140f. Hold 0-14, card lifts 14-26, window grows 26-66 (40f), chart draws 34-66, layers settle by 74, still 74-140.
- **Use for:** "Open this feature": from an overview grid into the detail page of one card.
- **Combine with:** `cursor-flyover` (Cursor selects the card first); `bento-light-up` (Overview grid that lights the card); `pull-back-isolation` (Return from detail to overview)
- **Choose it instead of:** letterform-zoom enters through a letter; circle-match-iris through a circle. panel-to-canvas turns a panel into the page. Use this when the card is a true preview of the next scene.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Window and inner scene must share one progress value. The card face must fade early, or huge stretched text shows. Only two depth layers, and a full stop at the end.

### `glitch-displace`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/tear-streak-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glitch-displace.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/tear-streak-transitions/GlitchDisplace.tsx) · card `tear-streak-transitions` · Loud: only on request

- **What you see:** A dark release console climbs from 90 to 99 percent. Thin strips twitch, then the page tears into horizontal strips that jump sideways with coloured ghosts and scan lines. In the middle of it the page changes from blue to teal and reads "Shotcraft is live." The strips snap back and a bright wave runs over the row of tiles.
- **How it works:** 16 uneven strips each show the full page, shifted up to 70px by a sine hash of strip and frame (power 0.6, fixed energy per strip, some still). Ghosts are teal and blue single-colour copies at +/-12px, screen blended. Two random scan lines per frame. Cut frame: brightness 1.28 then 1.12 and a 1.6% zoom kick. All tear layers unmount at the end.
- **Timing (30 fps):** 135f. State A 0-44, warning twitch of two strips 30-31, tear 44-60: rises in 3f, page swaps at 54, fades out linearly by 60. Count 58-88, figures 64-94, green wave 60-104, then hold to 135.
- **Use for:** A sudden system change: outage, switch, going live. Only for tech or gaming tone.
- **Combine with:** `glitch-cycle` (Same fault language on type); `terminal-3d` (Console scene before the jump); `hit-counter` (Number payoff after going live)
- **Choose it instead of:** glitch-cycle glitches words, not the page. flash-cut hides a cut quietly. fracture breaks things into pieces; this keeps every strip whole.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Hide the swap inside the strongest frame. Remove every strip and filter afterwards, not just opacity 0. Use strips, not blocks. On light pages the ghosts need multiply instead of screen.

### `invisible-cut`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/transition-hidden-cut.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/invisible-cut.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/transition-hidden-cut/InvisibleCut.tsx) · card `transition-hidden-cut` · Calm: use as it is

- **What you see:** On a sand-coloured page the Render button is pressed and starts spinning. A large, soft, dark brown object sweeps past right in front of the lens. When it has passed, the page is a finished one with a ticket card whose stamp drops and gets a tick. It is meant to feel like one unbroken shot.
- **How it works:** A gradient slab (2600px solid core, 340px soft edges, no blur filter) crosses right to left with bezier(0.3,0,0.7,1). Pages swap in the frame the core covers the full width. A 640px soft shadow runs ahead. Content pans +40 to -40px through the cut; page A is dragged 28px left, B settles from 28px right. Stamp: spring 13/190, scale 1.8 to 1.
- **Timing (30 fps):** 110f. Still 0-24, press at 24, label changes at 28, sweep 32-46 (14f), hard cut at 39, page B settles 39-53, stamp from 46, tick 51-65, text rows 45-73, hold to 110.
- **Use for:** Skip a waiting time: click, something passes the lens, done. Order, render, booking, export.
- **Combine with:** `attention-bounce` (Point at the button before the press); `product-card-progressive-assemble` (Build the result card after the pass); `list-reveal` (List what was finished)
- **Choose it instead of:** flash-cut uses white, light-leak-burn warm light; this uses an object, so it feels most like one take. whip-pan moves the camera itself. Use this for a cause and its result.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** At least one frame must be fully covered, and here only frame 39 is: check frame by frame after changing width, speed or cut. Show an action before and its result after. Leave margin for the slow sideways move.
- **Recipe, code and clip disagree:** A code comment says the core covers the screen for more than one frame. Worked out from the curve, only frame 39 is fully covered.

### `versus-slam`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/transition-hidden-cut.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/versus-slam.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/transition-hidden-cut/VersusSlam.tsx) · card `transition-hidden-cut` · Loud: only on request

- **What you see:** A paper page asks "What does a promo take?" with a slanted ink line. A black poster half and a red poster half rush in from both sides and crash together along the slanted seam. The frame flashes and shakes, a round VS stamp lands, and "14 days" and "1 prompt" settle with details below.
- **How it works:** Two layers clipped by slanted polygons (seam about 78deg) move from +/-1240px with a cubic ease-in and speed blur (0.1, max 36). Impact: paper-white flash 0.85 to 0, shake 16px*exp(-t/1.7), stamp spring damping 12 stiffness 260 from scale 1.9, ring and 12 speed lines. Numbers go 1.05 to 1 (spring 14/220).
- **Timing (30 fps):** 105f. Question words 1-27, rush 18-28 (10f) covers them, impact at 28: flash 3f, shake about 5f, lines 7f, ring 16f. Numbers settle from 30. Details 36-64, left 4f before right. Bottom line 54-72, 1.5% push 38-105.
- **Use for:** Direct comparison: old way against new way, us against them.
- **Combine with:** `score-slam` (Follow with the winning number); `before-after-slider-scrub` (Calm proof after the loud claim); `hit-counter` (Count up the saving)
- **Choose it instead of:** barn-door-split is the opposite move: halves part. before-after-slider-scrub compares quietly in one picture. Use this only when two sides really stand against each other.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Flash, shake and stamp must start on the same frame. Keep the seam slanted; a straight one looks like a slide deck. Without real opposition the VS makes no sense.
- **Recipe, code and clip disagree:** The comments say the numbers are 340px and rebound from 1.04; the code uses 360px and 1.05.

### `light-leak-burn`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/transition-hidden-cut.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/light-leak-burn.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/transition-hidden-cut/LightLeakBurn.tsx) · card `transition-hidden-cut` · Adapt: tone it down first

- **What you see:** A night mountain scene in a camera viewfinder reads "Frame motion." A warm orange glow creeps in from the top right, grows until most of the picture is burned out, and slides off toward the bottom left. Underneath, the scene has become a golden sunset reading "Craft the shot."
- **How it works:** Three radial-gradient ellipses (3000, 2300, 1700px, rotated -34deg, screen blend, no blur) travel from upper right to lower left. Intensity climbs as t squared and falls with (0.22,1,0.36,1). At peak the page gets brightness +85%, contrast -50%, saturation -25%; a white core uses intensity cubed. New picture settles from scale 1.04.
- **Timing (30 fps):** 130f. Title 2-26, light rises 24-52 (28f), peak at 52, new picture from 53, light fades to 95, mode switch slides 54-68, second title 62-90, hold 95-130.
- **Use for:** Warm chapter change for travel, lifestyle, camera or food brands; day to night, before to after mood.
- **Combine with:** `theme-sweep-toggle` (Same day and night idea in the interface); `orbit-ring-title-open` (Cinematic title before it); `blur-slide` (Soft text change after the light)
- **Choose it instead of:** flash-cut is white and much shorter. aurora-bloom-bg-flip changes a background colour. ink-bleed-reveal is paper and ink. Use this when the change should feel like film and sunlight.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx; scenery is drawn as SVG
- **Watch out:** Light alone looks like a sticker: also wash out the page below. Fade the old title with the light or viewers see words swap. One light effect per film.
- **Recipe, code and clip disagree:** The recipe says 28f rise, the comment 27f; code gives 28f. The code shows the new picture from frame 53, one frame after the peak.

### `letterform-zoom`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/transition-travel.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/letterform-zoom.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/transition-travel/LetterformZoom.tsx) · card `transition-travel` · Adapt: tone it down first

- **What you see:** A dark title card shows the giant word EDITS, its letters cut out so that glowing orange light shines through. The camera moves into the upright of the letter I, faster and faster, until the opening fills the frame. We are then on the orange page behind it, where a render card fills its bars.
- **How it works:** SVG mask cuts 560px, weight 900 text out of a plate. Plate scale = 30^u around 973,515 (centre of the I stem, 106px wide), u on bezier(0.6,0,0.85,0.5). Blur 0-20px is divided by scale; four ghost plates, 0.8-3.2f earlier, make the zoom trail. The plate fades between scale 14 and 26. The page behind scales 1 to 1.08 and focuses from 18px blur.
- **Timing (30 fps):** 150f. Card 0-26, 2% pull back 26-34, push 34-86 (52f), page comes into focus 64-90, plate fades about 82-85, page settles to 116, count 96-126, bars 100-140, DONE badge from 124, hold to 150.
- **Use for:** Chapter title that becomes the door into the next section; title and transition in one.
- **Combine with:** `text-as-mask` (Same cut-out type held as a title); `stroke-segment-build` (Build the word before entering it); `product-card-progressive-assemble` (Finish the card on the new page)
- **Choose it instead of:** text-as-mask only shows pictures inside letters. mask-wipe enters through a card, circle-match-iris through a circle. flying-words sends text past the lens.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx; weight 900 sans font
- **Watch out:** The zoom centre must sit in the stroke (the hole), not in the counter, and be re-measured for each font and word. Divide blur by scale. No readable page text through the letters.
- **Recipe, code and clip disagree:** The official text says it pushes through the counter; code pushes through the stroke of the I, the cut-out hole. One comment says two ghost layers; the code draws four. Comment puts the takeover at 76-86; the fade really falls near 82-85.

### `white-flash-logo-simplify-cut`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/white-flash-logo-simplify-cut.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/white-flash-logo-simplify-cut.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/white-flash-logo-simplify-cut/WhiteFlashLogoSimplifyCut.tsx) · Adapt: tone it down first

- **What you see:** A shiny, colour-shifting logo word sits on a dark violet stage with a reflection and one light sweep. It brightens, a thin horizontal flare stretches out, and white bursts from its centre until the frame is white. As it fades, the same word stands in plain ink on paper; symbol, amber line and tagline follow.
- **How it works:** Text with four stacked backgrounds clipped to it: a 300% wide iridescent gradient moving 1.1% per frame, shading, chrome band, one sheen. Bloom copy blur 38px, flipped reflection at 0.22. Charge: brightness 1 to 1.7 plus a horizontal lens flare opening from the word centre. Burst: radial white from the word, t squared. Scenes swap on full white. Flat word scales 1.03 to 1.
- **Timing (30 fps):** 120f. Show 0-34 (sheen 6-34), charge 34-46, flare 34-48, burst 44-50, pure white 50-54, white fades 54-76, amber line 72-86, symbol 74-96, tagline words 78-112, 1% push-in 96-120.
- **Use for:** End of a flashy section: the rich logo turns into the official flat one.
- **Combine with:** `gradient-word-sweep` (Colourful wording before the logo); `draw-svg-trace` (Draw the symbol afterwards); `cursor-flyover` (Lead into a call to action)
- **Choose it instead of:** flash-cut joins any two pages; this keeps one logo in place and changes its look. icon-flip-bloom swaps an icon by turning it. grain-dissolve turns a sentence into a logo.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Both words need the same size and centre. Swap only on the fully white frame. Fade the white away, do not fade the flat logo in. Keep the sheen clipped to the letters.
- **Recipe, code and clip disagree:** Comments say the hold starts at f96; the last tagline word lands at f112.

### `blinds-slice`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/wipe-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/blinds-slice.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/wipe-transitions/BlindsSlice.tsx) · card `wipe-transitions` · Adapt: tone it down first

- **What you see:** A cream magazine page with the giant word "Frame." stands still. Twelve vertical slats, each a strip of the page, turn over one after another from left to right like window blinds, with dark gaps between them. Their backs form a bright red page with the word "Craft." The line at the top draws again and it holds.
- **How it works:** 12 slats of 160px, preserve-3d, shared perspective 1900, rotateY 0 to -180 around their own centre, two faces with hidden backs. Spring damping 13, stiffness 75, about 5deg overshoot. Each face darkens by 0.5*sin, gets a highlight near 35deg and a 2px lit edge. A dark slot sits behind. Camera pushes to 1.02 and eases back. The 3D layer unmounts once settled.
- **Timing (30 fps):** 132f. Still 0-24, slats start 24-52 (24 + 28*(i/11)^0.78, gaps shrink 4.3f to 2f), each about 13f to 180deg, unmount at 80, header line redraws 82-102, hold to 132.
- **Use for:** General page or chapter change that needs no matching element; suits editorial and grid layouts.
- **Combine with:** `split-text-stagger` (Same left to right rhythm in type); `paper-title-card` (Paper style title before it); `list-reveal` (Calm content on the new page)
- **Choose it instead of:** card-flip-reveal turns separate cards. barn-door-split opens in two halves. bottom-push-stack-wipe moves whole pages. Use this for one neutral, graphic page change with visible rhythm.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Unmount the slats only after the last spring settles (about 80f) or the page jumps. The two pages need strong contrast. Draw vignette and grain once on top. At most twice per film.
- **Recipe, code and clip disagree:** Card and comments give a first gap of 3.4f; the formula gives 4.3f.
