# Video ShotCraft styles: Camera

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Camera (13 styles)

### `basic-3d-scene`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/basic-3d-scene.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/basic-3d-scene.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/basic-3d-scene/Basic3DScene.tsx) · Calm: use as it is

- **What you see:** A dark card says Frame. with a big faint 01. The camera swings away with motion blur and lines up with a second card, Craft., then rolls to a third, Ship. Titles rise from a mask on arrival. Finally it pulls back to show all three cards hanging at different angles, with the serif line Craft the shot. below.
- **How it works:** Cards have fixed 3D poses; the camera applies the inverse pose: scale(1/s) rotateZ rotateY rotateX translate3d, all negated. Poses: ry -38 card 2, rz 90 card 3, overview s 2.7. Perspective 2600, cards 1240x700. Flights add a 30% sine pull-back (not the last one) and time-sampled motion blur (.5f shutter, up to 8 copies). Unfocused cards blur 7px, fade to .22; 70 dust motes.
- **Timing (30 fps):** 225f. Flights f36-64, 96-128, 158-190 on bezier(.62,0,.16,1). Stops of 30 to 36f with a 1.5% creep. Titles start 8f before arrival. Overview copy fades from f176, text from f184; last push f196-225.
- **Use for:** Three chapters, steps or benefits, then a summary frame that shows them as one system.
- **Combine with:** `title-demote-to-label` (chapter title becomes the next scene label); `blur-slide` (calm closing line on the overview)
- **Choose it instead of:** terminal-3d flies between typing windows with a sideways look; cursor-flyover stays on one flat page. Choose this for title cards with an overview ending.
- **Needs:** _fixtures Polish, Look, Brand (serif font for the last line)
- **Watch out:** Camera transforms must be the exact inverse in reverse order, or cards land crooked. Draw cards at native size so text stays sharp.

### `crash-zoom-punch`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/crash-zoom-punch.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/crash-zoom-punch.mp4) · [code 1](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/crash-zoom-punch/CrashZoomReal.tsx) · [code 2](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/crash-zoom-punch/CrashImpactReal.tsx) · Loud: only on request

- **What you see:** A slightly tilted browser window stands on a dark, orange-lit stage; orange brackets close round one card. The camera dives into that card in an instant, its neighbours go dark, and the card moves left. A label, a big figure (-41%) and two short lines rise in the free space on the right, then it holds.
- **How it works:** Interpolates zoom (log scale) and the target's screen position. Elastic: 4% wind-up, push to 2.48, damped cosine rebound to 2.34, tilt 12.5 to 0, then card centre moves to x 640. Impact: .77 to 2.35, dead stop: 1f lime flash outside the card, then near black, shake 14px*exp(-t/1.8), two shock rings, readouts. Stacked sub-frame blur, shutter .55.
- **Timing (30 fps):** Elastic 132f: brackets f14-30, wind-up f34-40, side shift f56-78, 1.5% push from f96. Impact 126f: finder hops f4, 10, 20, locks f28-36, wind-up f32-40, shake f46-54, card scan f52-68. Both push f40-46 on (.7,0,.84,0).
- **Use for:** One hard accent: jumping from a full page to the feature that matters.
- **Combine with:** `reticle-lock-on` (marks the target before the push); `split-text-stagger` (headline beside the landed card)
- **Choose it instead of:** drone-dive-landing is a longer 3D dive with a soft landing; jump-cut-punch-in has no travel. Use this for a sudden punch on a beat.
- **Needs:** _textures/live-layout.json plus page screenshots; _fixtures Polish, Look
- **Watch out:** Low-resolution screenshots go soft at 2.3x: capture at high resolution. For a calm film use about 20f and no rebound.
- **Recipe, code and clip disagree:** One official id covers two demo files (elastic and impact). The preview shows the elastic one.

### `cursor-flyover`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/cursor-flyover.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/cursor-flyover.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/cursor-flyover/CursorFlyover.tsx) · Calm: use as it is

- **What you see:** A light dashboard with four modules fades in; the cursor sits in the middle, then heads off as the camera begins to move in. It visits four modules, clicks each, the module reacts, then the camera pulls back to the whole board.
- **How it works:** 2400x1500 page moved by 2D scale and translate: overview .66, stops 1.3. Cursor and camera run on separate curves; each click triggers a reaction 1-2f later (bars: spring damping 15, stiffness 190, 1.4f apart). Cursor and ripple are drawn in screen space, always 40px, on a slight arc. SpeedBlur (.09, max 8) on the page; legs 2-4 pull back 8% mid-travel.
- **Timing (30 fps):** 240f. Intro 22f, scale .62 to .66. Four legs of 44f from f22: cursor 16f on swift, camera 2f later for 20f on bezier(.55,0,.18,1), click at leg+22, reactions about 16f. Pull-back f198-222, then 1% push.
- **Use for:** Dashboard or app tour that shows several features without cutting.
- **Combine with:** `theme-sweep-toggle` (a last click changes the whole theme); `ui-strip-away-outro` (the tour ends on a final button)
- **Choose it instead of:** basic-3d-scene uses separate 3D cards; slide-spotlight-pan guides by light. Choose this when the cursor should lead and the UI must respond.
- **Needs:** _fixtures Polish, Look, Brand; UI built in code
- **Watch out:** If camera and cursor share one start and curve they feel glued: keep the 2f offset. Every click needs a visible result.
- **Recipe, code and clip disagree:** The code header calls the camera curve smooth; the code uses bezier(.55,0,.18,1).

### `multiplane`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/depth-layer-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/multiplane.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/depth-layer-moves/MultiplaneReal.tsx) · card `depth-layer-moves` · Calm: use as it is

- **What you see:** On warm sand, a row of white cards sits between a pale blurred page behind and big blurred pills in front. The title "Your page, in depth." rises word by word while the layers slide left at different speeds. The row stops, and one card lifts and gets an outline and a small label.
- **How it works:** One drive value moves the layers at different speeds: background x.35 (blur 5px, opacity .75), cards x.7 and sharp, front pills x1.4 (blur 7px, opacity .92, SpeedBlur max 10). The title does not move. Cards 440px wide, 500px apart; cards travel 1020px so card 4 stops at x 960, then lifts 14px and scales to 1.035.
- **Timing (30 fps):** 165f. Drive f6-136 on bezier(.45,0,.18,1), then 4px drift. Small heading f4, title f8, subtitle f26. Hero lift f122-144 on out, ring and tag f128-144 on snappy.
- **Use for:** Calm depth for screenshots or integrations; ends on one chosen feature.
- **Combine with:** `spotlight-hero-card` (keeps attention on the landed card); `blur-slide` (matching soft headline)
- **Choose it instead of:** steep-tilt-glide moves along a steep 3D page; carousel-3d is the ring version. This stays flat and is the calmest way to add depth.
- **Needs:** _textures/live-layout.json and page screenshots; _fixtures Polish, Look, Brand
- **Watch out:** All layers must use the same drive value or they slip. Keep front pieces few and away from the text.

### `graze-face-tour`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/graze-face-tour.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/graze-face-tour.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/graze-face-tour/GrazeFaceTour.tsx) · Adapt: tone it down first

- **What you see:** An extreme low close-up over a pale sidebar whose labels float above the surface, only the middle in focus. It fades into the same kind of view of a navigation area with "Home", then of a task list. In each one the floating text settles onto the surface.
- **How it works:** Three oversized UI planes, perspective 1050, origin 50% 46%, tilts rx/ry/rz 12/30/-6, 20/-20/6, 14/28/-5. Camera translates and rolls 2 degrees per segment. Each text block starts 130 to 180px high as a 2D shift (-.34h, -.78h); a blackened, blurred copy is its shadow and shrinks with height. A second render, blurred 15px, is masked outside a moving focus ellipse.
- **Timing (30 fps):** 150f, three segments of 50f. The next scene fades in over the last 7f of each. Blocks land at 20 to 90% of a segment, in overlapping 17f falls. Camera eases only at the very start and end. Focus moves over 10f around each cut.
- **Use for:** Showing off interface detail and texture before the full product is revealed.
- **Combine with:** `tilt-reveal` (detail first, then the full page stands up); `crane-rise-reveal` (close detail opens into the whole)
- **Choose it instead of:** steep-tilt-glide is one long pass over one page at a fixed angle; this is three close-ups with shallow focus.
- **Needs:** _fixtures Polish, Brand; UI built in code
- **Watch out:** Without the shadow the floating text reads as a plain slide. The scene is rendered twice, so it is heavy to render.
- **Recipe, code and clip disagree:** The card describes a real 3D lift along the surface normal; the code fakes it with a 2D shift and a shadow copy. The card asks for crossfades of 8f or more; the code uses 7f.

### `tilt-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/overhead-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/tilt-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/overhead-camera-moves/TiltReveal.tsx) · card `overhead-camera-moves` · Calm: use as it is

- **What you see:** In the dark, a blue glow and a thin bright line; below it a dashboard lies almost flat, only a squashed strip with 12,480 readable. It then starts to stand up toward the viewer. It ends upright, chart line drawing and rows appearing, with a small overshoot.
- **How it works:** Page hinged at its lower edge: rotateX 86 to -2.2 to 0 degrees. One progress value also drives scale 2.5 to .84, hinge y 600 to 976, eye height and perspective 700 to 1500. Page is laid out at the target size with CSS zoom, then an equal rotateX plus scaleY, with vertical blur only while flat. One sheen passes f32-62. SpeedBlur; corner radius 26.
- **Timing (30 fps):** 120f. Creep 3 degrees f0-20, lift f20-60 on swift (.4,0,.2,1), settle f60-70. Chart draws f38-82, number tiles rise at f42, 46, 50 for 22f each, dot f80. End push 1.8% f70-120.
- **Use for:** First full reveal of a dashboard, website or app.
- **Combine with:** `graze-face-tour` (close details lead into the reveal); `cursor-flyover` (then tour the page)
- **Choose it instead of:** overhead-tabletop-drop picks one of several flat pages. Use this for one page standing up.
- **Needs:** _fixtures Look, Polish, Brand
- **Watch out:** Content must be drawn at good resolution because it starts at 2.5x. Keep the eye point above the flat page, or its back shows and text is upside down. Keep the overshoot at 3 degrees or less.
- **Recipe, code and clip disagree:** Description says -80 degrees and one 43-frame ease-out; code uses 86 degrees, a 20f creep, a 40f in-out lift and a 10f settle.

### `overhead-tabletop-drop`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/overhead-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/overhead-tabletop-drop.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/overhead-camera-moves/OverheadTabletopDrop.tsx) · card `overhead-camera-moves` · Calm: use as it is

- **What you see:** Pale page mock-ups lie on a dark table under overhead lamps. The camera slides along, pauses on the home page while the others go dark, then drops until that page fills the screen. A gold block slides into its storyboard panel.
- **How it works:** rotateX locked at 62 while translateX pans 760 to -360. Then rotateX 62 to -1.6 to .5 to 0, scale 1 to 2.04 to 2 (tiny pull-back first) and translateX to 0 run together. Cards are laid out at 2x and shrunk .5 so the landing is native resolution. Chosen card lifts 16px and its lamp brightens while the side lamps drop to 35%.
- **Timing (30 fps):** 140f. Pan f0-50, choose f44-60, drop f58-86 on bezier(.36,0,.12,1), scale on (.45,-.18,.12,1), settle f86-94, block f98-118, 1.2% push to the end.
- **Use for:** Choosing one template, page or product out of several.
- **Combine with:** `page-waterfall-wall` (many pages first, then the chosen one); `cursor-flyover` (tour the page after landing)
- **Choose it instead of:** tilt-reveal has a single page; drone-dive-landing ends on a card inside a page. This one selects from a row.
- **Needs:** _fixtures Look, Polish, Brand; serif font stack
- **Watch out:** Do not change the angle during the pan, or the table stops feeling solid. Lay out at landing size to avoid soft text.
- **Recipe, code and clip disagree:** Card and code comments say a pull-back of about 5% before the drop. The curve in the code gives only about 2%.

### `exploded-view`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/space-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/exploded-view.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/space-camera-moves/ExplodedView.tsx) · card `space-camera-moves` · Adapt: tone it down first

- **What you see:** A light app page lies tilted in space. Its sidebar, top bar, numbers, chart and AI panel lift apart into floating layers, and thin lines lead to name labels on both sides. The layers hang while the view turns slightly, the labels go, everything drops back into one page, and the title "Built in layers." rises at the top left.
- **How it works:** Five UI layers rise in z to 150, 270, 400, 520 and 640px, spring damping 15, stiffness 120. Camera: rotateX 54 to 50, rotateZ -34 to -22, scale .56 to .47 while tall, times a 4% push; perspective 2400. Each layer has a thickness slab and a shadow on the base. A project() helper uses the same matrix to anchor numbered labels.
- **Timing (30 fps):** 170f. Dip f18, explode from f24, 5f apart; orbit f30-104; labels f52-94, gone by f120; reassemble from f108 in reverse, 3f apart, 14f each, closed at f134 with an 8px thud; sheen f138-162; camera right f132-162, title from f140.
- **Use for:** Explaining what a product is made of, or its feature layers.
- **Combine with:** `sheen-sweep` (one light pass once the page is whole); `tilt-reveal` (page stands up before or after)
- **Choose it instead of:** diagram-cascade explains with a diagram; bullet-time-freeze-orbit keeps the UI whole. Choose this to separate a UI into parts.
- **Needs:** _fixtures Look, Polish, Brand; UI layers built separately
- **Watch out:** A flat screenshot cannot be exploded: cut each layer separately. The page goes blank around f19-25 because the 6px dip pushes the layers below the opaque base plate: lower the base too, or keep the dip under 2px.

### `drone-dive-landing`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/space-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/drone-dive-landing.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/space-camera-moves/DroneDiveLanding.tsx) · card `space-camera-moves` · Adapt: tone it down first

- **What you see:** A dashboard floats almost edge-on above its own shadow and drifts up slightly. The camera then swoops: the page swings up to face us and grows until its upper left part, the sidebar and the main chart card, fills the frame. It lands softly, the surroundings dim a little, and it rests.
- **How it works:** One progress value drives rotateX 72 to 0, scale .42 to 1.35 and translate round the hero card centre, perspective 1400. Ease-in cubic covers 82% of the way, ease-out quint the last 18%. A 2.5% reverse lift comes first. Page starts 150px above a dotted floor; its shadow fades as it lands. Page is laid out at 1.35x to stay sharp. CameraMotionBlur 220 degrees.
- **Timing (30 fps):** 105f. Pre-lift f4-24, dive f24-49, landing f49-69, focus effect from f63 for 22f; rest after landing for 36f.
- **Use for:** From the big picture to one key number or card.
- **Combine with:** `spotlight-hero-card` (holds focus after the landing); `hit-counter` (number counts once the camera is still)
- **Choose it instead of:** crash-zoom-punch is six frames; this takes 45f, is 3D and lands softly. overhead-tabletop-drop lands on a full page.
- **Needs:** @remotion/motion-blur; _fixtures Fixtures (FakeDashboard), Polish
- **Watch out:** Speed drops by more than half at f49, where the eases join. The card wants this as an air-cushion feel, but it can show as a jerk. Motion blur draws the scene 12 times per frame: keep background and grain outside it.
- **Recipe, code and clip disagree:** The card calls it a near-vertical overhead view; rotateX 72 is almost edge-on. It lands centred on the top-left card, about 707x613px on screen, so neighbouring cards stay visible.

### `steep-tilt-glide`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/steep-tilt-glide.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/steep-tilt-glide.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/steep-tilt-glide/SteepTiltGlide.tsx) · Adapt: tone it down first

- **What you see:** A very long app panel stands at a steep angle, like a wall seen from the side. It slides past a fixed camera, first dark then bright, with light trails, while text that hovers over it settles onto the surface and a purple glow grows.
- **How it works:** Fixed camera: perspective 1100, origin 30% 58%, rotateY -60, rotateZ -2, scale .62. Only the panel's local x moves, 60 to -4100. Three trailing copies at 1.6, 3.2 and 4.8f earlier, opacity tied to speed (max .3, .2, .11). Panel is 6200x2400. Text floats 230-280px up with a blurred shadow copy, then drops flat. Dark fog covers the far left side.
- **Timing (30 fps):** 120f. Glide over the full length on bezier(.3,.12,.72,.9), never fully stopping. Dark cover .7 to .4 to 0 at f0, 18, 44. Text items drop one by one within f4-100, about 31f each on (.5,.05,.6,1); glow f14-70.
- **Use for:** Showing a wide product, long timeline or many features in one pass.
- **Combine with:** `graze-face-tour` (same low angle, closer details); `tilt-reveal` (ends with the page facing the viewer)
- **Choose it instead of:** graze-face-tour has three angles and shallow focus; multiplane is flat. Choose this for one unbroken side glide.
- **Needs:** _fixtures Polish, Brand
- **Watch out:** Never animate the angle: only the slide should move. Lower the trail opacity if text looks doubled.
- **Recipe, code and clip disagree:** Code comments are old: they give perspective 1150, origin 24% 62%, rotateY -38 and slide 140 to -2680. The real values are 1100, 30% 58%, -60 and 60 to -4100.

### `bullet-time-freeze-orbit`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/tension-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bullet-time-freeze-orbit.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/tension-camera-moves/BulletTimeFreezeOrbit.tsx) · card `tension-camera-moves` · Adapt: tone it down first

- **What you see:** A dark blue panel floats over a lit floor; bars grow day by day with small sparks while a large counter rolls past 175,000 and slows. Everything then freezes, the camera swings to the side and back, and time restarts to finish the bars.
- **How it works:** Two clocks: a content clock whose speed ramps to 0 and back, and the real clock for the camera. rotateY to -52 plus 3 drift, rotateX -3 to -9, dolly 160px, perspective 1800. Bars, sparks and odometer read the content clock, so spark trails freeze too. Sparks have real z depth for parallax. Value labels pop on spring 200/15.
- **Timing (30 fps):** 170f. Content slows f40-48, frozen f48-100, speeds up f100-108. Orbit out f46-72 on smooth, drift f72-84, back f84-106 on swift. Light cools from f40. Bars start 5 content-frames apart and grow for 40.
- **Use for:** Holding suspense just before a result or record number.
- **Combine with:** `hit-counter` (final number lands after time restarts); `freeze-annotate` (adds a label while frozen)
- **Choose it instead of:** freeze-annotate stops time to explain; this stops time for drama and moves the camera. exploded-view splits the UI.
- **Needs:** _fixtures Polish, Look, Brand
- **Watch out:** Anything still using the real frame keeps moving and breaks the freeze: drive all content from one clock. Cut the sparks for a calmer look.
- **Recipe, code and clip disagree:** Description says 55 degrees; code reaches 52 and drifts 3 more, so 55 in total.

### `pull-back-isolation`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/tension-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/pull-back-isolation.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/tension-camera-moves/PullBackIsolation.tsx) · card `tension-camera-moves` · Calm: use as it is

- **What you see:** A white card with 99.9% and a green uptime bar fills a light frame; the camera eases back and more cards appear all round. The other cards then go dark by distance and the background turns dark, leaving the glowing card alone.
- **How it works:** Camera container scale 2.2 to .62. It is laid out at 2.2x with CSS zoom and only scaled down, so the close-up stays sharp. Eight sibling cards, ranked by distance, nearest first: each fades to 0 with brightness down to .3, blur up to 5px and scale .97. The background darkens and a rim glow grows on the hero card.
- **Timing (30 fps):** 150f. Pull-back f0-110 on ease-out cubic; siblings start at f30, 8f apart, 16f each, last gone at f102; background f60-110 and glow f60-100 on in-out quad; still for the last 40f.
- **Use for:** Making one metric, plan or promise stand alone.
- **Combine with:** `spotlight-hero-card` (another way to keep one card lit); `grain-dissolve` (dark field leads into the logo)
- **Choose it instead of:** crane-rise-reveal opens up to show more; this opens up and then removes everything else.
- **Needs:** _fixtures Fixtures (Card), Polish
- **Watch out:** The hero shrinks to .62, so its number must be large. If all cards fade together the distance effect is lost.

### `terminal-3d`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/terminal-3d.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/terminal-3d.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/terminal-3d/Terminal3D.tsx) · Adapt: tone it down first

- **What you see:** Three terminal windows hang at different angles over a dark, lit floor. The camera stops at one, a command types itself and result lines slide in; then it pulls back and flies to the next, until all three are done.
- **How it works:** Windows 1180x620 at x -1500, 0, 1520 with rotateY 24, -14, 28; perspective 1800. The camera looks from 9, -8, 10 degrees to the side and -4 of tilt. Flights add a sine pull-back of 1250-1310px so all three show. The floor grid is SVG lines projected with the same camera maths. Windows out of focus blur up to 3px. SpeedBlur 0.14, max 10.
- **Timing (30 fps):** 246f. Opening push f0-24. Typing starts f8, 94, 184; flights f62-92 and f152-182 on swift; result lines 6f each, 4f apart; spinners turn to ticks after 6f; final READY line pops 14f with overshoot; last 2% push from f222.
- **Use for:** Developer tools: install, run, ship in three commands.
- **Combine with:** `type-and-filter` (typed command carries on into the UI); `brace-expand` (code-style title before or after)
- **Choose it instead of:** basic-3d-scene faces each card straight on and ends in an overview; this keeps a side angle and types live.
- **Needs:** _fixtures Polish, Look; monospace font
- **Watch out:** Typing while the camera flies cannot be read: start after arrival. Keep commands short.
- **Recipe, code and clip disagree:** The comments say 1240x700 windows, 46px commands, 34px output and 820px pull-back. The code uses 1180x620, 52px, 38px and 1250px.
