# 4. DNYX STUDIOS — VISUAL STYLE ANALYSIS

This is the main taste reference for every MSY project. When another chapter offers a choice, choose the option closest to this one.

## 4.1 What was studied

- **YouTube:** [@dnyxstudios](https://www.youtube.com/@dnyxstudios). The address in the original brief, `@dynxstudios`, does not exist.
- **Portfolio:** [dnyxstudios.com/works](https://www.dnyxstudios.com/works/). It holds nine projects, and every one is a **video**. No client websites are linked.
- **The website itself:** its code was read directly.

> **Important:** DNYX works in Adobe After Effects and calls itself a "Video Editor and 3D Animator". It does not publish web code. Every web version in this guide is a translation of what DNYX does on video, not something DNYX released.

Claims in this chapter say where they come from:

| Label | Meaning |
|---|---|
| **Said** | DNYX says it in a tutorial (auto-generated transcript) |
| **Seen** | Visible in the frames |
| **Measured** | Calculated from frames or pixels |
| **Code** | Read from the source of dnyxstudios.com |
| **Translation** | My web version or interpretation |

Which videos were watched, and which could not be, is in chapters 23 and 24.

## 4.2 The style in one page

DNYX's look is **a quiet stage with fast, connected movement**. Most of the frame is empty. One small thing is in focus. When it changes, it doesn't get replaced: it *becomes* the next thing.

Ten traits identify it:

1. **One object at a time**, small and centred, with a lot of empty space around it.
2. **Soft off-white or near-black stages.** Never pure white, rarely pure black. (For interfaces, Apple uses both: see 27.2.)
3. **One accent colour**, and it appears mainly *while something moves*.
4. **Containers change shape** instead of cutting to a new one.
5. **Cuts land on the fastest frame**, so nobody sees them.
6. **Direction carries through.** What leaves to the left is followed by something arriving from the right.
7. **Fast moves, calm holds.** Bursts of 0.2 to 0.4 seconds, then time to read.
8. **Everything is slightly staggered**, by about two frames between neighbours.
9. **Blur appears only during movement**, never at rest.
10. **Real interface, redrawn cleanly.** Chat boxes, lists, cards and dashboards simplified to what matters.

> **Keep the principles, not the trend.** In two late-2026 tutorials DNYX says the Apple style is overused and "kind of dying", and describes their own current work as kept "super minimal". *(Said)* So copy the traits above. Treat the surface fashions (glitch squares, chromatic streaks, glow everywhere) as optional and short-lived.

## 4.3 Visual language

### Colour and stage

| Where | Stage colour | Evidence |
|---|---|---|
| "Apple white" in the morph tutorial | `rgb(229 228 233)`, a cool light grey | Measured |
| Apple-style title sequence | `#E4E4E7` | Measured |
| Customer.io film | `#F7FFF6` mint white, then `#FEFEF6` cream; `#1B1B17` for dark scenes | Measured |
| Agentgrid film | `#FFFCF3` cream; `#111111` dark; `#DAE9F0` pale blue | Measured |
| Nectar film | `#FEFEF2` cream, plus a creased-paper texture | Measured, seen |
| DNYX's own website | `#F9FDFF` cool white, text `#0E0E0E`, accent `#1F66FF` | Code |

**The rule:** tint the white slightly towards the brand and keep it consistent within a scene. Films switch between light and dark stages to mark chapters.

**Accent colour is a signal of movement.** Words arrive blue or green and turn black as they settle. Glows flash on arrival and cool to nothing. At rest, the only colour left is the thing you should click.

### Typography

- One clean neo-grotesque, in the style of SF Pro. The website uses Instrument Sans at a **single weight, 400**, headings included. *(Code)*
- Sentence case. One short phrase per screen, roughly 15 to 25% of the frame's width. *(Measured)*
- Two mistakes DNYX names: letter spacing that is too open, and a font that is too heavy. Medium weight is the target. *(Said)*
- Tracking tightens as size grows. On the website: 0 at 16 px, `-0.02em` at 28 px, `-0.03em` at 72 px, `-0.04em` at 88 px. *(Code)*
- Hierarchy comes from **weight first, then size, then grey**: a bold name, then a smaller regular grey detail. *(Said)*

### Layout and whitespace

- Equal padding on every side, and the same distance reused between elements. DNYX calls spacing the thing people most often get wrong. *(Said)*
- Labels inside buttons should be smaller than you expect. *(Said)*
- Too much padding is also a fault. In one critique DNYX asks for content to sit *closer* to its container. *(Said)*
- Group things tightly round the subject, so nobody has to search the screen. *(Said)*
- A split stage (one side light, one dark) shows two things at once: the conversation and the work it triggers. *(Seen: Agentgrid, Nectar)*

### Light, shadow and surface

- White fill, a **1 px stroke slightly darker** than the fill, and a **very subtle inner shadow of about 6%**. DNYX warns that too much inner shadow visibly spoils it. *(Said, in a rebuild of another creator's style)*
- Shadows are light. Depth comes from blur, overlap and scale, not from heavy drop shadows. *(Seen)*
- Glass is used for notifications over photographs: displacement, blur, a tint and a gradient edge. *(Said)*
- Text over a photo gets a **progressive blur that fades in**, darkened slightly. Never a hard box. *(Said, seen)*

## 4.4 The motion system

### Three curves

DNYX uses the same three ideas everywhere. "In" means the object is arriving, "out" means it is leaving.

| Job | DNYX name | Value | Evidence |
|---|---|---|---|
| Arriving | In | `cubic-bezier(0, .81, .21, 1)` | Seen in the preset panel |
| Leaving | Out | `cubic-bezier(.8, 0, 1, .21)` | Seen in the preset panel |
| Moving on screen, morphs, camera | Tight S | `cubic-bezier(.8, 0, .22, 1)` | Seen in the preset panel |
| Gentle drift and zoom | S-Curve | `cubic-bezier(.6, 0, .4, 1)` | Seen; third number is hard to read |

**The full set.** In one Short DNYX calls six curves "all the graphs you need". The values were read from the preset panel, and the names here describe their shape:

| Shape | Value |
|---|---|
| Fast arrive | `cubic-bezier(0, 1, 0, 1)` |
| Arrive | `cubic-bezier(0, .81, .21, 1)` |
| Fast leave | `cubic-bezier(1, 0, 1, 0)` |
| Leave | `cubic-bezier(.8, 0, 1, .21)` |
| S | `cubic-bezier(.71, 0, .29, 1)` |
| Tightest S | `cubic-bezier(1, 0, .01, 1)` |

*(Seen, in [the cleanest graphs in ae](https://www.youtube.com/shorts/0kQXWej2oAY))* The two fast curves and the tightest S are for film only: they jump almost instantly.

One speed graph for arriving, used "every single time", and one for leaving. *(Said)*

> **Web warning.** The S curves barely move during their first quarter. In a film that is anticipation. After a click it is lag. Use them only in the cinematic lane. For anything the user triggers, use `--ease-out`.

### Bounce

DNYX adds bounce to nearly everything, then **turns it down**.

- The plugin settings are frequency 2 and decay 4. Amplitude starts at 50 and is lowered to 35 or 25 when it feels "a little bit too bouncy". *(Seen, said)*
- The object must still be moving when it arrives, or the bounce has nothing to work with. In After Effects this is "raise the right handle". On the web a spring does it for you. *(Said)*
- **Small things bounce, large things land.** A small pill overshot its width by about 17%. A small card overshot by about 3%. A large card did not overshoot at all. *(Measured)*
- Position, size and rotation bounce. Opacity and colour never do. *(Said, seen)*

**For your websites:** use a bounce of 0 for interface, and about 0.2 for one signature moment. The full 17% belongs only in video.

### Durations

DNYX thinks in frames at 30 per second.

| What | Frames | Time | Evidence |
|---|---|---|---|
| Contents of a card | 4 to 6 | 130 to 200 ms | Said |
| Widgets, logos, words | 6 to 7 | 200 to 230 ms | Said |
| Shape morph | 7 to 10 | 230 to 330 ms | Said, measured |
| Settling after a morph | about 18 to 21 | 600 to 700 ms from the start | Measured |
| Arrows, labels, camera moves | 20 | 670 ms | Said |
| Big zoom | 40 | 1.3 s | Said |
| Blur over a cut | 14 to 20 | 470 to 670 ms | Said, in three videos |
| Click, down then up | about 20, then 15 | 670 ms, then 500 ms | Said. Far too slow for a real button. |
| Type-on, per letter | 4 to 5, then 3 at the end | 130 to 170 ms, then 100 ms | Said |

**In finished client films:** Customer.io has 16 bursts of movement in 17 seconds, with a median of 334 ms of visible movement. Agentgrid has 11 bursts in 21 seconds, with a median of about 1 second, because its moves are chained. Nectar has 37 bursts in 48.6 seconds, with a median of 267 ms. All three rest between bursts. *(Measured)*

> **Reading these numbers.** Measured times show only the part the eye can see moving. They come out about 1.4 to 1.9 times shorter than the keyframes that made them, because an S curve hides its slow start and end. A 20-frame move looks like 11 to 14 frames.

### Stagger

- About **two frames (67 ms)** between neighbours; four to five frames (130 to 170 ms) between words in a headline. *(Measured, seen)*
- It is added **last**, once each move works on its own. *(Said)*
- DNYX says staggering is the easiest way to make work look better, and that it makes a piece look ten times better. *(Said, in three videos)*

### Order inside a change

1. Old content starts leaving on the same frame the container starts to change.
2. The container moves, reshapes and recolours together.
3. New content starts about two frames later, while the old is still leaving.
4. Labels arrive one to three frames after their own button.
5. The container settles while the text is landing.

Everything is at rest after 600 to 700 ms. *(Measured)*

## 4.5 Signature techniques

### 1. The container morph

**What you see.** An app icon stretches into a pill. A card collapses into a button. It is always one object, never two.

**How DNYX does it.** Animate **size and corner radius** on one rectangle. "Do not use scale." Shared elements travel to their new place, and everything else fades while clipped by the container. *(Said)*

**Why it works.** The corners stay round throughout, so the eye follows one continuous thing. *(Measured: no squashed corners in any frame)*

**On the web.** Motion's `layout` with `borderRadius` set in `style`, using the `morph` spring. See example 4 and example 5 in chapter 16. *(Translation)*

**Hide the swap at top speed.** In one morph, a black card becomes a white one while tilting about 8 degrees. Old and new text overlap for only two frames, exactly when the card is mid-grey and turning fastest. *(Seen)*

### 2. The velocity-matched cut

**What you see.** Two scenes feel like one move.

**How DNYX does it.** The first scene accelerates away. The cut lands on its fastest frame. The second scene is **already moving** at the same speed and direction, and slows to rest. A short blur and a small exposure lift sit over the join. *(Said, seen)*

**Its curves.** One graph into the cut, another out of it: leaving about `.81, 0, 1, .20`, arriving about `0, .78, .20, 1`. *(Seen in [dnyx method cont...](https://www.youtube.com/shorts/hkceWfVOG74); the last number was partly hidden)*

**On the web.**

```js
const tl = gsap.timeline();
tl.to(".scene-a", { scale: 1.3, filter: "blur(8px)", duration: 0.35, ease: "power3.in" })
  .set(".scene-a", { autoAlpha: 0 })
  .set(".scene-b", { autoAlpha: 1 })
  .fromTo(".scene-b", { scale: 0.7, filter: "blur(8px)" }, { scale: 1, filter: "blur(0px)", duration: 0.8, ease: "power3.out" });
```

Leaving takes about half as long as arriving. Do not use a white flash. *(Translation)*

**The exact blur recipe DNYX teaches.** An adjustment layer over the cut, 20 frames long, with keys at 0, 10 and 20. At the middle key: Gaussian blur about 10, exposure 0.25 to 0.5, and a little horizontal spread. The middle key sits exactly on the fastest frame. Both ends are zero. *(Said, in [gaussian blur + exposure = smooth cuts](https://www.youtube.com/watch?v=XlEABK-oAKI))*

### 3. Words that arrive in colour

**What you see.** Each word rises a few pixels, starts blue and settles to black.

**Values.** Two frames between words, a rise of 8 to 10 px, colour back to black in about 200 ms. *(Seen)*

**DNYX's correction.** Split by **word**. Per-letter bounce was tried and rejected: it "looks horrendous". Letters are only for a short logo-type word. *(Said)*

### 4. The soft-edge reveal

**What you see.** Text appears through a blurred edge instead of being cut off.

**How DNYX does it.** A rectangle blurred by about 15 is the mask, and the text slides behind it. *(Said)*

**On the web.** A fixed `mask-image` gradient with the text moving inside it. Move the text, never the mask. *(Translation)*

```css
.reveal { overflow: clip; mask-image: linear-gradient(to bottom, #000 70%, transparent); }
.reveal > * { animation: rise 600ms cubic-bezier(.22, 1, .36, 1) both; }
@keyframes rise { from { transform: translateY(110%); } }
```

### 5. The focus list

**What you see (Customer.io, 4 to 6 s).** A column of tasks scrolls upwards. Only the row in the middle is black. The rest are pale grey. It explains "the agent is working through a list" without a single word of explanation.

**On the web.** A vertical list that steps one row at a time, with opacity set by distance from the centre: 1 for the active row, then about .45, then .3. *(Translation)*

### 6. The selection frame that becomes a window

**What you see (Customer.io, 5 to 8 s).** Four small orange corner points gather around the active row. A dark card opens inside them. The points hold its corners while it grows into a wide map, and the list behind goes out of focus and keeps moving.

**Why it is so good.** The corner points link three states (row, small card, large map) into one object. The blur behind creates depth without a shadow.

**On the web.** Four absolutely positioned dots and a card sharing one `layout` animation, with `filter: blur(3px)` and lower opacity on the list behind. *(Translation)*

### 7. The background becomes the next object

**What you see.** A black bar grows until it is the whole background of the next scene. Or the whole scene shrinks into a card inside a bigger one. *(Said and seen in several videos)*

**On the web.** A full-screen element that shares a `layoutId` or `view-transition-name` with a small one. *(Translation)*

### 8. The stacked camera

**What you see.** The camera pushes in on a detail, follows it, then pulls back.

**How DNYX does it.** Several invisible parents, each with **one job**: arrive, zoom, drift, exit. Their movements overlap. "Every null does one job and has overlapping key frames. That's pretty much the whole system." *(Said)*

**Three rules DNYX gives for the camera.** *(Said)*

1. **Constant motion.** The next move starts when the previous one is about 75% done. Keys overlap by 10 to 18 frames.
2. **Anticipation.** A small move the opposite way comes first.
3. **Easing.** To feel faster, tighten the curve. Don't shorten the distance between keys.

**On the web.** Nested `<div>`s, one transform each. Chapter 15 has the pattern. *(Translation)*

### 9. The cursor with consequences

**What you see (Agentgrid).** A large cursor drags a file in, presses the button, and the whole scene reacts.

**The rule.** When something is placed or clicked, show an **impact**. Without it, you are "just putting it down". *(Said, in a critique)*

**A pressed button gets smaller, never bigger.** The cursor shrinks with it, the tint darkens at the bottom of the press, and the release starts five frames before the press has finished. *(Said)*

**On the web.** This is the press state: 80 ms down, 150 ms back, then the consequence starts from that point. *(Translation)*

### 10. The type-on

- **Stepped:** the newest letter is in the accent colour and turns black when the next one lands, about 130 ms per letter, with hard steps and no fade. *(Measured)*
- **Decoded:** letters cycle through random characters before settling. DNYX notes a fault: changing letter widths make the text jitter. *(Said)*
- **Typed:** a prompt appears letter by letter at a cursor. This is the one DNYX uses most in client work. *(Seen in seven of the nine films)*

Use one of these once per page at most, and give screen readers the finished text.

### 11. The notification grid

**What you see (Nectar).** A three-by-three wall of photographs, each with a glass notification, moving as columns.

**How DNYX does it.** One notification design duplicated, each clipped to its cell. Columns move together, 3 to 4 frames apart. Motion blur on. *(Said)*

**On the web.** Three columns, each one `transform`, with a small delay. Use real blur on one or two cards only. *(Translation)*

### 12. The glow that cools

Glow appears on arrival and fades to nothing in about 20 frames. *(Said)* On the web, fade the **opacity** of a pre-blurred shape. Don't animate the blur itself. *(Translation)*

### 13. Drag, drop and ripple

**What happens.** The cursor picks an item up; it lifts and grows slightly, and its old place turns selection-blue. It travels along a **curve**, not a straight line. It lands, a loading ring turns, and a ripple of pixels spreads *under* the interface from the exact drop point. The cursor leaves by blurring away. *(Said, in [how to make this $5,000 animation](https://www.youtube.com/watch?v=9PCrpJTk4Ik))*

**On the web.** A real drag already gives you the curve. Keep a quiet placeholder where the item came from, spring the item into its slot, and start any effect from the drop point. *(Translation)*

### 14. The Dynamic Island build

Four layers of work, in this order: the black shape changes size over 30 frames; the icons and text move over the same 30 frames with the same curve but one or two frames later; everything is clipped to the shape; the camera is added last. *(Said, in [my workflow for creating apple style animations](https://www.youtube.com/watch?v=HHJu3zae-_o))*

**The lesson for interfaces:** the container leads and the contents follow by one or two frames. Contents never lead.

### 15. Glass that needs something behind it

A copy of the background, slightly blurred, distorted and enlarged, sits inside the shape. The fill is lowered, and a greyish 2 px stroke marks the edge. DNYX's shape **morphs first and becomes glass as it lands**. Glass over an empty background shows nothing, so there is always content moving behind it. *(Said. The exact amounts are not spoken.)* The web version is in chapter 14.

### 16. Emojis that belong to the object

Small emojis pop up round a card one after the other and lean a few degrees. Each has a thin off-white outline and a faint shadow. When the card closes they do not fade in place: they are pulled **into** the card along a short curve as they shrink. *(Said and seen, in [part 3 of the Apple-style build](https://www.youtube.com/watch?v=sM8tz9AA4Do))*

**The lesson:** things that came from an object return to that object.

## 4.6 The portfolio, project by project

All nine films were viewed from start to finish as sheets of still frames (between 1.6 and 15 frames per second, with closer looks at key moments). Sound was not checked.

### Customer.io UI Animation (17 s, stated turnaround 24 hours)

- **Direction:** near-black opening with a single letter and two small squares, then a mint-white stage. Green is the brand, orange marks the active data.
- **Typography:** one grotesque, small, black on pale, with grey "chips" for parameters.
- **Composition:** one object at a time. The dashboard is shown small and whole, not cropped.
- **Movement:** the focus list, the selection frame, a typed prompt, a cursor click, a chart that grows.
- **Rhythm:** five hard scene changes, one about every four seconds. Moves that lead to a cut speed up into it.
- **Lesson:** a full product story in 17 seconds with six ideas and almost no text.

### Agentgrid.io Launch Video (21 s, stated turnaround 2 days)

- **Direction:** black opening, cream middle with a faint dot grid, one pale blue interlude with a pixelated edge.
- **Composition:** the split stage. The assistant works on the dark side and the team chat updates on the light side.
- **Movement:** cursor-led. Files fly out of a glowing button. The camera pushes into a text field, then pulls back.
- **Best moment:** a circle made of square pixels grows from the cursor's click until it is the next scene, in about 0.8 seconds (12.1 to 12.9 s).
- **Detail:** new file names flash coral and then turn black. Connector lines draw first, and the box at the end lands when the line arrives.
- **Rhythm:** a burst of five cuts within 0.84 seconds near the start, then holds of one to five seconds. The two halves of the screen take turns; they never move at once.
- **Lesson:** cause and effect. Each click on the left visibly changes something on the right.
- **What to do better:** a few spelling slips survive in the final film. Proofread before animating.

### Nectar MCP Launch Video (48 s, stated turnaround 24 hours)

- **Direction:** warm cream and creased paper. Dark scenes for the tool, colour from real photographs.
- **Typography:** a serif logo against a clean grotesque. Words swap in place ("on everything ▢ you run", with the icon changing).
- **Movement:** a photo tilts in beside a word, creator cards fan out, labels attach to a video as it is analysed.
- **Best moment:** one object carries four scenes. A shopping basket becomes a post, then a row in a list, then a tile in a grid. The grid then darkens and grows into the backdrop for the results card.
- **Detail:** table rows sharpen from blurred. The film opens and closes with the same logo build.
- **Stated aim:** "No transition announcing itself." *(from DNYX's own case study)* What makes it work is that **something always survives the cut**: an object, a position or the background.
- **Lesson:** real photographs keep a software film from feeling cold.

### Base44 Explainer (30 s, stated turnaround 5 days)

- **Direction:** one cream stage from start to finish, with orange as the only accent.
- **Movement:** four orange corner points gather round the typed logo, and the logo collapses into a small pixel figure *inside the same points*. Later the same points frame four images in turn, then widen into a whole page.
- **Best moment:** a product cut-out slides in beside the word "Thinking…" and becomes the first picture of a web page that assembles around it.
- **Detail:** the finished page dims and enlarges into a backdrop under a small menu. The orange icon stays still while everything around it, background included, changes colour.
- **Rhythm:** scenes hold longer than in the other films, so each step of the story can be read. DNYX's case study calls it a story, not a list of features.
- **Lesson:** pick **one small device** (here, four corner points) and let it do every introduction.

### Shopify Explainer (27 s, stated turnaround 3 days)

- **Direction:** near-black working scenes with full-colour product photographs.
- **Movement:** thumbnails are dragged in along a curve like beads on a string, loading squares fill one at a time, and the same thumbnails become the pictures of the new shop page.
- **Best moment:** a wall of notifications rounds its corners and shrinks away to uncover a dotted world map. A blue line then draws from the product to a customer, and the camera travels with its tip.
- **Detail:** the prompt is typed straight onto the dark stage with no visible box.
- **Lesson:** show progress with the *real result* arriving, not with a spinner.

### Pinterest UI Animation (11 s, stated turnaround 2 days)

- **Direction:** starts white and turns black. The words "Out of ideas?" come with streaks and a short glitch.
- **Movement:** pins float round the words, then gather behind them over a red-pink glow from below. The camera closes on one pin and the app's round press-and-hold menu opens.
- **Best moment:** a blurred cut to a phone where **the same pin** drops into a board.
- **Detail:** a ring of coloured dots round a photo becomes the Pinterest logo.
- **Lesson:** even in 11 seconds, one object links the problem, the action and the result.

### Figma Agent Explainer (11 s, stated turnaround 24 hours)

- **Direction:** the exception to the quiet stage. It opens on a soft blue wallpaper and a forest photograph, then moves to white, then near-black.
- **Movement:** a cursor tool grows into a full toolbar. The toolbar moves down as the design window arrives above it, and the camera pushes in on one phone screen while a short prompt is typed beside it.
- **Best moment:** one phone screen multiplies into a fanned stack of alternatives.
- **Detail:** the logo types on with a coloured last letter. Then corner points close in and only the mark is left, the same device as in Base44.
- **Lesson:** build the tool first and the workspace second, so viewers know what they are looking at.

### Theysaid Launch Video (20 s, stated turnaround 24 hours)

- **Direction:** cream stage with food photographs and small orange squares. A 9-second sequence plays twice, then the sign-off.
- **Movement:** photos burst into a loose ring in about 0.2 seconds, hold, then gather into a phone recipe screen in about 0.15 seconds.
- **Best moment:** three testers' cursors, each in its own colour, type a comment in their label. The thing they mean is highlighted just after. Panels creep in slowly, then snap into place, until three findings stand side by side.
- **Detail:** the send button warms from black to orange over about 0.4 seconds as the cursor arrives, then shrinks as it is pressed.
- **Lesson:** keep every finding on screen by pushing the earlier ones aside, not by replacing them.

### Symphony Explainer (14 s, stated turnaround 24 hours)

- **Direction:** white and pale grey, with one dark scene for the "analysing" step. Green is the only accent.
- **Movement:** a dock of app icons widens one icon at a time, then closes in from both ends until only the green icon is left.
- **Best moment:** that icon carries most of the light scenes. Its dots form a ring, a chat avatar, a lightning bolt and at last the logo.
- **Typography:** headline words start green and a little low, then lift and turn dark, about 0.17 seconds apart.
- **Detail:** on a split screen, each new status line on the left has its own picture on the right.
- **Lesson:** one brand mark can be the loader, the avatar and the status icon.
- **What to do better:** several interface labels are misspelt on screen ("Buiding", "Preparng"). Proofread.

### What the films share

- A quiet stage: cream, white or near-black. Figma Agent is the one that opens on a photographic background.
- An action the viewer recognises (typing, pressing, dragging) causes nearly every change.
- **A finished scene is reused as scenery.** It dims, grows and becomes the backdrop of the next one. *(Nectar, Base44, Shopify)*
- A logo sign-off on a dark or plain stage.
- Between 11 and 50 seconds, and never more than one idea on screen.

### The Shorts: the same formula in 11 to 16 seconds

Eleven app-animation Shorts were viewed as whole-clip frame sheets at 2.5 frames per second. That shows order, shape and layout, but not easing. *(Seen)*

| What repeats | How often |
|---|---|
| The main object stays in the centre and changes size and content | 11 of 11 |
| Ends on "dnyxstudios" in softly glowing white on near-black | 11 of 11 |
| Objects land tilted a few degrees, then straighten | 9 of 11 |
| Opens on the app's icon, logo or name | 8 of 11 |
| A cursor presses something | 8 of 11 |
| Flat light grey stage, at least at the start | 8 of 11 |
| The whole sequence plays twice | 7 of 11 |
| One surface grows until it is the next background | 5 of 11 |
| A hard change from a light stage to a dark one | 5 of 11 |

**A reusable outline from this:** icon, then name, then one button; a press; the button becomes a card; the card becomes a list or a screen; one surface fills the frame; sign-off. *(Translation)*

Three worth opening first:

- [Habitify](https://www.youtube.com/shorts/RSZvEk4Ooy8): nine containers follow each other in one position, each caused by the cursor.
- [Stocks](https://www.youtube.com/shorts/nCyW92Euq2w): a square card widens into a news card while the headline swaps. Then the card shrinks back into the app icon, which makes a perfect loop.
- [Shazam](https://www.youtube.com/shorts/nOHfH0fLMf0): one centred shape at four sizes tells the whole story.

## 4.7 The DNYX website as an interface

This is the best guide to how DNYX behaves when **people are using** the work instead of watching it. It is far calmer than the films. *(All from code)*

| Element | What it does | Values |
|---|---|---|
| Hero entrance | Fade and rise | 16 px, 600 ms, 100 ms apart, `ease-out` |
| Work tiles | Fade and rise once, on scroll | 24 px, 600 ms |
| Navigation | Turns into a floating glass pill after 16 px of scroll | Links travel 450 ms, glass scales from .9 in 400 ms, everything else blurs away in 350 ms |
| Buttons | Grow on hover, dip on press | 1.05 and .98, 200 ms |
| Cursor label | "View case" follows the pointer | Spring 500 / 40. It appears *at* the pointer and never flies in. |
| Booking form | Answers complete a sentence, word by word | 450 ms, 70 ms apart, blur 8 px to 0 |
| View counter | Counts up once | 1.8 s |

**What it does not have:** a preloader, GSAP, smooth-scroll hijacking, WebGL or bounce. The library is Motion for React.

**Structure:** an uneven 12-column grid, 16:9 tiles with square corners, 96 px between rows, 12 px uppercase labels, and a tiny 6 px black square that marks the current page, section titles and form progress.

**What to improve when you borrow from it:**

- Its entrances ignore the reduced-motion setting.
- The headline is invisible without JavaScript.
- Its lightest grey text has a contrast of about 3.4 to 1, which is too low for small labels.

## 4.8 What DNYX criticises

From two videos where DNYX rates and fixes other people's edits. Use it as a checklist. *(Said)*

- [ ] **Linear keyframes.** "You need to add a graph."
- [ ] **Loose exits.** Leaving should be tighter and sharper than arriving.
- [ ] **Rough blur.** It should build gradually, not switch on.
- [ ] **Direction that doesn't match.** If something leaves to the left, the next thing comes in from the right.
- [ ] **Things that snap** when they should travel.
- [ ] **Numbers that cut** when they should count.
- [ ] **Off-centre boxes and lines.** Mentioned twice as irritating.
- [ ] **Icons too big**, with no breathing room.
- [ ] **Shadows a little too strong.**
- [ ] **A busy frame.** "I don't really know what to look at."
- [ ] **Text that is hard to read**, such as light on light.
- [ ] **Too many effects.** "Sometimes the move is not adding another effect."
- [ ] **Uneven padding, and icons or text that are too big.** Most marks in the rating video are lost on the *design*, not the motion.
- [ ] **Glow on a white background.** DNYX says they have never seen it look good.
- [ ] **Spelling mistakes** and text that runs over the edge of a device.
- [ ] **Dead time.** Two or three seconds with nothing moving after an action.

## 4.9 Translating film to interface

| In the film | On a website | Why it changes |
|---|---|---|
| S curve on every move | `--ease-out` after a click; S curve only in told stories | A slow start feels like lag |
| Constant slow camera drift | Hero or product shot only, off for reduced motion | People need to read and click |
| 17% bounce | 0%, or about 1.5% after a flick | Repeated use makes bounce tiring |
| Motion blur | 2 to 8 px of CSS blur, only during the swap | Browsers have no true motion blur |
| Exposure flash on a cut | `brightness(1.15)` at most | Flashing can be harmful |
| Glitch squares | Leave out, or one tiny instance | It is a style of the moment, and DNYX warns against overusing it |
| Typed text | A real input, or finished text for screen readers | Accessibility |
| Everything staggered | Stagger entrances, never controls | A control must be ready at once |

## 4.10 DNYX's working order

1. **Collect a reference** and rebuild it to learn how it works.
2. **Design first**, in Figma. Don't animate an unfinished layout.
3. **Mark the beats** of the music before moving anything.
4. **Rough in every move** without polishing.
5. **Apply the curves**, then the bounce, then turn the bounce down.
6. **Add stagger.**
7. **Add the camera.**
8. **Clip everything** to its container and turn on motion blur.
9. **Watch it as a stranger** and fix whatever feels off until it is "buttery smooth".

The web version of this order is in chapter 19.

## 4.11 Sound, planning and restraint

From the last long videos studied. The sounds themselves were not heard, so everything here is **Said** by DNYX unless marked.

### Sound

Three sounds "do 80% of the work":

| Sound | Job | Where it goes |
|---|---|---|
| Riser | Builds expectation | Ends where the whoosh peaks. Also leads back into a loop. |
| Whoosh | Carries a move | Starts just before the move, **peaks at the top of the speed graph**, ends as the new scene lands |
| Impact | Releases the tension | On the landing. One inside the first half second of the film. |

- Match the sound to the curve: a steep move gets a sharper, louder whoosh, a gentle move a slower, quieter one.
- **Working order:** impacts, whooshes and risers first; typing, clicks and button sounds second; levels last.
- **Low-volume test:** play the film very quietly. What disappears is too quiet, what sticks out is too loud. Risers are the usual fault. The meter should never reach red.
- **Translation:** this is for films. Do not add automatic sound to a website or app.

### Plan the chain of shapes before animating

1. Save references all the time to one board.
2. Build a mood board: colours, type, interface.
3. Answer one question: what should the viewer feel or understand at the end?
4. Storyboard one interface per scene, and write how each shape becomes the next one.
5. Only then animate, and add the camera last.

Step 4 is how the container morphs in 4.5 are designed: on paper, before any keyframe.

### Restraint

DNYX points to Apple's adverts: "three or four components throughout the whole video", making one point clearly. Glow is kept for outros and black backgrounds. DNYX also says to publish at 80% done. That advice is for social clips, not for client websites.

### Six more devices

| Device | What happens | Known from |
|---|---|---|
| Two-direction words | Each word comes in from the right, then changes direction upwards | Said |
| Outline to pill | A blue rounded outline draws round one word, then that spot becomes a grey pill with an icon | Seen |
| Moving matte | Text appears from behind a soft-edged rectangle that moves across it (blur "around 45-ish"). In 4.5, section 4, the soft edge is about 15. | Said |
| The object that wipes itself into a logo | A black player pill moves a little right, sweeps left as a red blur and leaves the logo's note behind. Curves read from the panel, slightly blurred: `.71, 0, .29, 1` and `.36, 0, 0, 1`. | Seen |
| Colour curtain | A soft-edged field of colour comes down over the scene and becomes the next background. It uses the accent colour of the object it covers. Blur 20. | Said, [seen](https://www.youtube.com/shorts/lnMKRVVGsTQ) |
| Shrinking-mask exit | A whole wall of pictures is masked to a rectangle that gets smaller in five or six steps, with some blur, until it is a pill and the next scene shows | Said, [seen](https://www.youtube.com/shorts/rak3NT2NxXU) |
