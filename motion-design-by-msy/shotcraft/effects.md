# Video ShotCraft styles: Light & Emphasis

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Light & Emphasis (23 styles)

### `assemble-then-type-flyin`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/assemble-then-type-flyin.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/assemble-then-type-flyin.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/assemble-then-type-flyin/AssembleThenTypeFlyin.tsx) · Adapt: tone it down first

- **What you see:** Dark empty stage. Blank page parts fly in tilted and blurred: nav bar, picture card, colour wheels, buttons, stat boxes. Then letters tumble in one by one and snap into a big serif headline, followed by menu, buttons and captions. The button fills with gold and a line wipes the grey picture into colour. Holds, no exit.
- **How it works:** 10 shells: overshoot bezier(.34,1.45,.64,1), offsets 120-420px, +/-7deg, SpeedBlur .32 x speed, max 18px. Text: inline-block characters with perspective(900px) translate3d + rotateX/Y/Z from seeded sine (dx 260, dy 200, dz -200 to -760, up to 190deg) easing out with bezier(.16,1,.3,1); transform set to none on landing. Colour wipe is a clip-path inset; push scale 1.015.
- **Timing (30 fps):** 168f. Shells start 6-44f, 4-5f apart, 16f each, last lands 60f; text blocks start 58-114f, largest first, 16f per character, .35-1.6f stagger, last captions land about 132f. CTA 118-132f, wipe 124-146f, 1.5% push 120-168f.
- **Use for:** Hero opener for a website, design tool or no-code product: the page builds itself.
- **Combine with:** `scanline-annotate-focus` (Page is built, then analysed); `cursor-flyover` (Move into using the finished page)
- **Choose it instead of:** scanline-assemble-flyin uses a scan line to explain the order. drift-assembly is letters only. Choose this for structure first, words second.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Page is hand-built JSX; serif and mono fonts.
- **Watch out:** Spaces collapse in inline-block spans: use a non-breaking space. Start frames are hand-set, so recheck that longer copy still lands in time. For a clear pause between stages, move the text start later than the code does.
- **Recipe, code and clip disagree:** The comment promises an 8f pause at 50-58f and all text landed by 128f. In code the last shell lands at 60f, after text starts at 58f, and the minimum stagger pushes late captions to about 132f.

### `aurora-bloom-bg-flip`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/aurora-bloom-bg-flip.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/aurora-bloom-bg-flip.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/aurora-bloom-bg-flip/AuroraBloomBgFlip.tsx) · Calm: use as it is

- **What you see:** A light grey frame with one short sentence. A soft purple and orange glow rises from the bottom. The first sentence blurs away, the whole background drops to near black in about a third of a second, the glow dims to an afterglow, and after an empty beat a new line blurs in, violet turning white.
- **How it works:** Four blobs (violet, magenta, orange, white edge) with blur(60px) in a 480x270 design space scaled up. Group rises translateY 32% to -6%, scale 1 to 1.25, outCubic. Flip mixes background rgb(236,236,236) to (10,10,18) with inOutQuad; group opacity to .4, scale -6%, white blob to 0. Words out: blur 0 to 8px, inQuad. Words in: outQuint, violet (124,92,255) to white.
- **Timing (30 fps):** 156f. In fractions of the clip: rise .04-.56, old words out from .40 (stagger .04, .10 each), flip .57-.64 (about 11f), new words from .70 (stagger .05, .11 each), white by .90. About .6s with no text between lines.
- **Use for:** Turning point in a brand film: before and after, old way and new way.
- **Combine with:** `glow-orb-ambient` (Continue in the dark with drifting light); `spotlight-sweep` (Reveal the product name in the dark scene)
- **Choose it instead of:** gradient-transition is a full gradient scene change. theme-sweep-toggle recolours a UI. white-flash-logo-simplify-cut goes to white. Choose this when the mood itself flips.
- **Needs:** demos/_fixtures: Motion, Polish, Brand
- **Watch out:** Keep the flip near .36s; at 1s it becomes a plain fade. Leave the text gap, do not cross-fade. Fade the white blob to 0 or grey fog stays. At 1920 wide, scale the 60px blur up 4 times. Compute colour per frame.

### `brand-frame-snap`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/brand-frame-snap.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/brand-frame-snap.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/brand-frame-snap/BrandFrameSnap.tsx) · Adapt: tone it down first

- **What you see:** A thick blue border grows around an empty light screen. A design-tool window rises into it with vertical blur and settles. The button gets a selection box, a cursor travels to the Design/Dev switch and clicks. At once the border turns orange, its label becomes Dev Mode and the side panel becomes code; orange measurements draw on. Holds.
- **How it works:** Frame is 4 solid bands growing 0-60px, not a CSS border. Window: spring damping 15, stiffness 115, y 660 to 0, rotateX 18 to 0, scale .88 to 1, speed blur. At frame 84 band colour, labels, layout and toggle switch in the same frame. 3f radial white flash and a thickness bounce exp(-.24t)*cos(.95t)*12px.
- **Timing (30 fps):** 140f. Border 0-18f, window from 10f, selection box 36-48f, cursor 56-80f, press 80f, hard switch 84f, flash 3f, measuring lines from 86f, 3f apart (9f each), then hold with a 2% push to 140f.
- **Use for:** Wrapper for screen recordings of a product with two modes or chapters.
- **Combine with:** `segmented-thumb-hero` (Close-up of the switch before the wide flip); `type-and-filter` (Real screen action inside the frame)
- **Choose it instead of:** theme-sweep-toggle and palette-theme-ripple recolour the interface with a moving edge. This recolours only the wrapper, instantly.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Hand-built window; replace with your recording.
- **Watch out:** Border, layout and label must change on the same frame. Bring the frame in before the window. At most 2 flips per film, with clearly different colours.
- **Recipe, code and clip disagree:** The comment says 32px labels and a cursor press of 0.9; the code uses 30px and 0.88. The flash is brightest at the edges, about 0.3 as strong in the centre.

### `reticle-lock-on`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/fui-hud-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/reticle-lock-on.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/fui-hud-moves/ReticleLockOn.tsx) · card `fui-hud-moves` · Adapt: tone it down first

- **What you see:** A dashboard, then four L-shaped corner marks rush in from off screen, close in on one card, squeeze slightly too tight and click into place. The card brightens for a moment, the rest darkens a little and a label pops above it. Holds.
- **How it works:** One rectangle drawn as 4 corners (arm 58px, stroke 5, white under-stroke). Position flies from +1100,+620px with Easing.out(cubic) and SpeedBlur. Size multiplier 2.2 to .94 (bezier .4,0,.2,1) to 1. On lock a 6px inward bite springs back; card overlay 0 to .55 to .28, the rest darkens 10%. Label scales with Easing.out(back 1.8). Camera 1 to 1.035.
- **Timing (30 fps):** 90f. Fly 14-24f, shrink 20-40f, settle to 46f (lock), bite 5f, label 48-58f, then 32f hold. The slow camera push runs through the whole clip, so the hold is not fully still.
- **Use for:** Point the viewer at one feature or number in a busy screen without freezing the video.
- **Combine with:** `basic-3d-scene` (Establish the screen, then point at it); `crash-zoom-punch` (Zoom into what was targeted)
- **Choose it instead of:** freeze-annotate stops the picture to annotate. brake-reticle-lock is for a moving data tape. scanline-annotate-focus labels many blocks in turn. Use this for one target.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Without the overshoot to .94 there is no click feeling. Card flash and lock must share the frame. More than 2 per film looks like a military template.

### `glow-orb-ambient`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/glow-flyline-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glow-orb-ambient.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/glow-flyline-moves/GlowOrbAmbient.tsx) · card `glow-flyline-moves` · Calm: use as it is

- **What you see:** A near-black scene where three huge soft colour glows wake up and drift slowly behind a frosted glass card in the middle. Their colour shows through the glass and the card edge lights up as a glow comes near. Text and an audio-like bar row appear on the card. The drift slows and stops.
- **How it works:** Three radial-gradient orbs, screen blend, no live blur. Path is two mixed sines per axis with unequal periods (96-150f). Glass card 1100x600: backdrop-filter blur(44px) saturate(1.5). Edge glow strength maps orb distance 240-760px to 1-0. Time itself eases to a stop with a sine so drift ends smoothly. Camera 1 to 1.03.
- **Timing (30 fps):** 170f. Orbs up 0-24f, card 8-34f bezier(.16,1,.3,1), bars from 36f at .36f stagger, drift slows 115-145f, last 25f fully still.
- **Use for:** Quiet dark background for a product name, quote or glass card in a premium film.
- **Combine with:** `spotlight-sweep` (Reveal a title in the same dark world); `flyline-arc` (Add an event once the mood is set)
- **Choose it instead of:** flyline-arc shows a link between two points. orb-flyline-relay joins both. aurora-bloom-bg-flip is a one-time mood turn. Use this when nothing needs to happen.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** No filter or opacity below 1 on parents of the glass, or the orbs vanish behind it. Give orbs different periods. Ease the drift to a stop, never clamp it.
- **Recipe, code and clip disagree:** Official text says nearby cards; the demo has one central glass card.

### `flyline-arc`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/glow-flyline-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/flyline-arc.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/glow-flyline-moves/FlylineArc.tsx) · card `glow-flyline-moves` · Calm: use as it is

- **What you see:** A dimmed dark dashboard. A bright dot shoots from one card to another along a curve, drawing a glowing line with a fading tail. The target card's outline pulses and a ring spreads, and a second line can carry on to the next card. Then all is still.
- **How it works:** Hand-written cubic bezier sampled in 100 segments, grown with Easing.out(cubic). Each segment's opacity falls with distance from the head (1 to .3), evening out after arrival. White 3.5px core with butt ends plus 7px and 18px indigo glow layers. Head r7, halo r40, only while growing; a small node stays at the end. Card outline pulses to 1, rests at .25. Dashboard dimmed to .65.
- **Timing (30 fps):** 140f. Line 1 f10-32, line 2 f46-68, starting where line 1 ended. Card pulses at f32 and f68: 6f up, 12f down, ring 14f. Tail evens out in 10f. All motion over by f86, last 54f still.
- **Use for:** Show data moving, an integration or two metrics being linked.
- **Combine with:** `glow-orb-ambient` (Dark mood bed beneath the lines); `integration-hub-map` (Expand from one link to many apps)
- **Choose it instead of:** orb-flyline-relay adds background lights that answer each landing. diagram-cascade builds a structure. bezier-source-converge-merge pulls many into one.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Rounded segment ends create a bead chain, so use butt. White lines vanish on light backgrounds without a dark underlay. Unmount the head on arrival.

### `orb-flyline-relay`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/glow-flyline-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/orb-flyline-relay.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/glow-flyline-moves/OrbFlylineRelay.tsx) · card `glow-flyline-moves` · Calm: use as it is

- **What you see:** Three round icon nodes (Brief, Storyboard, Ship) wait on a midnight background. A glowing line travels in an arc from the first to the second; as it lands the node lights up and a ring spreads. A second line does the same to the third. The lines fade, everything settles, and one sentence rises below, word by word.
- **How it works:** One constant per landing (LIT_B 48, LIT_C 82) drives node light, outline pulse, ring and orb surge. Surge: up in 5f, down in 15f, brightness x (1+1.6 surge), size +12%. Ring grows 1 to 2.3 x radius 120. Line dissolves 4f after arrival into dots. Nodes drift 22% as much as the orbs, for depth. Camera 1 to 1.04 with a slow sideways follow.
- **Timing (30 fps):** 165f. Nodes enter over 22f each, 4f apart. Lines f22-48 and f58-82, landings at 48f and 82f. Rings and surge over by f102, title words f92-131, orbs slow 110-140f, last 25f still.
- **Use for:** Three-step story: record, process, publish, or a chain of connected services.
- **Combine with:** `glow-orb-ambient` (Calm lead-in with the same lights); `logo-shrink-wordmark-lockup` (Resolve the last node into the logo)
- **Choose it instead of:** flyline-arc is lines only, over a dashboard. glow-orb-ambient is mood only. Choose this when three stations must feel connected.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** Background surge and landing must share one frame constant; 2f off and the link is lost. Freeze ambience last, events first.
- **Recipe, code and clip disagree:** Comments say the action ends by f98 and the title by f122; in the code the last ring ends at f102 and the title at about f131.

### `attention-bounce`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/icon-performance-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/attention-bounce.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/icon-performance-moves/AttentionBounce.tsx) · card `icon-performance-moves` · Adapt: tone it down first

- **What you see:** A large app icon in a Dock jumps four times, each higher, squashing on landing with ripples and small bits. Neighbour icons go out of focus and the camera leans in on the highest jump. After the last landing a badge pops and a New in Shotcraft panel springs open beside it.
- **How it works:** Projectile jumps at .35, .6, .85, 1.2 x icon height (icon 360px); airtime scales with the square root of height. Stretch up to .1 from speed. Squash at touchdown about .14, .19, .23, then .2*exp(-.38k)*cos(.72k) on the last. Scale from the bottom edge. Neighbours blur to 7px. Zoom adds .065 over 18f. Badge spring 11/260, panel spring 17/150.
- **Timing (30 fps):** 156f. Crouch f6-12, jumps start f12, 28, 48, 72 with airtimes 14, 18, 22, 26f and 2f contact between. Zoom f72-90. Last landing f98, badge f100, panel f106, rows from f114 at 3f stagger, then hold.
- **Use for:** Announce a new feature from an app icon, playful product tone.
- **Combine with:** `radial-ripple-phone-chips` (Icon opens into the phone app); `list-reveal` (List what is new after the panel opens)
- **Choose it instead of:** icon-flip-bloom is an ending flourish. letter-drop-physics is bouncing text. score-slam is heavy, not playful.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** Equal jumps read as a loading loop: raise each one. Without squash there is no weight. Check the top jump stays in frame after the zoom.
- **Recipe, code and clip disagree:** Code comments say the last landing squashes hardest. The numbers make the third landing the hardest (.23 against .2).

### `hit-counter`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/impact-feedback.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/hit-counter.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/impact-feedback/HitCounter.tsx) · card `impact-feedback` · Loud: only on request

- **What you see:** On a blue striped background three feature cards slam down one after another. At each hit everything freezes for an instant, a yellow slanted number such as -2 h floats up, and a corner combo counter jumps larger and more tilted. The saved time ends up in each card's footer.
- **How it works:** Motion reads a remapped time t = frame minus frozen frames, so background stripes freeze too. Only the white card flash and slot glow use real frames. Cards drop from y -460px over 10f, ease-in quad, squash 7%. Counter scale 1+(1.3/1.45/1.6 -1)*exp(-t/2.4), tilt -2/-4/-6deg, size 140/166/196px. Damage text scale 1.45 to 1, rising 150px, 88/104/124px.
- **Timing (30 fps):** 176f. Hits at 30, 58, 86 in animation time (28f apart), each frozen 2f, so real hits are 30, 60, 90. Numbers stay 4f then fade in 12f. Closing line from real f104, then hold.
- **Use for:** Playful feature run where each feature saves something; games, gaming tools, youthful brands.
- **Combine with:** `versus-slam` (Fight-style opening before the combo); `score-slam` (Final total as one heavy hit)
- **Choose it instead of:** score-slam is one heavy card. anime-impact is one negative-image punch. deck-deal-flyin deals cards calmly. Choose this for three counted hits.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** The 2f freeze must stop every moving layer, or it looks like dropped frames; only the flash and glow continue. Make each hit bigger than the last. Do not mix with another time-remap effect.

### `anime-impact`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/impact-feedback.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/anime-impact.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/impact-feedback/AnimeImpact.tsx) · card `impact-feedback` · Loud: only on request

- **What you see:** A light dashboard rests while one card gains an outline. The camera pulls back a touch, then rushes at that card while everything around it blurs. For three frames the picture turns into a black negative with white spikes from the edges and red and cyan fringes. Then the card is simply there, large and calm, with its neighbours greyed. It holds.
- **How it works:** Wind-up scale to .985, then ease-in cubic to 2.25 centred on the card, with up to 12 time samples for motion blur and a sharp centre copy. Impact frames: invert(1) grayscale(1) contrast(1.45), 34 wedges and 22 needles redrawn each frame, red/cyan copies +/-8px in screen blend. Shake 6*exp(-t/2.2)px.
- **Timing (30 fps):** 120f. Outline 6-20f, wind-up 22-28f, rush 28-34f, negative on frames 34, 35, 36, normal from 37f, shake dies in about 9f, dark edges ease back until 59f, then hold.
- **Use for:** The single biggest punch in a film, for games, sports or anime-styled brands.
- **Combine with:** `crash-zoom-punch` (Same rush without the negative frames); `jump-cut-punch-in` (Fast build-up before the hit)
- **Choose it instead of:** hit-counter is a series of smaller hits. misregistration-hit is the print-style version. kanada-perspective-snap is about the entrance itself.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard, Card), Polish
- **Watch out:** Keep it to 3f; at 4f viewers see the trick. Needs a hit sound on the same frame. Once per film. Full-screen inversion is a flash risk for sensitive viewers.

### `spotlight-sweep`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/light-play-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/spotlight-sweep.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/light-play-moves/SpotlightSweepReveal.tsx) · card `light-play-moves` · Calm: use as it is

- **What you see:** A dark stage with a wine-coloured curtain. A lamp flickers on and its light swings side to side like a pendulum, lighting parts of a big serif title that is nearly invisible otherwise. The swing dies in the centre, the circle opens and the whole title stays lit, ending on a small wordmark.
- **How it works:** Two copies of the text: one at opacity .07, one bright under a radial-gradient mask. Mask x = 960 + 600*sin(theta)*env, starting far left, period 50f over 2.25 periods; env eases to 0 so speed ends at 0. Spot dips 44px at centre. Ellipse radius 360 opens to 1080px. Light cone fades linearly to 30%. Curtain is lit by the same mask; dust twinkles.
- **Timing (30 fps):** 170f. Lamp flickers f4-10, swing f8-121, iris opens f121-141 (ease-out cubic). Kicker from f128, subtitle from f134, brand line f143-161. Only about 9f of clean hold remain.
- **Use for:** Dark title reveal for a launch, event or tagline.
- **Combine with:** `glow-orb-ambient` (Dark mood bed before the title); `sheen-sweep` (Then crown the product card with one shine)
- **Choose it instead of:** spotlight-hero-card lights a card, not text. corner-spotlight-reveal opens a full interface. gradient-word-sweep colours words without a light source.
- **Needs:** demos/_fixtures: Polish, Look, Brand; serif font.
- **Watch out:** Dim copy above .15 opacity kills the reveal. Do not stop a plain sine at centre: that is its fastest point, so fade the swing out. Needs a dark background. Extend the clip if the subtitle must be read.
- **Recipe, code and clip disagree:** Official text says it sweeps twice; code swings 2.25 periods.

### `sheen-sweep`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/light-play-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/sheen-sweep.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/light-play-moves/SheenSweepRetry.tsx) · card `light-play-moves` · Calm: use as it is

- **What you see:** A dark metal card floats up onto a warm sand background and settles at an angle. While it turns a little towards the light, one soft bright band slides across it once, lighting the engraved logo and brushed metal. A headline rises on the left. The card keeps turning very slightly.
- **How it works:** Entry spring damping 24, stiffness 70, mass 1.1: rotateY 36 to 21, rotateX 16 to 9, lift 120px, scale .94. Then the card turns to the light, rotateY 21 to 14, perspective 2400. Band is a 115deg gradient, 2x card width, soft .14 and core .5, screen blend, clipped by overflow hidden; a matching mask reveals a brighter engraving. Mounted only during the sweep.
- **Timing (30 fps):** 150f. Entry about f0-48, title lines from f12, turn f54-96, sweep f58-90 on bezier(.4,0,.2,1), button f92-108. Slow drift f96-150 (1.5deg more, ease-out).
- **Use for:** Premium moment for a bank card, membership, device or plan card.
- **Combine with:** `contact-shadow-lift` (Lift the card first, then let it shine); `spotlight-hero-card` (Introduce the same card with a light)
- **Choose it instead of:** spotlight-sweep reveals text. glow-wake-sleep-panel uses light to reveal a dark interface. Use this when the card is already visible and only needs one touch of luxury.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Card is JSX with gradients.
- **Watch out:** Sweep once only, on one main object, clipped to its rounded corners. Highlights do not show on white objects. Remove the band layer afterwards.
- **Recipe, code and clip disagree:** Official text says a 45-degree band; code and card use a 115deg CSS gradient.

### `radial-ripple-phone-chips`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/radial-ripple-phone-chips.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/radial-ripple-phone-chips.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/radial-ripple-phone-chips/RadialRipplePhoneChips.tsx) · Calm: use as it is

- **What you see:** A warm sand background of four large nested circles that swell and shrink out of step like water. A phone rises in the centre and its feed scrolls by itself. A white label pops out on the left, then one on the right, both then hover gently. A logo rises in the corner.
- **How it works:** Circles 2240, 1760, 1280, 840px, each scale 1 + .06*sin with 1.5 cycles and 1.7 rad phase step. Phone 430x900 rises 90px. Feed translateY 0 to -560px, linear. Labels: spring damping 13, stiffness 190, scale .8 to 1, sliding 28px outward, then +/-8px sine float that fades in.
- **Timing (30 fps):** 168f. Phone 0-26f, bezier(.16,1,.3,1). Feed scrolls 8-98% of the clip. Left label 37f, right 67f, hover starts 18f after each pop over 24f. Brand line rises from f90. No exit.
- **Use for:** Mobile app hero or social ad: the app in the middle, two benefits beside it.
- **Combine with:** `attention-bounce` (App icon first, then the app itself); `logo-shrink-wordmark-lockup` (Close on the logo)
- **Choose it instead of:** radial-wave arranges elements in rings. product-card-progressive-assemble builds a card. Use this for a simple phone hero with two callouts.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Feed is JSX placeholder content.
- **Watch out:** Out-of-step phases make the ripple; same phase is just zooming. Scroll must be linear. Real screenshots must be taller than 560px plus the screen height.

### `misregistration-hit`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/riso-print-hits.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/misregistration-hit.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/riso-print-hits/RisoMisregistrationHit.tsx) · card `riso-print-hits` · Adapt: tone it down first

- **What you see:** A recycled-paper poster with a pink dotted sun. A huge title rushes in and stops hard; at that moment it splits into a pink and a blue print layer that wobble apart. After more than a second they snap together into one deep purple title and a round stamp lands. Then complete stillness.
- **How it works:** Two copies in #ff4fa3 and #1f5fc4 with mix-blend-mode multiply, offset in opposite directions by (20,8)px * cos(2PI t/18) * exp(-t/60). At frame 72 the offset is set straight to 0, not eased. Snap pulse 1.03 to 1 in 4f, stamp 1.5 to 1. Page kick 1.012 fading over 10f.
- **Timing (30 fps):** 120f. Sun wipes in 0-16f, title flies in from 1700px right f20-28 (ease-in) and splits on the same frame it stops, wobble 28-72f with an 18f cycle, snap and stamp at 72f over 4f, then hold.
- **Use for:** Print, zine, music or fashion titles with a handmade punch.
- **Combine with:** `ink-bleed-reveal` (Same paper world as scene change); `paper-title-card` (Quieter title on paper afterwards)
- **Choose it instead of:** glitch-cycle and glitch-displace are digital errors. anime-impact is a full-screen negative. Choose this for paper and ink.
- **Needs:** demos/_fixtures: Polish, Brand (MARK_PATHS). Paper texture is generated.
- **Watch out:** Use multiply, not screen, or it turns into a neon glitch. The snap must be a cut to 0. Offsets below about 16px are invisible at 1920. Split only the title.
- **Recipe, code and clip disagree:** The card asks for at least 40f of full stillness after the snap; the code keeps a tiny camera push (1 to 1.012) until f110.

### `scan-bracket-sweep`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/scan-bracket-sweep.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/scan-bracket-sweep.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/scan-bracket-sweep/ScanBracketSweep.tsx) · Calm: use as it is

- **What you see:** A table document grows slightly into the centre of a light screen. Four black corner brackets drop in around it one after another. A thin indigo line with a soft trail then travels down and up across the page five times, lighting the rows it passes, and fades out.
- **How it works:** Document scale .86 to 1. Brackets are 36px SVG paths moving in 8px diagonally with overshoot. Scan y is a pure function of time: 5 passes, in-out sine, each ending with a 12% pause. Trail length up to 82px follows speed and flips side with direction. Clipped to the document's 10px radius; row light = exp(-((y-row)/7)^2).
- **Timing (30 fps):** 150f. Document 0-11% of the clip, brackets stagger 2.2%, 5.5% each. Scan 17-95%, about 23f per pass. Line fades out 93-99%.
- **Use for:** Document upload, OCR, AI reading a file or a security check.
- **Combine with:** `chip-grid-single-select-blackout` (Choose an action after the scan); `doc-park-left-pill-deal` (Park the document and show findings)
- **Choose it instead of:** scanline-annotate-focus goes down once and labels each block. reticle-lock-on marks one target. Use this for a waiting or reading state.
- **Needs:** demos/_fixtures: Motion, Polish, Brand
- **Watch out:** Pixel values are on a 480x270 stage: multiply by 4 at 1080p. Clip the line to the document, including rounded corners. Flip trail position and gradient together, or the trail runs ahead. Fit bracket size to the new document.
- **Recipe, code and clip disagree:** Card says the document enters on outCubic; code uses bezier(.16,1,.3,1). Bracket arms are 34px, drawn in a 36px box with a 1.6px stroke.

### `scanline-annotate-focus`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/scanline-annotate-focus.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/scanline-annotate-focus.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/scanline-annotate-focus/ScanlineAnnotateFocus.tsx) · Calm: use as it is

- **What you see:** A finished website in a browser window on a warm background. A blue line moves down it at steady speed. As it passes each part, blue corner marks snap in around that part and a small blue label types itself: logo, nav, headline, button, image, palette. A counter reaches 6 of 6 and says Brand read. Holds.
- **How it works:** Trigger frame is computed from each box: SCAN0 + (y+h-Y0)/(Y1-Y0)*(SCAN1-SCAN0), at least 4f apart. Corners start 76px outside and close with spring damping 15, stiffness 210; arms 40 to 26px. Focus flash fill .075. Label types about 2.2 characters per frame, width growing with the text. Camera 1 to 1.035.
- **Timing (30 fps):** 150f. Line 6-80f, linear. Triggers about 19, 23, 48, 68, 72, 77f. Flash 3f up, 12f down, label 5f after its trigger. Status flips 8f after the last one, then about 60f hold.
- **Use for:** AI that reads a website, brand kit or design; audit and analysis features.
- **Combine with:** `scanline-assemble-flyin` (Build the page first, then analyse it); `assemble-then-type-flyin` (Another way to build before analysis)
- **Choose it instead of:** scan-bracket-sweep loops over one document without findings. scanline-assemble-flyin builds the page. reticle-lock-on marks a single thing.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Target boxes are measured by hand.
- **Watch out:** Re-measure boxes when the page changes. Keep the line linear. Use a separate colour for the machine marks so they never mix with the page colours.

### `scanline-assemble-flyin`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/scanline-assemble-flyin.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/scanline-assemble-flyin.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/scanline-assemble-flyin/ScanlineAssembleFlyin.tsx) · Adapt: tone it down first

- **What you see:** A dark blueprint grid with dashed empty slots. A glowing blue line moves down; page parts fly in from off screen with motion blur and lock into their slots just as the line passes, with corner marks flashing. The page background fills in behind the line. A counter ends on Built and the grid dims. Holds.
- **How it works:** Landing frame computed from each slot's lower edge; each part leaves 14f earlier so both arrive together. Parts travel 260-980px, tilt 2-7deg, overshoot bezier(.34,1.45,.64,1), SpeedBlur .32 x speed, max 18px. Page surface is a linear-gradient mask following the line. Corner marks bite from 20 to 10px. Camera 1 to 1.03.
- **Timing (30 fps):** 156f. Line 8-92f, linear. Landings about 19, 29, 55, 66, 75, 79, 88f, minimum 4f apart. Marks 3f on, 9f off. Done state 12f, then about 50f hold.
- **Use for:** AI website builder or developer tool: the page being constructed on command.
- **Combine with:** `scanline-annotate-focus` (Then analyse what was built); `diagram-cascade` (Plan first, then the page)
- **Choose it instead of:** assemble-then-type-flyin has no scan line and sends letters separately. wireframe-draw-on draws outlines. Use this when a machine-like build order matters.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** Remeasure slots for a new page or parts arrive early. Do not mask the grid too, or the lower half goes black. Clear the blur after landing.
- **Recipe, code and clip disagree:** Description says a bright edge flash; the code draws four corner marks instead, and none on the full-width nav bar. Code comment says 380-900px travel; real offsets are about 260-984px.

### `kanada-perspective-snap`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/slam-entrance-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/kanada-perspective-snap.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/slam-entrance-moves/KanadaPerspectiveSnap.tsx) · card `slam-entrance-moves` · Loud: only on request

- **What you see:** A card swings in from the left, hugely distorted as if through a wide lens, with speed lines behind it. It twists flat in an instant, tips slightly past and springs back while thin lines burst outward and the frame gives a tiny shake. The text inside straightens a moment later. Holds with a slow push.
- **How it works:** Perspective 260 to 1800px and rotate3d(.5,1,.1) 62deg to 0 on bezier(.62,0,.3,1); translateX from -1350 on bezier(.16,1,.3,1), so it arrives before it flattens. Scale 1.8 to 1 uses the average of both curves. rotateY +6deg then spring damping 16, stiffness 260. Horizontal blur up to 26px, 7 streaks, 48 focus lines, shake 8px. Inner title skew -10 to 0.
- **Timing (30 fps):** 120f. Slide 2-20f, untwist 2-18f, tip 15-20f, spring from 20f, shake 3f, focus lines 9f, card text 23-36f, caption words 34-64f, then hold with a 2.5% push to 120f.
- **Use for:** Energetic reveal of one hero card, poster or album cover.
- **Combine with:** `versus-slam` (Set up two sides, then swing in the winner); `jump-cut-punch-in` (Fast edit around the entrance)
- **Choose it instead of:** score-slam is weight from above. impact-burst-kit also moves neighbours. steep-tilt-glide is a calm tilted move. Use this for speed and swagger.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** Position and twist need different curves; with one curve the lens look is gone after a frame. Under 12f nobody sees the warp. Focus lines max 10f.
- **Recipe, code and clip disagree:** Official: perspective 300-1500, 58deg, scale 1.7, 4f overshoot. Code: 260-1800, 62deg, 1.8, overshoot 5f plus a spring.

### `score-slam`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/slam-entrance-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/score-slam.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/slam-entrance-moves/ScoreSlam.tsx) · card `slam-entrance-moves` · Loud: only on request

- **What you see:** A big scoreboard hangs blurred and close to the camera, then drops hard onto a dark stage. A bright ring spreads and small bits fly out. The lamps above come up, a gold label appears over the score, and a headline rises word by word below. Then a long still hold.
- **How it works:** Scale 2.75 to 2.6 while hovering (blur 10px, rotate 5deg), then ease-in quad to .965, then spring damping 14, stiffness 260 to 1. Ring 120 to 1500px, stroke 9 to 1.5: size eased, fade linear. 14 polygon shards and 16 sparks. Shake 18*exp(-.85t)px, mostly vertical, first frame down. Flash .22, .12, .04.
- **Timing (30 fps):** 135f. Hover 0-9f, drop 9-15f, impact 15f, shake 5f, flash 3f, ring 16f, shards 20f, sparks 10f, digits land again at 18f and 21f (1.16 to 1), tag 24f, gold line 28f, title 36-64f, then hold 71f.
- **Use for:** One big number: results, a record, a win over the old way.
- **Combine with:** `hit-counter` (Small hits first, this one as the finale); `tape-scroll-fixed-pointer` (Count up, then slam the final value)
- **Choose it instead of:** impact-burst-kit lands among neighbours and pushes them. kanada-perspective-snap comes from the side. text-column-converge is a quieter emphasis.
- **Needs:** demos/_fixtures: Polish, Look, Brand (Dust, LOOKS.graphite).
- **Watch out:** Ease-in is a slam, ease-out is just putting it down. Ring size and fade need separate curves. Sound must hit the same frame. Max 2 slams per film.
- **Recipe, code and clip disagree:** Official text says scale 2.5 and dust; code hovers at 2.75-2.6 and throws glass and gold shards plus sparks.

### `impact-burst-kit`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/slam-entrance-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/impact-burst-kit.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/slam-entrance-moves/ImpactBurstKit.tsx) · card `slam-entrance-moves` · Loud: only on request

- **What you see:** A light page with cards left and right and an empty middle slot. The main card hovers above the slot, then slams into it, flattening for a moment. A coloured ring and small bits burst out, the page shakes, and the neighbour cards are shoved outward and swing back. Then still.
- **How it works:** Hover scale 1.55 to 1.6 at -110 to -130px, drop with ease-in cubic, squash sx +6%, sy -8.5% for 3f from the bottom edge, recovery spring damping 12, stiffness 320. Ring radius 100 to 1100px over a white pressure disc; 18 bits; 8px shake. Neighbours start 3f after impact: 34px and 3.5deg * cos(t/2)*exp(-t/8), set to 0 after 40f, with sideways blur.
- **Timing (30 fps):** 140f. Hover 0-16f, drop 16-22f, impact 22f, shake 4f, neighbours from 25f, badge from 28f, ring 16f, bits 22f, push settles by 65f, then hold 75f.
- **Use for:** Announce the key item within a row, such as the best plan or newest feature.
- **Combine with:** `bento-light-up` (Show the calm grid before the hit); `spotlight-hero-card` (Quiet close on the winning card)
- **Choose it instead of:** score-slam is one card alone. contact-shadow-lift and card-stack are gentle. Use this only when neighbours should react.
- **Needs:** demos/_fixtures: Polish, Look, Brand (LOOKS.porcelain).
- **Watch out:** Neighbours must be still for 15f before the hit and react 3f late, or it reads as a page shake. On light pages use a coloured ring over a white disc.
- **Recipe, code and clip disagree:** Official text says neighbours move 30px; code uses 34px and 3.5deg.

### `glow-wake-sleep-panel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/spotlight-sweep-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glow-wake-sleep-panel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/spotlight-sweep-moves/GlowWakeSleepPanel.tsx) · card `spotlight-sweep-moves` · Calm: use as it is

- **What you see:** Near black. A violet light runs along the top edge of a tilted interface panel from left to right at steady speed. The part under the light becomes visible, the logo glints as it passes, and what is behind sinks back to dark. At the end only a thin glow on the right edge remains, then black.
- **How it works:** Light x is linear -260 to W+260 in panel space and moves the clear centre of a black radial overlay (640px). Edge light = 4 stacked gradients (wide blur, mid blur, bright core, pink offset). Logo glow = gaussian of distance, sigma 230. Panel: perspective 1700, rotateY -13, rotateX 9, rotateZ -17, scale 1.05, drifting 300px, with a dimmer copy behind. Envelope 0,1,1,0.
- **Timing (30 fps):** 140f. Light 4-120f, linear. Wakes 0-16f, sleeps 100-130f. Right-edge glow peaks at 116f and fades to .25 by 132f.
- **Use for:** Teaser for a dark interface: hint at the product without fully showing it.
- **Combine with:** `corner-spotlight-reveal` (Then switch the whole screen on); `slide-spotlight-pan` (Continue the light tour on a wider panel)
- **Choose it instead of:** slide-spotlight-pan moves the panel too. corner-spotlight-reveal ends fully lit. sheen-sweep is a shine on an already visible card.
- **Needs:** demos/_fixtures: Brand. Uses 3D CSS transforms.
- **Watch out:** Movement must be linear. The light has to hug the edge; a bare spotlight without the edge line was rejected by the authors. Use 3-4 glow layers.

### `slide-spotlight-pan`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/spotlight-sweep-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/slide-spotlight-pan.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/spotlight-sweep-moves/SlideSpotlightPan.tsx) · card `spotlight-sweep-moves` · Calm: use as it is

- **What you see:** Black screen. A violet light climbs the left edge of a very wide interface, turns the corner and runs along the top edge while the panel slides left, like a camera panning right. The interface is visible only around the light and purple glow leaks into its top.
- **How it works:** Panel 3000x1400, radius 60. slide = linear 180 to -1100px; light head = linear -360 to 2600 in panel space (negative = climbing 620px up the left edge). Edge lights are stacked blurs: top 30, 10, 5, 1.5px, side 28, 9, 1.5px. A purple glow also spills onto the panel. Radial reveal mask follows the head, 96% dark outside.
- **Timing (30 fps):** 132f, all moves linear with no easing. Head reaches the corner at f16. Top light fades in about f11-21, side light fades out about f16-56. The move runs to the last frame, so there is no hold.
- **Use for:** Atmospheric pass over a wide dashboard or timeline in a dark brand film.
- **Combine with:** `glow-wake-sleep-panel` (Open the light tour with a single panel); `corner-spotlight-reveal` (End by lighting the full screen)
- **Choose it instead of:** glow-wake-sleep-panel is a tilted panel that wakes and sleeps. graze-face-tour is a lit camera glide. Use this for a long flat pan.
- **Needs:** demos/_fixtures: Brand
- **Watch out:** Keep both moves linear and the light glued to the edge. The clip ends while moving, so plan a cut or add your own hold.

### `corner-spotlight-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/spotlight-sweep-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/corner-spotlight-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/spotlight-sweep-moves/CornerSpotlightReveal.tsx) · card `spotlight-sweep-moves` · Calm: use as it is

- **What you see:** Black screen. A bright soft light in the top-left corner grows at a steady pace, showing a list screen titled Shots inside the circle and leaving the rest black, while the view slowly pulls back. By the end the whole screen is lit and the hot glow has faded.
- **How it works:** Radial-gradient mask on the panel, radius linear 160 to 1300px with feather .85 x radius; centre drifts (140,90) to (420,260). By f100 the UI goes scale 1.75 to 1.47, rotate -1.2 to 0deg, translate (-40,-30) to (30,20), origin 18% 12%. A separate white glow, size 1.4 x radius with blur 26px, opacity 0, .9, .55, 0.
- **Timing (30 fps):** 130f. Radius 0-100, linear. Centre 0-96, linear. Glow peaks at f10, .55 at f60, gone by f90. Then 30f fully lit, but the panel keeps drifting, to about scale 1.39 and +.35deg.
- **Use for:** First look at the product: the lights come on. Also a dark-to-light scene change.
- **Combine with:** `glow-wake-sleep-panel` (Tease in the dark first); `cursor-flyover` (Start using the interface once it is lit)
- **Choose it instead of:** circle-match-iris is a sharp circle match cut. mask-wipe is a hard shape. spotlight-sweep is for text. Use this for a soft, steady switch-on.
- **Needs:** None beyond react/remotion. Interface is JSX in the file; font stack Avenir Next, Helvetica Neue.
- **Watch out:** Keep the radius linear, with an end value that just covers the screen. Clamp the panel drift if you want a still hold. The mask sits on the scaled panel, the glow does not, so their centres differ.
- **Recipe, code and clip disagree:** Code comment says the light grows for the whole shot; it stops at f100 of 130.
