# Video ShotCraft styles: UI Entrance

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## UI Entrance (22 styles)

### `avatar-bracket-carousel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/avatar-bracket-carousel.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/avatar-bracket-carousel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/avatar-bracket-carousel/AvatarBracketCarousel.tsx) · Calm: use as it is

- **What you see:** Dark frame. 'Your' and 'agent' appear with a violet four-corner bracket between them. A round icon sits in the bracket, a small role pill below. Three times the icon queue moves up one step: the new icon grows and sharpens, the old one shrinks, dims and blurs above. Director, Editor, Animator, Sound. Holds on Sound.
- **How it works:** Drawn at 480x270 and scaled x4. One continuous position: sum of 3 springs (E.spring, bounce 0.25). For each avatar d=|k-pos|: scale max(.5,1-.38d), opacity 1-.62d, blur min(3,2.4d)px, y (k-pos)*76px, plus a small speed stretch. Labels fade faster (1-2.2d). Bracket corners close in 14px at the start and pulse 7% on each switch (sine). The sentence never moves.
- **Timing (30 fps):** 156f. Bracket locks at 3-17% of the shot. Switches at 24%, 46%, 68%, 34f apart, each 22f, so about 12f still. Words enter over 13% with 10px rise and 2px blur. Holds from about 82% to the end.
- **Use for:** One sentence that lists several roles, presets, integrations or audiences without a bullet list.
- **Combine with:** `card-stack` (follow the roles with the set of things they make); `blur-slide` (same soft focus for the next line)
- **Choose it instead of:** pill-slot-cycle and picker-carousel-feature-cycle also swap content in one place. Choose this one when the swapped item is a face or icon inside a sentence.
- **Needs:** _fixtures/Motion, _fixtures/Polish. Inline SVG icons and bracket paths.
- **Watch out:** All px values are in the 480x270 layout: multiply by 4 for 1920. A fifth avatar needs a fourth entry in SWITCHES that ends before 86%, or it never enters the bracket. Position and bracket pulse both read that list.

### `bezier-source-converge-merge`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/bezier-source-converge-merge.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bezier-source-converge-merge.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/bezier-source-converge-merge/BezierSourceConvergeMerge.tsx) · Calm: use as it is

- **What you see:** Light grey frame. Four white icon discs pop in on the left and thin curves draw from each to a logo disc on the right. Small violet dots glide along the curves. The discs slide down their curves, shrink and vanish near the logo. A ring pulses, the lines erase from the left, the logo moves to centre and 'From screenshot to showreel' darkens word by word.
- **How it works:** SVG paths with dasharray=length and dashoffset for draw-on; a negative offset erases from the start. Discs follow the real curve, size 44 to 15px over the first 75% of travel, then to 0 in the last 25%: this late collapse reads as absorbed. Logo disc scales .7 to 1, pulses +12% outBack. The scene pans to centre as lines erase.
- **Timing (30 fps):** 168f, in share of shot: lines from 4% with 4.5% stagger, 17% each, outQuad; discs travel 34-74% inOutCubic; dots loop twice 10-74%; pulse 70-86%; erase 78-90%; pan 76-93%; caption from 84%, hold to the end.
- **Use for:** Many sources becoming one product: integrations, imports, unified inbox, data pipeline.
- **Combine with:** `integration-hub-map` (alternative beat where connections stay live); `list-reveal` (after the merge, show the one interface)
- **Choose it instead of:** integration-hub-map keeps all apps connected around a hub; here the sources are swallowed and only the logo remains. flyline-arc and orb-flyline-relay are about a travelling light.
- **Needs:** _fixtures/Motion, Polish, Brand (ShotcraftMark).
- **Watch out:** SVG length calls can fail on the first frame; precompute the points. The end point must sit under an opaque disc or line ends show. More than 6 lines look tangled.
- **Recipe, code and clip disagree:** In the clip, travelling dots appear on the lower lines before those lines have been drawn.

### `card-stack`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/card-stack.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/card-stack.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/card-stack/CardStack.tsx) · Calm: use as it is

- **What you see:** Pale stage. White template cards shoot up from below one after another, faster and faster, and pile into one stack while a counter runs to 09. The pile opens into a wide hand-of-cards fan. The blue centre card slides up out of the fan with an outline, and 'Start from a shot recipe.' rises word by word above. Holds still.
- **How it works:** Each card: spring damping 13, stiffness 150, y 820 to 0, 9 degree tilt that settles, vertical blur up to 10px. Each landing dips the pile 5px. Fan: one spring damping 20, stiffness 95; card k=i-4 gets rotate 6.5k deg and x 138k px, pivot 50% 130%, perspective 1800. Pile squeezes 2% first. Camera 1 to 1.06, then .88. Centre card lifts 72px with overshoot.
- **Timing (30 fps):** 150f. 9 cards start in f2-42 with shrinking gaps, first touch about 7f, settled about 23f. Squeeze 62-72, fan f68 to about 93, pull-back 64-106, hero lifts at 102 for 18f, title from 106, sheen 108-130, subtitle 116-134, hold 16f.
- **Use for:** Introduce a set: templates, plans, features, a library. Also a lead-in to a logo or headline.
- **Combine with:** `deck-deal-flyin` (deal the cards into the real page grid); `contact-shadow-lift` (then lift the chosen card with weight)
- **Choose it instead of:** deck-deal-flyin deals many cards into a page grid. research-card-stack-scroll keeps piling without opening. Choose this for a small set that ends as a readable fan with one hero.
- **Needs:** _fixtures/Polish, Look, Brand. Card covers are drawn in SVG; replace with real page crops.
- **Watch out:** Use an odd number of cards or there is no centre card. Adding cards pushes landings into the fan: move the squeeze and fan start later. Over 11 cards, use 4-5 degrees each.
- **Recipe, code and clip disagree:** Official text says eight cards and omits the hero card and title; code, card and clip have nine. Card and comments promise a slight fan overshoot, but damping 20, stiffness 95 gives none: use damping 15 or less.

### `carousel-3d`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/carousel-3d.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/carousel-3d.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/carousel-3d/Carousel3D.tsx) · Adapt: tone it down first

- **What you see:** Dark green-black stage, a ring of upright cards; the front card has a lime outline and its name sits below. The ring turns, the next card lights up and the caption rolls to its name. 8 cards, one full turn, and the last frame matches the first so it loops.
- **How it works:** Each card: rotateY(i*45deg) translateZ(700px, +44 at the front). Parent rotates by -spin. Front and back faces hold the same content with backface hidden, so nothing is mirrored. Perspective 2200, ring rotateX -9deg, camera fixed. Highlight is computed from angle within 26 degrees. Floor reflection is a scaleY(-1) copy.
- **Timing (30 fps):** 168f, one turn. Half constant rotation, half stepped: 8 steps of 21f, each 8f rest and 13f smooth move. Caption rolls on the same step. No entrance or exit; seamless loop.
- **Use for:** Portfolio, template gallery or integration list as a looping hero or background.
- **Combine with:** `card-stack` (open with a pile, then show the ring); `spotlight-hero-card` (stop on one card and focus it)
- **Choose it instead of:** page-waterfall-wall shows endless volume with no focus; picker-carousel-feature-cycle is a flat list. Use this when each item needs a turn at the front.
- **Needs:** _fixtures/Polish, Look, Brand. CSS 3D, no three.js.
- **Watch out:** Never put opacity or filter on the preserve-3d parent: the ring goes flat. Keep turns and steps whole numbers or the loop jumps. More than 12 cards needs a larger radius.

### `cloner-depth-echo`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/cloner-depth-echo.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/cloner-depth-echo.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/cloner-depth-echo/ClonerDepthEcho.tsx) · Adapt: tone it down first

- **What you see:** Dark lime-lit stage, one status card fades in on the right with a large 'x1' at lower left, then waits. Seven fading copies pop out behind it in a diagonal line while the number climbs to x8, they hold, all rush back into the card, the card pulses, its eight cells light and a title lands.
- **How it works:** Seven copies step back about -58px x, -6px y, -250px z each, perspective 1500 with the vanishing point at (360,120) so they trail to that corner. Springs damping 15, stiffness 150, mass .9. Opacity falls to 28%, blur grows to 1.6px. The return is one strong ease-in for all copies. Card pulses to about 1.04 on the merge. Render from back to front.
- **Timing (30 fps):** 138f. Card in 0-16f, press 16-24f, copies from f24 every 2.2f, hold about 32f with a 2% push, all merge f76-86, pulse and cells after f86, then title and hold.
- **Use for:** One becomes many: batch jobs, multi-tenant, one prompt giving several results.
- **Combine with:** `product-card-progressive-assemble` (build the card first, then multiply it); `radial-wave` (carry the scale message into a wide grid)
- **Choose it instead of:** multiplane uses different layers for depth; this repeats the same card to say quantity. card-stack gathers different cards.
- **Needs:** _fixtures/Polish, Look (springAt, Dust, TextReveal), Brand.
- **Watch out:** With a centred vanishing point the copies hide behind the card; move it to a corner. Spread staggered, return simultaneous. Fewer than 5 copies do not read as a line.
- **Recipe, code and clip disagree:** Comments say the merge pulse is 1.06; the damped sine in the code peaks at about 1.04.

### `deck-deal-flyin`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/deck-deal-flyin.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/deck-deal-flyin.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/deck-deal-flyin/DeckDealFlyin.tsx) · Adapt: tone it down first

- **What you see:** A close, tilted view of a thick stack of white cards on a dark desk. Cards are dealt faster and faster into the empty grid of a page while light spreads over it. The camera rises to a diagonal view of the full page, and a small line and a headline rise on the left.
- **How it works:** 26 cards, pile step 3px. Flight bezier(.3,0,.2,1) with a z arc and scale peak, then settle bezier(.3,0,.25,1.15), then a press to .996. Ghost copy blur 7px, opacity .28. Shadow settles later than the card. Camera keys joined by a Hermite curve: zoom 1.9 to .5, rotX up to 52, rotZ -26, perspective 1100 to 3300. Warm-up: pile down 48px, top card back 30px.
- **Timing (30 fps):** 150f. Warm-up f26-36. Card k starts at 36+4k-.0792k(k-1), so gaps go 4f to .2f; 8f flight, 4f settle, press in the last 2f. Page lights up f34-64. Last card lands about f99. Titles from f100. Camera arrives f110, then a slow push to f150.
- **Use for:** Large volume flowing into a list or grid page: projects, assets, results. Not as the first shot.
- **Combine with:** `card-stack` (smaller, calmer version earlier in the film); `spotlight-hero-card` (after the full board, focus on one card)
- **Choose it instead of:** bento-light-up reveals a wall without movement; card-stack has nine cards and a fan. Use this only when 'pouring in' is the message.
- **Needs:** _fixtures/Polish, Look, Brand; _textures/live-layout.json and page screenshots via staticFile.
- **Watch out:** Small warm-up moves are invisible in a wide shot (4px failed, 48px passed). Raise perspective with the camera tilt or near cards clip; with CSS zoom, multiply perspective by the zoom. Landed cards must end with an identity transform to avoid drift.
- **Recipe, code and clip disagree:** Ghost trail: the card says blur 6px, opacity .25; the code uses 7px and .28.

### `doc-park-left-pill-deal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/doc-park-left-pill-deal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/doc-park-left-pill-deal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/doc-park-left-pill-deal/DocParkLeftPillDeal.tsx) · Calm: use as it is

- **What you see:** A white document on a light stage scrolls slowly, then slides left until it is partly out of frame. Only about a third stays visible, and three outlined pills arrive on the right one at a time, each with a highlighted source line, a thin connector and a caption that darkens word by word. The pills stay as a list.
- **How it works:** Document: translateX 0 to -55%, scale 1 to .92, origin left centre, inner text scrolls at constant speed. Each pill has two clocks: opacity fast (outQuad), position slower with outBack (y 14 to 0, scale .94 to 1). Marker highlight and connector line draw in the document. Each caption is cleared before the next pill.
- **Timing (30 fps):** 174f. Document moves at 6-24% inOutCubic. Pills at 26%, 48%, 70% (38f apart): opacity 6f, movement 11f. Connector draws 7-19f after its pill, highlight 10-23f after, caption from 9f after. Caption and connector clear before the next pill.
- **Use for:** Voice-over led findings: document analysis, recommendations, review notes with the source still visible.
- **Combine with:** `marker-underline-title` (same marker language for the closing line); `list-reveal` (turn the findings into a product list)
- **Choose it instead of:** list-reveal shows a menu without a source. scanline-annotate-focus marks things inside the page. Use this when conclusions must visibly come from a document.
- **Needs:** _fixtures/Motion, Polish.
- **Watch out:** Pixel values are on a 480x270 stage, so multiply by 4 at 1080p. Pill position and document exposure belong together. Four pills do not fit in this length. Do not loop the scroll with a modulo: it jumps.

### `draw-svg-trace`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/draw-svg-trace.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/draw-svg-trace.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/draw-svg-trace/DrawSvgTrace.tsx) · Calm: use as it is

- **What you see:** Warm paper stage, small crop marks at four corners; a black ink line with a pen tip runs clockwise and closes a large rounded rectangle, then a white card fills it and its header appears. Bars grow, text comes in, and a red marker line underlines the key number.
- **How it works:** SVG rect with pathLength 1, dash offset 1 to 0. Pen tip is three short thicker dashes on the same path plus a dot. On closing, the stroke goes black and swells 6 to 11px, then fades as the card's hairline takes over. Content rises 14px with 6px blur. Bars grow from the base. The underline is a second path drawn the same way.
- **Timing (30 fps):** 132f. Crop marks from f0, 2f stagger, 12f each. Trace f10-50 ease in-out cubic. Flash f50-52, back by 58. Outline fades 56-66. Content from f52, 3f stagger, 12f each; bars 1.5f stagger. Underline f74-92 ease-out. Hold 40f with .9% push.
- **Use for:** Names one card, chart or headline as the subject, with a designed or hand-made feel.
- **Combine with:** `marker-underline-title` (carry the marker stroke into the next title); `contact-shadow-lift` (once drawn, the card can lift off the page)
- **Choose it instead of:** wireframe-draw-on draws a whole interface as blueprint; this draws one object. Do not use both drawing styles in one film.
- **Needs:** _fixtures/Polish, Look, Brand. SVG rect must match the card's size and corner radius.
- **Watch out:** If the drawn corner radius differs from the card's, the handover jumps. Under 28f it does not read as drawing, over 60f it looks like loading. No content before the loop closes.

### `contact-shadow-lift`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/element-body-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/contact-shadow-lift.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/element-body-moves/ContactShadowLift.tsx) · card `element-body-moves` · Calm: use as it is

- **What you see:** Three white cards lie on a pale desk in slight perspective and 'Pick' begins to rise as the headline. The first card lifts off the desk and drops back, then the second, then the third lifts and stays floating, selected with an outline and a check. The shadow stays on the desk, wider and softer.
- **How it works:** Desk rotateX 24 to 20deg, perspective 2600. Card translateZ +96px, scale 1.05. Shadows are separate layers on the desk: contact blur 3 to 25px, getting fainter; ambient blur 14 to 54px, moving down-right. First two cards use cubic easing and land; the selected card springs up (damping 16, stiffness 120) to 1.15x lift and stays. Check spring damping 13, stiffness 220.
- **Timing (30 fps):** 150f. Cards lift at f16 and f50: 10f up, 14f hover, 8f ease-in down, .99 scale at touch, back to 1 in 2f. Third lifts at f86 and stays up. Outline f96-106, check from f100. 2.5% push f86-150.
- **Use for:** Pricing, plan or feature choice; gives a calm UI card real weight when it is singled out.
- **Combine with:** `card-stack` (spread the set, then lift the pick); `draw-svg-trace` (draw the card, then raise it)
- **Choose it instead of:** spotlight-hero-card singles out a card with camera and dimming; this uses height and shadow only. list-stack-press is weight on landing in a pile.
- **Needs:** _fixtures/Polish, Look (springAt, TextReveal), Brand.
- **Watch out:** Do not use a box-shadow on the card: it travels with it. A visible lift below 12px is not noticed. Lift one card at a time.
- **Recipe, code and clip disagree:** The card says .99 scale for 2f, then 5f back to 1. The code returns to 1 in 2f. Code header says a 30 to 26deg tilt; the code uses 24 to 20.

### `integration-hub-map`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/integration-hub-map.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/integration-hub-map.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/integration-hub-map/IntegrationHubMap.tsx) · Loud: only on request

- **What you see:** A white document page fills a dark violet frame, sits still about half a second, then starts turning in 3D like a door. It flips 180 degrees with a brief edge flash and shows a new hub page; five app icons pop in together, then five coloured light tubes connect together and pulses run to the hub.
- **How it works:** Two-sided card, rotateY 0 to 180deg, perspective 1500, backface hidden. CSS zoom 2.05 to 1 on bezier(.55,0,.18,1) keeps text sharp. Edge bloom peaks at f21. Icons scale .72 to 1, rise 22px, bezier(.34,1.5,.64,1). SVG tubes grow by dash length and reach the hub together, each with a small ripple. Pulses: bright dashes, 4.6px per frame, 74px apart.
- **Timing (30 fps):** 150f. Camera zoom f0-96, one curve. Flip f14-49 ease-out cubic, bloom f19-27, icons all at f52 for 13f, tubes all at f62 for 9f, pulses from f71 to the end.
- **Use for:** Integration or ecosystem section: an old page turns into a connected hub.
- **Combine with:** `bezier-source-converge-merge` (light, calm version of the same message); `glow-orb-ambient` (quiet dark backdrop before or after it)
- **Choose it instead of:** bezier-source-converge-merge absorbs the sources into a logo; this leaves every app connected.
- **Needs:** _fixtures/Polish, Brand. Inline app icons and SVG tube paths.
- **Watch out:** Straight horizontal or vertical SVG lines have an empty box, so gradients and filters vanish: use userSpaceOnUse gradients. Icons together, then lines together; one by one was rejected.

### `list-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/list-reveal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/list-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/list-reveal/ListReveal.tsx) · Calm: use as it is

- **What you see:** Dark stage; a white 'Home' row grows and sharpens into place at left, then darker rows 'Shots' and 'Renders' appear below it one at a time while the list creeps upward. Six rows arrive in total, and a large headline rises on the right once the list is half built.
- **How it works:** Two separate layers. The list moves at constant speed, +48 to -48px. Each row: scale .82 to 1, y 44 to 0, blur 8 to 0, curve bezier(.3,1.18,.5,1) for 1.5% overshoot; opacity finishes at 45% of the move. Icon follows 2f later, shortcut 4f later and slides 14px. Only the active row is white, with one sheen sweep.
- **Timing (30 fps):** 120f. Rows start at f2 + 10f each, 24f per row, so 2-3 overlap; last row settled at f76. Sheen f22-48. Small line f40, headline f46-75, sub line f66-84. Then 36f of hold with drift.
- **Use for:** Navigation, settings or feature menu entrance; low-energy bed under a voice-over.
- **Combine with:** `doc-park-left-pill-deal` (same calm pace for findings after a menu); `blur-slide` (matching soft-focus headline)
- **Choose it instead of:** list-stack-press adds weight and a counter; row-embed drops rows into a page. Choose this for the quietest list entrance.
- **Needs:** _fixtures/Polish, Look (Sheen, Stage, TextReveal, Dust).
- **Watch out:** The list ends 48px above centre, not at 0: plan the next cut or ease it back. Over 8 rows, shorten the stagger. Keep the drift far slower than the row movement.

### `list-stack-press`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/list-stack-press.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/list-stack-press.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/list-stack-press/ListStackPress.tsx) · Adapt: tone it down first

- **What you see:** A light page with an amber 0 at top right; wide paper cards fly up from the bottom with vertical blur and settle in the list. After the first lands the counter rolls to 1 as the next rises and the view widens. Five cards land, each pressing the pile, then one sheen passes.
- **How it works:** Each card rises from 600px below, tilt +/-2deg, scale 1.06 to 1, bezier(.45,.05,.25,1.12). As the next card starts, settled cards dip 6px and return. Counter is one position on a digit strip, one step per landing. Shadow shrinks with height; flight has motion blur. A marker highlight grows under a line. Camera zoom 1.35 to .86, cy 270 to 815, one continuous curve.
- **Timing (30 fps):** 88f. Counter cue 0-6f. Cards start f6,18,30,42,54 (12f apart), 22f flight. Press 4f down, 4f back from each start. Digit roll 8f after landing. Highlight 3f after landing, 7f. Sheen f74-87. Camera ends f82.
- **Use for:** Feeds, inboxes, radars: proof that new items keep arriving and add up.
- **Combine with:** `hit-counter` (give the final count its own beat); `row-embed` (open one item and fill its detail page)
- **Choose it instead of:** list-reveal is lighter with no impact or counter. research-card-stack-scroll overlaps cards for volume. Use this when the total matters.
- **Needs:** _fixtures/PageCam2D, Polish; _textures/live-layout.json; paper1-5.png screenshots.
- **Watch out:** The press fires when the next card starts, 22f before it lands: move it to start + 22 if you want a real impact. A digit roll longer than the 12f gap never finishes. Keep the list face-on so it can be read.
- **Recipe, code and clip disagree:** The card gives cues 18,30,42,54,66; the demo uses 6,18,30,42,54. The card says each landing presses the stack; the code presses at the start of the next flight.

### `neon-frame-forerun`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/neon-frame-forerun.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/neon-frame-forerun.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/neon-frame-forerun/NeonFrameForerun.tsx) · Loud: only on request

- **What you see:** Near-black violet stage. Two white-hot points leave one spot on the left and draw a pink-violet frame in steep perspective, one over the top, one under, and meet on the right with a flash. A black page shows inside and echo frames light behind. The page brightens while its parts drop into place, then the echoes go out.
- **How it works:** Frame is an SVG path drawn from both ends by dash length; glow is four stacked strokes (34, 14, 5, 1.6px), no blur filter. Parts float at translateZ 120-170px with a blurred silhouette shadow that tightens as they fall. Five echo frames recede in Z. View turns rotateY -30 to -12deg, perspective 1600.
- **Timing (30 fps):** 140f. Frame f2-22, flash f21-35, echoes flicker on from f20, 4f apart, page appears f16-30, brightens f24-84, parts land f54-104 (24f each, overlapping), echoes go out f94-114, view settles by f96, then slow drift.
- **Use for:** Ceremonial first look at a UI panel in a dark, neon brand film.
- **Combine with:** `glow-orb-ambient` (dark glow bed that leads into it); `spotlight-sweep` (light passes over the finished page)
- **Choose it instead of:** neon-frame-orbit-drop turns the camera and lands everything on one frame; this lands parts in order. brand-frame-snap is a frame clicking into place.
- **Needs:** _fixtures/Polish, Look, Brand. CSS 3D and SVG.
- **Watch out:** Filter or opacity on a preserve-3d parent flattens the depth. If the drop shadows are not visible the effect fails. Do not use it beside neon-frame-orbit-drop.
- **Recipe, code and clip disagree:** The comments speak of 7 echo frames; the code draws 5.

### `neon-frame-orbit-drop`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/neon-frame-orbit-drop.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/neon-frame-orbit-drop.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/neon-frame-orbit-drop/NeonFrameForerunOrbit.tsx) · Loud: only on request

- **What you see:** Black stage with faint neon rectangles; a violet-orange frame is traced around a page standing at an angle, and the page goes from dark grey to light with its text hovering on soft shadows. The view swings from the left side to the right while every part drops and lands on the same frame, then all is still.
- **How it works:** One orbit value drives rotateY +38 to -26deg and moves the perspective origin 30% to 64%, perspective 1500. All parts share one landing time (.52 of the drop) and one fall window (.3). Height is faked with 2D offsets and a blurred black silhouette that tightens with the fall. Fall curve bezier(.5,.05,.6,1).
- **Timing (30 fps):** 140f. Frame f0-14, page lights f8-30, orbit f0-128 on bezier(.42,.05,.32,1). All parts start falling about f34 and touch down together about f66. Frame dims f96-130, background dims f100-136.
- **Use for:** One grand entrance of a single screen in a dark neon film.
- **Combine with:** `glow-orb-ambient` (quiet dark opening before the frame); `theme-sweep-toggle` (bring the page back to a light look)
- **Choose it instead of:** neon-frame-forerun: steadier view, parts land in order. graze-face-tour: camera passes and parts land one after another. Use this when the whole page must arrive at once.
- **Needs:** _fixtures/Polish, Brand. CSS 3D approximation, no three.js.
- **Watch out:** Any stagger makes it read as a tour. Centre the fall inside the camera swing. It is not a true orbit, so extreme angles flatten the glow.

### `page-waterfall-wall`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/page-waterfall-wall.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/page-waterfall-wall.mp4) · [code 1](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/page-waterfall-wall/PageWaterfallWall.tsx) · [code 2](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/page-waterfall-wall/VerticalTicker.tsx) · Calm: use as it is

- **What you see:** A dark, backward-leaning wall of white page cards in three columns, fading out at top and bottom. The middle column moves down while the outer two move up. This continues without an end while the view pushes in slowly. No entrance or exit of its own.
- **How it works:** Wall: perspective(1000px) rotateX(20deg), three 420px columns, gap 26. Each column holds its items twice and moves translateY 0 to -50% (or the reverse) by a modulo of time, so it loops without a seam. Middle column runs the other way. Outer CSS zoom 1.2, grown by a linear 1 to 1.06 push, keeps text sharp. Gradient fades hide the edges.
- **Timing (30 fps):** 150f used. Column loops of 12, 9 and 14 seconds, linear. The push is linear over the whole composition and does not loop; only the wall does.
- **Use for:** Shows breadth: many templates, pages or customers. Good behind a headline or in a montage.
- **Combine with:** `bento-light-up` (light a wall first, then let content flow); `spotlight-hero-card` (stop the flow on one card)
- **Choose it instead of:** deck-deal-flyin fills a grid once; carousel-3d presents items one at a time. Use this when nobody needs to read a single item.
- **Needs:** _fixtures/Polish; local VerticalTicker.tsx; page card screenshots via staticFile.
- **Watch out:** Equal speeds look like one picture. Use margin-bottom, not flex gap, or the loop jumps by half a gap. Each column must be taller than the view, with no repeated image across columns.

### `product-card-progressive-assemble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/product-card-progressive-assemble.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/product-card-progressive-assemble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/product-card-progressive-assemble/ProductCardProgressiveAssemble.tsx) · Calm: use as it is

- **What you see:** A white card full of grey placeholder bars. A blue AUTOFILL frame jumps to the image area and the picture appears, then to the title, the tags and the price, each filling as it arrives. The &#36;449 price is struck out and a blue 'Free' springs in, copy gets marker highlights, colour chips pop and the button fills.
- **How it works:** One focus frame interpolates position and size between field boxes. Large fields rise 10-26px and unblur from 6px; small ones spring from scale .4 (damping 13, stiffness 260). Skeleton bars fade as fields land. Old price scales to .46, greys and is struck; the new price, here the word Free, springs 1.18 to 1 (damping 14, stiffness 240). Card creeps 1 to 1.035.
- **Timing (30 fps):** 172f. Card enters 14f. Frame arrives f8, 20, 30, 42, 76, 96, 114, 6f per jump; fields land 2f later over 14f, 3f apart within a group. Price change f62-68, tag f69, highlights f86 and f90 (6f each), button f116-128. Hold 40f.
- **Use for:** AI autofill, product listings, structured extraction, price change or offer.
- **Combine with:** `cloner-depth-echo` (multiply the finished card into many); `contact-shadow-lift` (lift the finished card as the choice)
- **Choose it instead of:** assemble-then-type-flyin throws parts in from all sides. Use this when the card should look filled in by a system.
- **Needs:** _fixtures/Polish, Look (springAt), Brand.
- **Watch out:** Field boxes are fixed coordinates: new copy needs new boxes or the frame misses. Leave about 18f to read the old price before striking it. Equal gaps feel mechanical.

### `radial-wave`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/radial-wave.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/radial-wave.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/radial-wave/RadialWave.tsx) · Adapt: tone it down first

- **What you see:** Black frame, one blue dot in the centre; rings of dots switch on outward until a 17 by 9 grid fills the frame and stays lit. Then the corner dots turn pale cyan and swell. That brighter pulse runs back from the edges to the centre.
- **How it works:** 17x9 dots of 10px in a 480x270 design space. Each stores its distance from the centre, 0 to 1. Wave 1 starts at dist*.35, lasts .18 of the shot, outCubic; scale = w*(1+.5*sin(w*pi)). Wave 2 starts at .62+(1-dist)*.25, lasts .15, a sine pulse adding .8 scale; above .3 the dot switches to #b9f2ff with a glow. Base #6c8cff on near black.
- **Timing (30 fps):** 114f. First wave reaches the corners at 53% (about f60), 21f per dot. Rest until 62% (f71), then the return pulse, 17f per dot. The centre dot is still lit on the last frame.
- **Use for:** System powering on, network coverage, or a bed before a logo or headline.
- **Combine with:** `unit-dot-swarm-regroup` (the dots can then form a chart or shape); `value-stagger-gradient` (wave idea carried into bars)
- **Choose it instead of:** value-stagger-gradient is a row of bars; unit-dot-swarm-regroup moves the dots. Here nothing travels, dots only light by distance.
- **Needs:** _fixtures/Motion only.
- **Watch out:** The last frame is not at rest: start wave 2 earlier for a clean end or loop. If you move the source, recompute the maximum distance or some dots never light.
- **Recipe, code and clip disagree:** The card says unlit dots show at .25 opacity. In the code their scale is 0 until the wave arrives, so they are invisible.

### `research-card-stack-scroll`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/research-card-stack-scroll.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/research-card-stack-scroll.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/research-card-stack-scroll/ResearchCardStackScroll.tsx) · Adapt: tone it down first

- **What you see:** Pale ruled background; black paper cards drop onto the centre at a steady beat. Each new one covers the last, shows its title, then authors and summary lines, while older cards sink down and right, blurring. Thirteen cards pass at this pace and the shot ends mid-flow, with no clean final hold.
- **How it works:** Local time e=f-12i. Entry: y -40 to 0, scale .94 to 1, outCubic. Landing: y scale .97 for 1.6f. Then the card drifts 30px down and 9px right per beat; depth=drift/90 gives blur up to 4px and brightness down to .75, then opacity fades out. Only the current card shows its body. Background lines move at the pile's speed.
- **Timing (30 fps):** 144f. One card every 12f, 6f entry that starts 6f early, 1.6f squash. Older cards fade from 3.2 beats and are gone at 4.8. Constant pace, no ease at the end.
- **Use for:** Shows volume read or processed: research, search, document handling.
- **Combine with:** `doc-park-left-pill-deal` (after the volume, show the findings); `hit-counter` (put a number on what was read)
- **Choose it instead of:** list-stack-press keeps all cards readable and counts them; card-stack opens the pile. Use this for continuous throughput.
- **Needs:** _fixtures/Motion only.
- **Watch out:** No still ending: every landed card keeps drifting and blurring, even with fewer cards. For a hold, clamp the frame value after the last landing. Length is fixed at 144 in the code; change F as well.
- **Recipe, code and clip disagree:** Card says 11 cards or fewer give a clean still ending. In the code drift never stops, and after the last card's beat no card shows its body text.

### `row-embed`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/row-embed.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/row-embed.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/row-embed/RowEmbed.tsx) · Calm: use as it is

- **What you see:** A light project page with an empty table. As the view moves slowly down, a table row appears in the air, tilted back and slightly large, then falls into its slot and flattens; the next row follows. Five rows land, faster and faster, each with a brief thin accent line at its lower edge.
- **How it works:** Row = crop of the real page screenshot. transform: perspective(900px) translateY(-120*air) rotateX(16deg*air) scale(1.06 to .995), then back to 1. Curve bezier(.5,0,.8,.75) keeps speed at impact; vertical blur up to 3.2px. A page-coloured patch with a dashed slot hides the row until landing. A 2px accent seam opens from the centre. Camera cy 500 to 740, zoom 1.12 to 1.25.
- **Timing (30 fps):** 68f. Rows start f12,22,31,39,46, 12f fall each, last lands f58. Bounce 4f. Seam opens in 5f, gone by 8f after landing. Patch disappears in 2f. Camera moves through the whole shot.
- **Use for:** Detail pages and tables filling with data while the camera moves past.
- **Combine with:** `list-stack-press` (list first, then the detail page fills); `cursor-flyover` (then guide the eye through the filled page)
- **Choose it instead of:** list-reveal grows rows in place; list-stack-press brings cards from below. Use this when rows must look built into an existing page.
- **Needs:** _fixtures/PageCam2D, Polish; _textures/live-layout.json; full page screenshot.
- **Watch out:** Without a patch in the exact page colour the row in the screenshot shows early as a double. Keep the seam on the bottom edge and inside rounded corners.

### `value-stagger-gradient`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/value-stagger-gradient.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/value-stagger-gradient.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/value-stagger-gradient/ValueStaggerGradient.tsx) · Adapt: tone it down first

- **What you see:** On a dark stage sixteen glowing bars rise from left to right, tall and blue at the start, short and violet at the end; the first ones travel and blur more. A line of code names the setting. The code line changes, then a pulse starts at the middle bars and spreads to both ends, weaker as it goes. The row then holds still.
- **How it works:** The index sets the value as well as the delay: height 92 to 32px, hue 200 to 320, travel 46 to 14px, blur 8 to 2px across 16 bars, one progress per bar. Second beat: distance from centre sets delay (*.13) and pulse size (42% in the middle, 6% at the ends), a sine on height and brightness. Drawn at 480x270, multiply px by 4.
- **Timing (30 fps):** 150f. Bars start at 6% of the shot, 3f apart, 33f each, outCubic, done at 58%. Code line swaps at 52%. Pulse 56-74% at the centre, 69-87% at the ends. About 20f still at the end.
- **Use for:** Data, audio or analytics mood shots; a bar-chart style entrance.
- **Combine with:** `radial-wave` (the same centre-out wave on a grid); `voice-waveform-live` (bars become a live voice signal)
- **Choose it instead of:** radial-wave lights a dot grid; voice-waveform-live is a voice signal; axis-rescale-shock is a chart event. This is a decorative ramp of bars.
- **Needs:** _fixtures/Motion, Polish.
- **Watch out:** Replace the on-screen code caption in real films. More bars or longer stagger runs into the pulse at 56%: move it later. Bar positions are set by hand for 16.

### `bento-light-up`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/wall-reveal-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bento-light-up.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/wall-reveal-moves/BentoLightUp.tsx) · card `wall-reveal-moves` · Calm: use as it is

- **What you see:** A dark wall of six cards, two rows with mixed widths, waits almost unlit under a headline. An amber streak runs round the first card's border and its content brightens and lifts slightly; then the next card, at an even beat, until all six are lit. The view pushes in slightly and stops.
- **How it works:** Unlit card: opacity .18, y 20px. Border: SVG rect with normalised path length; a bright comet about 22% long leads and leaves a 1.5px line. Content pops with bezier(.3,1.4,.5,1). Border then fades to 40%. Whole wall scales 1 to 1.04, bezier(.33,0,.2,1).
- **Timing (30 fps):** 150f. Hold 20f, then one card every 12f (f20 to f80). Border 8f ease-out; content starts 6f after it, 8f long. Border fades from +12f to +26f. Push f96-121, then about 29f still.
- **Use for:** Calm, formal feature overview on a dark brand film; all features in one place.
- **Combine with:** `spotlight-hero-card` (after all are lit, focus on one); `list-reveal` (same dark tone for the detail list)
- **Choose it instead of:** deck-deal-flyin pours cards in; wireframe-draw-on draws the interface. This one keeps everything in place and only turns it on.
- **Needs:** _fixtures/Fixtures (Card), Brand, Polish.
- **Watch out:** Start the border before the content, or the card just flashes on. Needs a dark ground: 18% opacity on light looks broken. Do not add sliding entrances. Use once per film.

### `wireframe-draw-on`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/wall-reveal-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/wireframe-draw-on.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/wall-reveal-moves/WireframeDrawOn.tsx) · card `wall-reveal-moves` · Calm: use as it is

- **What you see:** A pale blueprint sheet with a dot grid. Thin blue-grey lines draw a dashboard group by group: sidebar, top bar, six cards, a line chart. After a short pause a glowing amber vertical line sweeps left to right, and behind it the drawing turns into the real, finished interface with a fading warm glow.
- **How it works:** SVG lines with pathLength 1 and dash offset 1 to 0, colour #6c7894. The real UI sits on top with clip-path inset(0 right 0 0); the same scan value moves the 4px glowing line and the clip edge. Curves: lines bezier(.4,0,.3,1), scan bezier(.55,0,.25,1). A warm fade trails about 260px behind the line.
- **Timing (30 fps):** 150f. Grid in f0-18. Lines: sidebar f20, top bar f30, cards from f40 every 3f, charts f52-69; 30f each. Outlines done about f85, last chart details about f99. Scan f88-118; line fades in f86-92, out f112-120. About 30f still.
- **Use for:** From design to product, or first full view of an interface with an engineering feel.
- **Combine with:** `cursor-flyover` (tour the interface once it is real); `bento-light-up` (alternative wall reveal; use only one per film)
- **Choose it instead of:** draw-svg-trace draws one object with a pen tip; this draws a whole screen and swaps it by a scan. bento-light-up has no drawing.
- **Needs:** _fixtures/Fixtures (FakeDashboard), Brand (MARK_PATHS), Polish.
- **Watch out:** Lines must match the real layout to the pixel or things jump as the scan passes; re-measure when text or logo changes. Drive line and clip from one value.
- **Recipe, code and clip disagree:** Card says all lines finish at f82 with a 6f pause before the scan. In the code small chart details still draw until about f99, during the slow start of the scan.
