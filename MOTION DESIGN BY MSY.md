# MOTION DESIGN BY MSY

A motion-design knowledge base. Researched on 30 and 31 December 2026, with the Apple UI chapter added on 1 January 2027.

## Contents

- [1. Introduction and purpose](#1-introduction-and-purpose)
- [2. Motion design fundamentals](#2-motion-design-fundamentals)
- [3. Apple UI animation principles](#3-apple-ui-animation-principles)
- [4. DNYX STUDIOS — VISUAL STYLE ANALYSIS](#4-dnyx-studios--visual-style-analysis)
- [5. GitHub motion-design skill research](#5-github-motion-design-skill-research)
- [6. Apple UI animation research](#6-apple-ui-animation-research)
- [7. Animation libraries and technologies](#7-animation-libraries-and-technologies)
- [8. Timing and easing reference](#8-timing-and-easing-reference)
- [9. Spring physics reference](#9-spring-physics-reference)
- [10. Micro-interaction library](#10-micro-interaction-library)
- [11. Page and screen transition library](#11-page-and-screen-transition-library)
- [12. Scroll animation techniques](#12-scroll-animation-techniques)
- [13. Typography animation techniques](#13-typography-animation-techniques)
- [14. Glass and depth effects](#14-glass-and-depth-effects)
- [15. Product showcase animation techniques](#15-product-showcase-animation-techniques)
- [16. Practical code examples](#16-practical-code-examples)
- [17. Performance optimisation](#17-performance-optimisation)
- [18. Accessibility and reduced motion](#18-accessibility-and-reduced-motion)
- [19. Recommended implementation workflows](#19-recommended-implementation-workflows)
- [20. Reusable animation recipes](#20-reusable-animation-recipes)
- [21. Source repository index](#21-source-repository-index)
- [22. Source documentation index](#22-source-documentation-index)
- [23. YouTube research index](#23-youtube-research-index)
- [24. DNYX Studios reference index](#24-dnyx-studios-reference-index)
- [25. Final motion-design rules for MSY](#25-final-motion-design-rules-for-msy)
- [26. VIDEO SHOTCRAFT — MASTER MOTION REFERENCE](#26-video-shotcraft--master-motion-reference)
- [27. APPLE UI KIT: current iPhone interface](#27-apple-ui-kit-current-iphone-interface)

---

# 1. Introduction and purpose

This is MSY's permanent motion-design reference. Read it before building any website, dashboard, app interface, landing page, product showcase, navigation, component, page transition or micro-interaction.

**The target feeling:** premium, minimal, smooth, cinematic, precise, responsive, elegant, modern, natural. The main taste reference is DNYX Studios (chapter 4), balanced by how Apple builds real interfaces (chapters 3 and 6).

**Avoid:** excessive bouncing, unnecessary spinning, random or flashy effects, template animations, motion without a purpose, and anything that hurts performance.

## 1.1 How to use this guide

1. Read **chapter 25** (the rules) and **chapter 8** (the tokens). They are enough for most work.
2. Decide the lane (section 2.2): is the user driving, or is the page telling a story?
3. Open the chapter for the job:

| Job | Chapters |
|---|---|
| Buttons, toggles, menus, toasts, loading | 10, 16 |
| Dialogs, sheets, page changes, shared elements | 11, 16 |
| Scroll pages | 12 |
| Headlines and text | 13 |
| Glass, shadow, depth | 14 |
| Launch page, product showcase or film | 4, 15, 20 |
| **A named video style** (such as `flying-words`), or any video effect described in words | 26 |
| **An iPhone-style screen**, Apple glass, the Dynamic Island, symbol animation | 27 |
| Choosing a library | 7 |
| Speed and accessibility | 17, 18 |
| Where something came from | 5, 21 to 24 |

4. Before delivery, run the checklists in 19.6 and 25.8.

## 1.2 How to read the evidence

- A link next to a claim is its source.
- `MSY synthesis` marks a conclusion made for this guide by combining sources.
- In chapter 4, **Said**, **Seen**, **Measured**, **Code** and **Translation** show how each point about DNYX is known.
- Durations and springs are researched starting points, not laws.

## 1.3 What was researched

| Area | Result |
|---|---|
| **GitHub** | 108 repositories: 45 index entries read in full, 40 mostly, 16 only partly (chapter 21). Includes Video ShotCraft, added at MSY's request. |
| **Apple** | Interface guidelines, developer documentation, conference talks and the code of apple.com pages (chapter 22 says how much of each was read) |
| **Video ShotCraft** | All 124 recipe cards and 150 styles catalogued with their official IDs (chapter 26) |
| **DNYX on YouTube** | All 36 long videos: 17 by transcript and frames, 18 by transcript only, 1 by frames only. 20 of 318 Shorts. |
| **DNYX portfolio** | All 9 films viewed from start to finish; the website's code read directly |
| **Code** | The ten examples in chapter 16 were run in Chrome; results are in 16.11 |

## 1.4 What could not be accessed

- **The YouTube address in the brief** (`@dynxstudios`) does not exist. The real channel is [@dnyxstudios](https://www.youtube.com/@dnyxstudios).
- **34 of the 54 selected Shorts were not watched.** YouTube refused some downloads with a "confirm you're not a bot" check, which was not bypassed, and time ran out for the rest. They are listed in chapter 23, and nothing about them is guessed from their titles.
- **Not every long video was both seen and read:** 18 are known from the transcript only and one from pictures only (chapter 23).
- **"Watched" means sheets of still frames plus the transcript**, not live playback with sound. Order, shape and layout are reliable. Exact easing is known only where chapter 4 says "Measured" or "Seen in the preset panel".
- **DNYX publishes no web code.** The films are made in After Effects, so every web version is a translation.
- **Video ShotCraft:** all 150 preview clips were viewed as still frames, not as live playback. Section 26.1 gives the details.
- **Not tested:** Safari, Firefox, real phones and screen readers. Snippets outside chapter 16 were not run.

---

# 2. Motion design fundamentals

## 2.1 What motion is for

Every animation must do at least one of these jobs. If it does none of them, remove it.

| Job | Question it answers | Example |
|---|---|---|
| **Feedback** | Did that work? | Button dips under the finger |
| **Continuity** | Where did it go? | Card grows into its detail page |
| **Hierarchy** | What matters first? | Headline lands, then the rest |
| **Explanation** | How does this work? | A product opens to show its parts |
| **Character** | Whose product is this? | One signature moment on a launch page |

The first three belong in any interface. The last two belong mostly on marketing pages.

## 2.2 The two lanes

This is the most important decision in the whole system. `MSY synthesis`

Nearly every disagreement between sources disappears once you ask **who is driving**: the user, or the story?

| | **Interface lane** | **Cinematic lane** |
|---|---|---|
| Who drives | The user clicked, typed or dragged | The page is telling a story |
| Where | Apps, dashboards, menus, forms | Heroes, launch pages, product showcases, videos |
| How often seen | Many times a day | Once |
| Duration | 100 to 400 ms | 500 to 1200 ms per move |
| Start of the curve | **Immediate** | May ease in |
| Travel | 4 to 16 px | 16 to 60 px, or a full camera move |
| Bounce | None, unless flicked | Slight, once per scene |
| Blur | 2 to 4 px, only to bridge two states | Up to 8 to 14 px, hiding a cut |
| Default easing | `cubic-bezier(.22, 1, .36, 1)` | DNYX curves (chapter 8) |
| Reference | Apple's system apps, DNYX's own website | DNYX's client videos, Apple's launch films |

> DNYX draws the same line. Their client videos are full of morphs, whips and camera moves. Their own [portfolio website](https://www.dnyxstudios.com/) uses 16 px fades, one library, no smooth scrolling and no bounce.

**Never bring a cinematic curve into the interface lane.** The curves DNYX uses for scene changes hardly move for the first quarter of their duration. In a video that reads as anticipation. After a click it reads as lag.

## 2.3 The frequency test

Before animating anything, ask how often one person will see it.

| Seen | Allow |
|---|---|
| 100+ times a day, or triggered by the keyboard | Nothing |
| Tens of times a day | Colour or opacity, 150 ms or less |
| Occasionally (menus, dialogs, toasts) | Standard interface motion |
| Rarely, or once | The cinematic lane |

This rule appears in several of the strongest skills ([emilkowalski/skills](https://github.com/emilkowalski/skills), [rossark](https://github.com/rossark0/rossark-motion-skill)) and matches Apple's advice to leave frequent interactions alone.

## 2.4 The building blocks

| Block | What it controls | Common mistake |
|---|---|---|
| **Duration** | How long | One duration for everything |
| **Easing** | How speed changes | Browser default `ease` |
| **Distance** | How far | 40 to 60 px on small elements |
| **Origin** | Where it grows from | Always the centre |
| **Order** | What moves first | Everything at once |
| **Overlap** | How much moves share time | Strict one-after-another |
| **Rest** | When nothing moves | No pause to read |

## 2.5 The classic principles, translated to interfaces

| Principle | In an interface |
|---|---|
| **Slow in, slow out** | Entrances decelerate. Scene changes ease both ways. |
| **Follow-through and overlap** | Container first, contents 30 to 70 ms later, label last |
| **Staging** | One moving subject at a time |
| **Anticipation** | Cinematic lane only. In an interface it feels like lag. |
| **Arcs** | Long diagonal moves curve slightly. Short ones go straight. |
| **Secondary action** | A shadow deepens as the card lifts |
| **Exaggeration** | Almost none. Premium means understatement. |
| **Squash and stretch** | Not on interface elements |
| **Solid drawing** | Corners keep their radius, text is never stretched |

## 2.6 What makes code look like it was made by a motion designer

Drawn from [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft), [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) and [transitions.dev](https://github.com/Jakubantalik/transitions.dev), and confirmed by my DNYX measurements:

1. **Asymmetric easing.** Quick launch, long settle.
2. **Overlap.** The next element starts before the previous one finishes, typically halfway through.
3. **Properties finish at different times.** Opacity completes first, then size, then position.
4. **Cause comes before effect.** The control moves, and its result follows about 60 to 130 ms later.
5. **Exits are shorter than entrances**, usually 60 to 70% of the time.
6. **Uneven gaps.** Small gaps inside a group, larger gaps between groups. Equal gaps sound like a roll call.
7. **Blur follows speed.** It is strongest at peak speed and zero at rest.
8. **Nothing stretches.** Resize the box, not a picture of the box.

## 2.7 Signs of generic, template motion

If you see these in your own work, fix them first.

- The same fade-up on every section
- Cards that lift *and* scale *and* glow on hover
- `transition: all 0.3s ease`
- Bouncy buttons
- Everything starting and ending on the same frame
- Elements growing from `scale(0)`
- Coloured glow behind cards, floating blurred blobs
- Parallax on every layer
- Loading screens that exist to show off a logo
- Letter-by-letter reveals on long sentences
- An endless floating or pulsing loop beside text people are reading

---

# 3. Apple UI animation principles

Apple's motion feels premium for reasons that are written down. Most of this chapter comes from one talk, [Designing Fluid Interfaces (WWDC 2018)](https://developer.apple.com/videos/play/wwdc2018/803/), given by the designers of the iPhone X gesture interface, plus the [Motion page of the Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/motion).

The central idea: an interface feels fluid when it behaves like an extension of the person using it. People change their minds constantly, so the interface must be able to respond at any moment. Frame rate alone does not give you this.

## 3.1 The eight principles

| # | Principle | What Apple says | What it means on the web |
|---|---|---|---|
| 1 | **Respond instantly** | People are extremely sensitive to latency. Look for delays everywhere: taps, presses, swipes. | Show feedback on `pointerdown`, not on `click`. No debounce before visual feedback. |
| 2 | **Allow interruption and reversal** | Thought and gesture happen in parallel. Any transition can be redirected midway. | Use CSS transitions or springs for anything a user can toggle. Avoid `@keyframes` there: keyframes restart from zero. |
| 3 | **Keep space consistent** | Things leave and return along the same path. | If a panel enters from the right, it exits to the right. |
| 4 | **Hint in the direction of travel** | The in-between state should grow toward the final state. | A pressed card scales slightly toward its expanded form. Origins point at the trigger. |
| 5 | **Light input, amplified output** | A small flick should carry its momentum into a large result. | Use release velocity and momentum projection (chapter 9). |
| 6 | **Soft boundaries** | Rubberband at the edges, and hand over smoothly between one tracker and the next. | Resist dragging past a limit. Never stop dead. |
| 7 | **Smooth frames** | If an object moves too far between frames it strobes, even at 60 fps. Motion blur or stretch hides this. | Limit travel per frame. Large fast moves need blur, a fade, or a shorter distance. |
| 8 | **Behaviour, not animation** | Think of a conversation between person and object, not a prescribed curve. | Prefer springs with a target over fixed timelines for interactive elements. |

## 3.2 When bounce is allowed

This is the most misunderstood part of the Apple style. Apple's guidance is to **start with no overshoot at all** (100% damping) and add bounce only when the gesture that caused the motion had momentum.

Apple's own example is the Now Playing screen in Music:

| Trigger | Momentum? | Damping | Bounce value |
|---|---|---|---|
| Tap the mini player to open | No | 100% | 0 |
| Swipe down to dismiss | Yes | 80% | 0.2 |

**MSY rule:** a click never bounces. A flick may. One exception: a small symbol may bounce once to confirm a result, as Apple's own do (27.9). The button around it stays still.

[Animate with springs (WWDC 2023)](https://developer.apple.com/videos/play/wwdc2023/10158/) gives the scale: 0 is the recommended default, about 0.15 feels brisker without looking bouncy, about 0.3 is visibly bouncy, and anything above about 0.4 is likely too exaggerated for interface elements.

## 3.3 Rules from the Human Interface Guidelines

- **Purpose first.** Do not add motion for its own sake. Excess motion distracts and can make people physically uncomfortable.
- **Short and precise beats prominent.** A brief animation tied exactly to the action conveys more than a big one.
- **Leave frequent interactions alone.** Avoid custom motion on things people do constantly.
- **Never make people wait.** Every animation can be cancelled, especially one they will see again.
- **Motion is never the only signal.** Pair it with text, colour, icon or sound.
- **Match the gesture.** If something slid down to appear, people expect to push it up to dismiss it.
- **Always include a press state.** Without one a button feels broken ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)).
- **Avoid sustained oscillation**, particularly near 0.2 Hz (one cycle every five seconds), and keep strong motion away from the edges of the view. This is visionOS guidance, but it applies to large ambient backgrounds too.

## 3.4 Why it feels premium: the short answer

1. **Nothing jumps.** Position *and* velocity stay continuous. A spring is the only common animation type that guarantees this when it is interrupted or follows a gesture.
2. **Endings are invisible.** Apple describes a stop so gradual that you cannot tell when it happened. That long tail is what "smooth" means here.
3. **Properties do not finish together.** When an iPhone app opens, position, scale, corner radius and opacity each use their own spring and their own start and end time. Uniform timing is what makes amateur work look flat.
4. **Things come from somewhere.** Menus open from their button, sheets spring from the element that was tapped, details zoom from their thumbnail.
5. **Restraint.** The resting state is quiet. Motion appears only when it explains something.
6. **Weight matches meaning.** Photos feel light and apps feel heavy, because Apple gives larger or more important objects more mass.
7. **One family.** Every movement in a product shares the same character, so people learn it once.

## 3.5 Teaching with motion

- Clip content at the edge of a scroller to show there is more.
- Raise a draggable element onto its own plane (shadow, slight lift). A switch knob does this.
- Make the button's animation match the gesture. In Safari the close button slides the tab left, which teaches the swipe.
- Use explicit instructions only for a gesture that is used repeatedly.

---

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

---

# 5. GitHub motion-design skill research

This chapter says which repositories are worth your time, what each one teaches, where they contradict each other and which side this guide takes. The full reading list, with file paths and what was only partly read, is in chapter 21.

Star counts and commits are from 30 December 2026. Stars measure popularity, not quality: some of the best sources here have fewer than 100.

## 5.1 Open these first

| If you are building | Open | Why this one |
|---|---|---|
| Any interface motion | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Decides *whether* to animate before it says how |
| Menus, dialogs, toasts, tabs, icon swaps | [transitions.dev](https://github.com/Jakubantalik/transitions.dev) | The most complete set of component states and values |
| React components with springs or shared elements | [motiondivision/ai-kit](https://github.com/motiondivision/ai-kit) | Written by Motion's own maintainers |
| A scroll-driven story page | [cinematic-ui](https://github.com/akseolabs-seo/cinematic-ui) and [brief2motion](https://github.com/qualixar/brief2motion) | One for pacing, one for budgets |
| A product sequence scrubbed by scroll | [open-3d-skills](https://github.com/Moh4696/open-3d-skills) | Smallest engine that does it properly |
| GSAP work | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | The maker's own rules |
| Apple-like web pages | [naplesblue/apple-design-skill](https://github.com/naplesblue/apple-design-skill) | Complete, restrained web numbers |
| Native SwiftUI or Liquid Glass | [YordiLorenzo/liquid-glass-skills](https://github.com/YordiLorenzo/liquid-glass-skills) | Labels every claim by how well it was checked |
| A DNYX-style product film in code | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) and [apple-motion](https://github.com/IskakovDamir/apple-motion) | Shot recipes, and measurements of Apple's own films |
| 3D products in the browser | [threejs-skills](https://github.com/CloudAI-X/threejs-skills) and [drei docs](https://github.com/pmndrs/drei) | Current API, sensible lighting |
| Reviewing finished work | [design-motion-principles](https://github.com/kylezantos/design-motion-principles) and [impeccable](https://github.com/pbakaus/impeccable) | The best audit methods |

## 5.2 Interface motion

### emilkowalski/skills
- **Teaches:** when to animate, exact values, how to choreograph a group, how to audit existing motion, and Apple's fluid-interface physics for the web.
- **Techniques:** scaling from the trigger, `clip-path` reveals, `@starting-style`, springs that inherit velocity, momentum projection, rubber-banding.
- **Tools:** CSS, WAAPI, Motion, Base UI.
- **Strengths:** concrete, consistent, and explains failures such as invisible elements that still take clicks.
- **Limitations:** little on scroll storytelling or cinematic pages.
- **Reuse:** the frequency test, the audit order, the gesture maths.
- **Apple relevance:** high.

### Jakubantalik/transitions.dev
- **Teaches:** motion tokens named by purpose, a component-by-state matrix, and rules for what never animates.
- **Techniques:** opacity plus one spatial cue, 2 to 3 px blur on swaps, separate open and close timings.
- **Tools:** plain CSS with a little JavaScript; adapters for Radix, shadcn and Base UI.
- **Strengths:** the widest interface coverage found, with quiet values (4 to 16 px of travel, scale of 0.96 or above).
- **Limitations:** no scroll work. Many recipes remove all motion for reduced-motion users even though its own rules say to keep the fade. The licence forbids redistributing it as a competing kit, so this guide borrows ideas and writes its own code.
- **Reuse:** purpose-named tokens and the state matrix.
- **Apple relevance:** high.

### jakubkrehel/make-interfaces-feel-better
- **Teaches:** the small finishing details: concentric corners, icon swaps, enter and exit pairs, tabular numbers.
- **Strengths:** short and immediately usable.
- **Limitations:** interface polish only.
- **Reuse:** icon-swap recipe, radius rule.
- **Apple relevance:** high.

### mirayavandiepen/transition-principles
- **Teaches:** one idea, very clearly: derive duration, travel and scale from the element's **size**.
- **Limitations:** overlays only.
- **Reuse:** "large surfaces scale less" (0.98 for a big dialog, 0.96 for a small menu).
- **Apple relevance:** high.

### motiondivision/motion and ai-kit
- **Teaches:** the real behaviour of the library, and when plain CSS is the better choice.
- **Techniques:** springs, layout and shared-element animation, exit animation, drag with momentum.
- **Strengths:** authoritative. The source settles arguments the documentation leaves open.
- **Limitations:** the library changed several times in 2026, so older articles about it are often wrong.
- **Reuse:** the default engine for component state in React.
- **Apple relevance:** high. Its `bounce` and `visualDuration` follow SwiftUI's model.

### emilkowalski/vaul and sonner
- **Teaches by example:** the reference web bottom sheet and the reference toast stack.
- **Limitations:** vaul's README says it is unmaintained. Use its numbers, not the package.
- **Reuse:** the sheet curve `(.32,.72,0,1)`, velocity-based dismissal, background scaling, stacked toast depth.
- **Apple relevance:** high.

### rossark0/rossark-motion-skill
- **Teaches:** making things feel alive without being busy. Its own phrase is "calm by default".
- **Tools:** React Native, SwiftUI; the method carries over to the web.
- **Reuse:** amplitudes for idle movement, and "opacity only to appear or disappear".
- **Limitations:** mostly about illustrated characters.
- **Apple relevance:** high.

## 5.3 Motion principles and art direction

### LottieFiles/motion-design-skill
- **Teaches:** purpose, personality types, attention budget, three-act timing, troubleshooting by symptom.
- **Strengths:** the best vocabulary for tone.
- **Limitations:** contradicts itself on stagger totals, and "always three layers" pushes towards too much motion for your style.
- **Reuse:** one hero per moment; stillness after a move; the "Premium" personality.
- **Apple relevance:** medium.

### luthfierlmbang/Fluke-Motion
- **Teaches:** two registers, product interface and award-style site. It is one of the sources behind this guide's two lanes.
- **Tools:** GSAP, Lenis, View Transitions.
- **Strengths:** real numbers for heroes, preloaders and route changes, and a warning about delaying the largest paint.
- **Limitations:** stagger values vary between its files.
- **Apple relevance:** medium.

### iart-ai/motion-design-skills
- **Teaches:** writing a short motion specification before animating, and translating After Effects graph-editor settings into numbers.
- **Reuse:** the specification template; the After Effects influence table, which helps when copying DNYX.
- **Limitations:** aimed at video.
- **Apple relevance:** high for its "Calm + Sharp" preset.

### JarvixGaby/motion-guide-skill
- **Teaches:** a gate that can answer "use motion", "reduce motion" or "no motion", plus 114 named patterns.
- **Strengths:** strong on honesty: no fake progress, no celebration before the work is done.
- **Limitations:** most entries have no timing.
- **Apple relevance:** medium.

### kylezantos/design-motion-principles
- **Teaches:** auditing through three designers' lenses, weighted by project type.
- **Strengths:** counts repeated clichés instead of just warning about them; finds elements that appear with no exit.
- **Limitations:** second-hand interpretation of those designers.
- **Reuse:** the gap analysis in chapter 19.
- **Apple relevance:** medium to high.

## 5.4 Apple design

### dickwu/apple-design-skill
- **Teaches:** building and auditing Apple-style interfaces from local copies of Apple's guidelines.
- **Strengths:** separates Apple's words from its own numbers; the best checklist for "where is glass wrong?".
- **Limitations:** its CSS switches off all motion for reduced-motion users; few spring values.
- **Apple relevance:** very high.

### naplesblue/apple-design-skill
- **Teaches:** apple.com-like marketing, app and editorial pages.
- **Reuse:** type scales, shadow ladder, a glass sheet that materialises, gentle reduced motion.
- **Limitations:** the numbers are observations of apple.com, not Apple's published rules.
- **Apple relevance:** very high for web.

### YordiLorenzo/liquid-glass-skills and heyparsadev/liquid-glass-skill
- **Teach:** SwiftUI glass, morphing, springs and reduced motion.
- **Strengths:** the first tags each claim by how it was checked; the second labels each value "Apple" or "suggested".
- **Limitations:** native only.
- **Apple relevance:** very high.

### jcm-developer/liquid-glass-components and xenitV1/liquid-glass-skill
- **Teach:** real refraction on the web, with fallbacks.
- **Strengths:** the first has well-tuned interaction constants and a log explaining each decision; the second states plainly which numbers Apple does not publish.
- **Limitations:** refraction works only in Chromium-based browsers; defaults are more playful than your brief.
- **Apple relevance:** high for the look.

### justinwetch/HIGAgentSkills
- **Teaches:** Apple's guidelines condensed by topic, with good visionOS coverage.
- **Reuse:** spatial comfort rules and the letter-spacing tables.
- **Limitations:** no web, no spring values.

### IskakovDamir/apple-motion
- **Teaches:** Apple's own recap films measured frame by frame: 6 films, 33,187 frames.
- **Strengths:** the only calibrated measurements of Apple footage found, and it reports its own bias.
- **Limitations:** recap films only, one author, small samples in places.
- **Reuse:** text entrance timing, share of still shots.
- **Apple relevance:** very high.

## 5.5 Cinematic and scroll websites

### akseolabs-seo/cinematic-ui
- **Teaches:** film grammar for interfaces: shot lists, cuts, where the eye travels, curves chosen by job.
- **Strengths:** the best source for pacing and holds.
- **Reuse:** scroll-length table, the "money frame" for reduced motion, contact-sheet review.
- **Limitations:** very long.
- **Apple relevance:** high.

### agiwhitelist/auteur
- **Teaches:** directing a site like a film: storyboard, one keyframe first, assets, then a test gate.
- **Reuse:** exactly **one peak scene**, and at most three motion families per site.
- **Limitations:** a few internal contradictions; says SplitText and MorphSVG are paid, which is out of date.
- **Apple relevance:** high.

### qualixar/brief2motion
- **Teaches:** 27 patterns, each with "use when", "not when", a budget and a reduced-motion version.
- **Strengths:** the most disciplined budgets and the best accessibility writing of this group.
- **Apple relevance:** high. Its motto is "smooth beats bouncy".

### Moh4696/open-3d-skills
- **Teaches:** scroll films, exploded views, transparent video, exact frame capture.
- **Reuse:** keyframes with holds, coarse-to-fine frame loading.
- **Apple relevance:** high.

### juliobsz/skills (awwwards)
- **Teaches:** award-style sites: Lenis and ScrollTrigger on one clock, sticky stages.
- **Reuse:** a sticky stage instead of a GSAP pin; one progress number driving everything.
- **Limitations:** default durations are long and need restraint.

### oil-oil/oil-motion and cth9191/scroll-world
- **Teach:** turning video or frame sequences into interactive motion.
- **Reuse:** the three separate decisions (who owns the background, which media format, who controls time); video settings for smooth scrubbing on phones.
- **Limitations:** the first is in Chinese; both assume paid AI video.

### s1gmamale1/apple-design-skills
- **Teaches:** how apple.com product pages are built, from a capture in May 2026, with each claim marked observed or inferred.
- **Key finding:** Apple's main hero is now a **video that plays once**. Scroll-scrubbed image sequences are the older pattern.
- **Limitations:** I did not re-check that capture.
- **Apple relevance:** very high.

### Schmandarine/web-motion-skill
- **Teaches:** record the page, lay the frames out on one sheet, name what is wrong, fix, record again.
- **Reuse:** that loop. It is step 6 of the workflow in chapter 19.
- **Limitations:** suggests stronger overshoot than your brief allows.

## 5.6 GSAP and smooth scrolling

### greensock/gsap-skills
- **Teaches:** correct GSAP usage in eight skills.
- **Strengths:** current API and cleanup rules.
- **Limitations:** recommends GSAP by default; says little about taste; a few default values differ from GSAP's own source.
- **Apple relevance:** medium.

### darkroomengineering/lenis, satus and tempus
- **Teach:** smooth scrolling on top of native scroll, and how that studio ships its own sites.
- **Worth knowing:** their own starter project dropped GSAP and moved to CSS reveals, sticky pins and short durations.
- **Reuse:** one frame loop in a fixed order.
- **Apple relevance:** high as an example of restraint.

### johnpolacek/animaxxing-skills
- **Teaches:** the full life of an animation in Next.js: every entrance has an exit, one owner per transform, content readable without JavaScript.
- **Strengths:** the deepest engineering in this group.
- **Limitations:** some effects are loud (glitch, elastic, scramble).

## 5.7 Craft and taste

### pbakaus/impeccable
- **Teaches:** design commands over one quality floor, with a dedicated motion reviewer.
- **Strengths:** the best guidance on *checking* motion.
- **Limitations:** tied to its own command-line tool.
- **Apple relevance:** high.

### Leonxlnx/taste-skill
- **Teaches:** marketing pages, measured against real sites (93 for reveals, 236 for hovers).
- **Strengths:** reports observed medians instead of opinions.
- **Reuse:** one held "moment" per page.

### kosta4a/tactile-design
- **Teaches:** interfaces that feel physical through crisp edges and small steps of tone.
- **Reuse:** elevation ladder, dark-mode rules, sheet physics.
- **Limitations:** for dense app interfaces, not cinematic pages.
- **Apple relevance:** high.

### Nutlope/hallmark
- **Teaches:** a full page-design method with 50 complete themes.
- **Reuse:** shadow recipes; at most three motion primitives per page.

### AThevon/genjutsu
- **Teaches:** agree an interaction idea first, build, then audit.
- **Reuse:** the clearest definition of a template tell: "a default the thesis never asked for".

### anthropics/skills (frontend-design)
- **Teaches:** choices that belong to the brief instead of defaults.
- **Key rule on motion:** one orchestrated moment beats scattered effects. "Fade-and-slide-up entrances on each section and hover transitions on every card are the generic default."
- **Reuse:** that rule, and its list of generic page looks to avoid.
- **Limitations:** almost no timing values.

### vercel-labs/web-interface-guidelines
- **Teaches:** MUST, SHOULD and NEVER rules for interfaces.
- **Reuse:** loading-state timings, interruptible motion.

## 5.8 Product films in code

These matter most for reproducing DNYX's videos without After Effects.

### Vincentwei1021/video-shotcraft
*Added at MSY's request and read by its own agent: all 124 shot cards, 19 supporting documents and the demo code of nine cards.*

- **Teaches:** how to turn a real product into a finished launch film: capture the real pages, pick shots from a library of 124 cards, storyboard, animate, sync to music, add sound, review frame by frame.
- **Techniques:** words that rise out of blur, a title that shrinks into a section label, a word that changes inside a fixed sentence, an interface that steps aside for the logo, a crane pull-back, a spotlight on one card, a before-and-after handle.
- **Tools:** Remotion, React, CSS 3D, SVG masks; a beat-detection library for music.
- **Principles:** one motion idea per shot. A technique leads only once per film. Important information rests after it lands. The look grows out of the product's own type and colours.
- **Approach:** every card gives a frame-by-frame timing table, what goes wrong if you change it, and the versions its author rejected.
- **Strengths:** the most exact "too fast" and "too slow" limits of any source here, and the best pre-production method.
- **Limitations:** it makes video, not live interface, so it has no rules for keyboard, touch or reduced motion. The numbers are tuned to one person's taste. In the second half of the library, about 15 of 59 cards are off-taste for MSY (slams, shakes, neon, glitch, spins), and some cards contradict themselves.
- **Reuse:** the film checklist (section 15.6) and recipes O to W in chapter 20.
- **Apple relevance:** high for structure, holds, light and camera, once the tone is calmed. For DNYX-style films it is the closest repository found. *(My judgement)*
- **The lesson worth remembering:** the author's first polish round added shadows, grain and better easing, and was judged clean but flat. The second round changed rhythm, type size, composition and colour. **Easing alone does not make a design premium.**

### Tejashmakwana/motionmaxxing
- **Teaches:** statistics from 53 short launch clips (about 4,288 moves).
- **Limitations:** its own notes list the limits: short clips, one rater. Faster than Apple.
- **Reuse:** the calmer half of its easing set.

### pritamux/ui-perspective-shots
- **Teaches:** filming a real interface on a tilted plane with depth of field.
- **Reuse:** one angle, one distance and one direction for the whole film.
- **Apple relevance:** high.

### NiazMorshed2007/reanimate and lovisdotio/motion2code
- **Teach:** copying an existing animation by measuring it, then comparing frames.
- **Reuse:** this is the method to use when you want to match a specific DNYX clip.

### howseen-ai, charlie947, kiselas and echris6
- **[claude-motion-design](https://github.com/howseen-ai/claude-motion-design):** spring formulas and motion blur for rendered films.
- **[motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills):** clean morph recipes: the shell moves first, the contents follow after half way.
- **[every-frame-is-code](https://github.com/kiselas/every-frame-is-code):** give each element a role (lead, support, ambient or still anchor) and write an event table before animating. Only two of its roughly 80 files were read, with long lines cut.
- **[motion-video-kit](https://github.com/echris6/motion-video-kit):** notes on 28 launch films; the idea of one persistent object carrying the story.

## 5.9 Three.js and 3D

| Repository | Take from it | Watch out for |
|---|---|---|
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | Current API, lighting, performance | General purpose, no art direction |
| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | Camera direction, glass optics, exposure | Advanced |
| [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max) | "Is the subject clear?" review checklist | Part of its data was not read |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) and [drei](https://github.com/pmndrs/drei) | Ready-made staging, lighting, scroll controls | One documented example runs faster on 120 Hz screens |
| [freshtechbro/claudedesignskills](https://github.com/freshtechbro/claudedesignskills) | Broad overview | Several outdated statements |

## 5.10 Where the sources disagree, and the ruling

These rulings are used everywhere in this guide. `MSY synthesis`

| Question | The split | Ruling |
|---|---|---|
| **Easing for exits** | Accelerate away, or ease out? | Ease out and shorter in interfaces. Accelerate only when something large leaves the screen in the cinematic lane. |
| **Press scale** | .80 to .99 | .97. Icon buttons .95, wide surfaces .99. |
| **Hover** | Lift, scale or colour | Colour or light first. An image may zoom to 1.03 inside its frame. |
| **Dialog duration** | 200 to 600 ms | 250 ms in, 180 ms out |
| **Stagger inside a menu** | Some do it | Don't. It looks like loading. |
| **Stagger between sections** | 30 to 100 ms | 60 ms, or 100 ms for hero elements |
| **Overshoot** | Everywhere, or never | Only after a flick, and once per scene in films |
| **Reduced motion** | Remove everything, or replace | Replace movement with a short fade |
| **Animating blur** | Banned, or encouraged | 2 to 4 px on small elements. Keep `backdrop-filter` values constant and fade the surface instead. |
| **Easing on scrubbed scroll** | `none`, or shaped | `none` for sequences and cameras |
| **Glass that grows or shrinks when pressed** | Both | Shrink solid buttons. Only floating glass controls may grow slightly. |

## 5.11 Errors found in popular repositories

Don't copy these. Each was checked against source code or worked out numerically by the reading agents.

| Claim | Reality |
|---|---|
| `cubic-bezier(.25,.1,.25,1)` is an "Apple HIG" or "couture" curve | It is the CSS keyword `ease` |
| Stiffness 300, damping 20 is "the Apple spring" | Its damping ratio is 0.58, much bouncier than Apple's defaults |
| Motion's default spring is 300/20 | Without options it is 100/10. For `x` and `y` with no transition it is 500/25. |
| "Damping 50 is critically damped at stiffness 300" | Critical damping there is 34.6 |
| SplitText and MorphSVG are paid | Every GSAP plugin is now free under GreenSock's own licence |
| `ScrollTrigger.matchMedia()` | Deprecated. Use `gsap.matchMedia()`. |
| `gsap.set(autoAlpha: 0)` followed by `gsap.from(autoAlpha: 0)` | Animates 0 to 0, so the element stays hidden |
| `var()` easing inside `@keyframes` | One repository measured Chromium ignoring it. Write the curve out there. |
| `THREE.Clock`, `RGBELoader` | Replaced by `THREE.Timer` and `HDRLoader` |
| `lerp(x, target, 0.1)` every frame | Runs faster on a 120 Hz screen. Include the elapsed time. |

## 5.12 Skills for Cursor, Codex, Windsurf, OpenClaw and Copilot

You asked for resources beyond Claude. The search covered them, and the result is thin:

- **Cursor:** the largest rule collection, [awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules), has 257 rules and none dedicated to animation. Fifteen mention it, mostly in one generic line.
- **GitHub Copilot:** [awesome-copilot](https://github.com/github/awesome-copilot) has a solid GSAP and Framer scroll skill. Its "premium frontend" skill pushes preloaders, custom cursors and grain, which goes against your brief.
- **Codex:** [pixel2motion](https://github.com/nolangz/pixel2motion) (logo reveals) and [line-art-animation](https://github.com/JDhruv14/line-art-animation) support it directly.
- **OpenClaw:** ClawHub lists motion skills, but their raw files returned 404. Only summaries were seen.
- **Windsurf:** no dedicated motion skill was found.

The good motion skills are now written in the shared `SKILL.md` format and work with any of these agents.

---

# 6. Apple UI animation research

Chapter 3 covers the principles. This chapter covers the specific techniques and how to rebuild them on the web.

## 6.1 What apple.com actually ships

I downloaded five Apple pages (home, iPhone, AirPods Pro 3, Vision Pro, MacBook Pro) on 30 December 2026 and analysed their 14 stylesheets. This is measured from Apple's production code, not taken from anyone's description of it. Counts include `-webkit-` duplicates, so read them as proportions.

**Easing: one curve does most of the work.**

| Curve | Share of all `cubic-bezier` uses | Used for |
|---|---|---|
| `cubic-bezier(.4, 0, .6, 1)` | 65% (316 of 487) | Navigation, menus, toggles, colour, general transitions |
| `cubic-bezier(0, 0, .2, 1)` | 20% (95) | Elements fading in |
| `cubic-bezier(.42, 0, .58, 1)` | 6% (31) | Same as the `ease-in-out` keyword |
| `cubic-bezier(.25, .1, .3, 1)` | 3% (13) | Some transforms |
| Curves that overshoot | under 2% (8) | Tiny accents, such as a live-video dot |

**Durations cluster tightly.** The most common are 240 ms, 400 ms, 100 ms, 500 ms, 250 ms, 300 ms and 320 ms, in that order. Very little lasts longer than half a second.

**Other measurements**

| Property | Finding |
|---|---|
| What is animated | Mostly `opacity`, then `transform`, then `background-color` |
| Glass navigation bar | `saturate(180%) blur(20px)` over `rgba(250,250,252,.8)` in light mode or `rgba(22,22,23,.8)` in dark mode |
| Navigation menu items | Start 4 to 8 px higher, fade and settle over 240 to 320 ms, **20 ms apart**, with 80 ms between groups |
| Menu backdrop | `opacity` and `backdrop-filter` together, 320 ms |
| Staggered product tiles | Rise 30 px, fade 0.9 s, move 0.7 s, 150 ms apart |
| Press state on media buttons | `transform: scale(.95)` with a colour change |
| Caption toggle | Knob and track 240 ms on the main curve |
| Large heading letter spacing | About `-0.022em` and `-0.016em` are the most common non-zero values |
| Shadows | Almost none. Depth comes from colour, blur and layering. |
| CSS springs (`linear()`) | None found |
| CSS scroll timelines | None found. Scroll effects run in JavaScript. |

**What this teaches.** Apple's *apps* use springs because they are touched. Apple's *website* uses short, calm, symmetrical curves because it is read. Copy the right one for the job: springs for controls and gestures, quiet curves for pages.

## 6.2 Transitions

### Shared element (matched geometry)
SwiftUI's [`matchedGeometryEffect`](https://developer.apple.com/documentation/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:)) links only the **frame** (position and size) of two views. How each view fades is a separate decision. The same split applies on the web:

| Job | Web tool |
|---|---|
| Move and resize the frame | Motion `layoutId`, GSAP Flip, or View Transitions |
| Cross-fade the contents | Opacity, slightly offset from the frame movement |
| Correct the corner radius | Animate `border-radius` with the frame, or it distorts |

### Zoom navigation
From [WWDC 2024](https://developer.apple.com/videos/play/wwdc2024/10145/): the tapped cell itself becomes the next screen, and it can be grabbed and dragged at any point during the transition. Use it when the user taps a large visual cell. Use a normal slide for text lists.

### Sheets and action menus
Since the 2025 redesign, action sheets [spring from the element that was tapped](https://developer.apple.com/videos/play/wwdc2025/356/) instead of rising from the bottom of the screen. On the web, set `transform-origin` to the trigger.

- A task that **interrupts** gets a dimmed background.
- A task that runs **in parallel** gets no dimming.
- A sheet dragged upward becomes more opaque and slightly larger, to show deeper focus.

### Modals
Use one only for a clear benefit, always show how to dismiss it, and never show two at once ([Modality](https://developer.apple.com/design/human-interface-guidelines/modality)).

### Being interrupted
- "Be ready for a new transition to start at any time." Apple tells developers not to block a tap because another transition is running ([WWDC 2024](https://developer.apple.com/videos/play/wwdc2024/10145/)). On the web: never disable buttons while something animates.
- When a finger lets go, the final spring continues at the finger's speed.

### Springs, phases or keyframes
From [Wind your way through advanced animations](https://developer.apple.com/videos/play/wwdc2023/10157/):

| Tool | Use it for | Web equivalent |
|---|---|---|
| **Spring** | Anything the user can change midway | Motion spring |
| **Phases** | A short sequence of whole states, such as a reaction | Motion variants, or a few chained steps |
| **Keyframes** | A fixed performance where each property has its own track | GSAP timeline, CSS `@keyframes` |

Apple compares keyframes to video clips: full control, but they cannot change direction gracefully. So keep them out of interactive parts. In Apple's map example, touching the map cancels the camera animation at once and hands control to the user. Do the same with any automatic tour or carousel.

A full second is too long for a change the user is waiting for, but fine for a quiet background effect.

## 6.3 Micro-interactions

| Element | Apple's behaviour |
|---|---|
| **Button** | Highlights on touch down. Commits on touch up. Sliding the finger off cancels; sliding back re-highlights. The tap area is larger than the visible shape. |
| **Toggle** | The knob sits on its own raised plane. In the current design it turns into clear glass while being moved. State must also be clear without colour. |
| **Slider** | The knob becomes a glass lens during interaction so the value beneath stays visible. |
| **Progress** | Determinate whenever possible, with an even pace. Never let it stop moving. Never swap a spinner for a bar partway through. |
| **Loading** | Show something immediately: placeholders first, then content. |
| **Touch target** | 44 × 44 pt by default, 28 × 28 pt minimum on iPhone and iPad ([Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)). |

## 6.4 Liquid Glass

Apple's current material, introduced in 2025. Sources: [Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/), [Materials](https://developer.apple.com/design/human-interface-guidelines/materials), [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).

**How it differs from glassmorphism.** Older blur effects *scatter* light. Liquid Glass *bends* it (Apple calls this lensing), so the edge of the shape is visible even when the glass is almost clear.

**Behaviour**
- It appears and disappears by changing how much it bends light, not by fading.
- It flexes and lights up from the point you touch.
- Its shadow gets stronger over text and weaker over plain backgrounds.
- Larger glass looks thicker: deeper shadow, stronger bending, softer blur.
- Nearby glass shapes merge like droplets when they come close enough.

**Rules**
1. Use glass for **controls and navigation only**, never for content such as cards in a list or tables. Apple's exceptions are switches and sliders while they are being moved, and clear widgets.
2. Never put glass on glass. App icon artwork is the exception.
3. Tint only the primary action.
4. Do not let content sit half behind a glass edge when the page is at rest.
5. Use the clear variant only over photos or video. If the media is bright, add a dark layer of about 35% opacity behind it.
6. Group nearby glass elements in one container. Glass cannot sample other glass, so separate pieces look inconsistent.
7. Use colour in glass and icons to carry meaning, "not just for visual effect" ([WWDC 2025](https://developer.apple.com/videos/play/wwdc2025/323/)).
8. Use few glass elements at once. Apple warns that many of them hurt performance, even in native apps.

**Concentric corners.** Inner radius = outer radius − padding. A 28 px card with 12 px padding needs 16 px inner corners. A mismatch here is one of the quickest ways to look unpolished.

## 6.5 Typography

- SF Pro is **tightest around 17 pt** (−26/1000 em) and opens up at both smaller and larger sizes: 0 at 12 pt, +14 at 28 pt, and 0 again from 80 pt ([Typography](https://developer.apple.com/design/human-interface-guidelines/typography)). These values belong to SF Pro. Other fonts, such as Inter, usually need *tighter* tracking as they get larger.
- Avoid giving text its own depth or 3D offset. Apple notes it becomes hard to read.
- The 2025 system uses bolder, left-aligned text at key moments such as alerts and onboarding.

## 6.6 Scrolling

- The tab bar can shrink while scrolling down and return when scrolling up, so content stays the main thing. Apple's tab bar page gives a different rule for its return: see 27.5 ([WWDC 2025](https://developer.apple.com/videos/play/wwdc2025/323/)).
- A sheet that is dragged to full height turns from glass to solid as it grows.
- The scroll edge effect is a soft blur where content meets floating controls. It replaces hard divider lines. Use one per view, and only where something floats.
- Large product pages combine short pinned scenes, image sequences and simple fades. Chapter 12 has the recipes.

## 6.7 Launch and onboarding

- A launch screen should look nearly identical to the first real screen. It is not a place for a logo animation.
- Onboarding should be quick, optional and interactive. Teach by letting people do the thing.

## 6.8 Reduced motion, as Apple defines it

The [Accessibility guidelines](https://developer.apple.com/design/human-interface-guidelines/accessibility) list what to change when Reduce Motion is on:

- Tighten springs so they do not bounce.
- Keep animation tied directly to the gesture.
- Do not animate depth (moving closer or farther).
- Replace slides on any axis with fades.
- **Do not animate into or out of blur.**

That last one matters here, because blur transitions are central to the DNYX style. Every blur transition in this document therefore needs a plain fade as its reduced-motion version.

---

# 7. Animation libraries and technologies

## 7.1 Quick decision guide

| You need | Choose |
|---|---|
| Hover, press, colour, simple enter and exit | **CSS** |
| React interface motion, gestures, layout changes, exit animations | **Motion** (formerly Framer Motion) |
| Long choreographed scenes, pinning, scrubbing, SVG morphing | **GSAP** |
| Page-to-page transitions, thumbnail to detail on navigation | **View Transitions API** |
| A small effect with no library allowed | **Web Animations API** |
| Smooth scrolling on a cinematic page | **Lenis** |
| A product the visitor can turn or configure | **React Three Fiber**, or **Three.js** without React |
| A fixed illustration made in After Effects | **Lottie** (dotLottie player) |
| An illustration that reacts to state | **Rive** |
| Logo draw-on, icons, diagrams | **SVG** with CSS or GSAP |

**Default MSY stack for a React site:** CSS for hover and press, Motion for everything stateful. Add GSAP only when there is a real scroll story. Add 3D only when the visitor can interact with it.

> DNYX's own website runs on Next.js, Tailwind and Motion. There is no GSAP, no Lenis and no WebGL in its shipped code.

**One owner per property.** Never let two libraries, or a library and a CSS transition, animate the same property on the same element.

## 7.2 Comparison at a glance

| | Springs | Scroll | Interruptible | Runs off the main thread | Added weight |
|---|---|---|---|---|---|
| **CSS** | Sampled with `linear()` | Native timelines | Transitions yes, keyframes no | Yes | None |
| **Motion** | **Native, best on the web** | Yes, no pinning | **Yes, keeps velocity** | Opacity, transform, filter | Medium |
| **GSAP** | None built in | **Best: pin, scrub, snap** | Yes, no velocity | No | Medium |
| **WAAPI** | Sampled with `linear()` | Native timelines | Manual | Yes | None |
| **View Transitions** | Sampled curve | No | Weak | Partly | None |
| **Lenis** | None | It *is* the scroll layer | n/a | No | Small |
| **Three.js / R3F** | Through helpers | Feed it a value | Yes, you write it | GPU, driven by main thread | Large |
| **Lottie** | Baked into the file | Map scroll to a frame | Pause, seek, reverse | Worker available | About 500 KB engine |
| **Rive** | Authored in the file | Built in | Yes, by state machine | GPU | Not published |
| **SVG** | Through its driver | Through its driver | Depends on driver | Rarely | None |

## 7.3 CSS transitions and animations

- **What it does:** moves properties between two values (transitions) or along keyframes (animations).
- **Best at:** hover, press, focus, colour, simple entrances, loops, and anything that must keep moving while the page is busy.
- **Strengths:** no download, smooth even when JavaScript is blocked, simplest to maintain.
- **Weaknesses:** no velocity, no exit animation when an element is removed from React, awkward for long sequences.
- **Timing:** duration plus easing, per property.
- **Springs:** sampled only (chapter 9).
- **Scroll:** `animation-timeline: scroll()` and `view()`. Wrap in `@supports`.
- **Complex interactions:** weak.
- **Performance:** the best option for transform and opacity.
- **Accessibility:** `@media (prefers-reduced-motion)`.
- **Choose it when** the motion has a clear start and end and no gesture behind it.

**Transitions or keyframes?** Use transitions for anything a user can reverse, because they continue from where they are. Keyframes restart from zero. Use keyframes for loops and one-shot effects.

**Modern CSS worth using**

| Feature | What it gives you |
|---|---|
| `@starting-style` | Entrance animation with no JavaScript |
| `transition-behavior: allow-discrete` | Exit animation for dialogs and popovers |
| `translate`, `scale`, `rotate` as separate properties | Different timing for each |
| `linear()` | Custom curves, including springs |
| `interpolate-size: allow-keywords` | Animate to `height: auto` (Chromium only so far) |

## 7.4 Motion for React (formerly Framer Motion)

- **What it does:** ties animation to React state.
- **Best at:** press, menus, dialogs, sheets, tabs, drag, reordering, card to detail.
- **Strengths:** real springs that keep velocity, `layoutId` shared elements, `AnimatePresence` exits, one switch for reduced motion.
- **Weaknesses:** bundle size, layout animation needs care, long timelines are less comfortable than in GSAP.
- **Timing:** springs for movement, short tweens for opacity and colour.
- **Scroll:** `whileInView`, `useScroll`, `useTransform`. Use CSS `sticky` for pinning.
- **Complex interactions:** strong. Drag, pan, press, reorder.
- **Performance:** opacity, transform, filter and clip-path can run off the main thread. Layout animation, drag and scroll-linked values cannot.
- **Accessibility:** `<MotionConfig reducedMotion="user">`. It must be switched on.
- **Choose it when** the site is React and motion depends on state, or can be interrupted or dragged.

**Setup that prevents most mistakes**

```tsx
"use client";
import { MotionConfig } from "motion/react";
import { spring } from "./motion-tokens";

export const MotionRoot = ({ children }: { children: React.ReactNode }) => (
  <MotionConfig reducedMotion="user"
    transition={{ ...spring.ui, opacity: { duration: 0.2, ease: "easeOut" } }}>
    {children}
  </MotionConfig>
);
```

**Traps**
- Install `motion`, import from `motion/react`. Do not also install `framer-motion`.
- Set `borderRadius` through `style`, not only in a class, or corners distort during layout animation.
- Use `layout="position"` on text so it does not stretch.
- Keep `<AnimatePresence>` mounted and put the condition *inside* it.
- `reducedMotion="user"` does not cover scroll-linked values, CSS animations or canvas. Handle those with `useReducedMotion()`.
- Inside a scrolling box, add `layoutScroll` to the box. Inside a `position: fixed` element, add `layoutRoot`. Otherwise layout animations start from the wrong place.
- Two components that push each other around but render separately need a shared `<LayoutGroup>`.
- Replace a `border` on a resizing element with a padded parent. Borders cannot be scale-corrected below 1 px.
- Add `scrollbar-gutter: stable` to the page, or everything shifts when the scrollbar appears.

Sources: Motion's own [transition](https://motion.dev/docs/react-transitions), [layout](https://motion.dev/docs/react-layout-animations) and [exit](https://motion.dev/docs/react-animate-presence) docs.

## 7.5 GSAP

- **What it does:** animates any value on precise timelines.
- **Best at:** sequenced scenes, pinned and scrubbed stories, split text, SVG drawing and morphing.
- **Strengths:** exact sequencing, control at runtime, works with any framework, all plugins now free.
- **Weaknesses:** runs on the main thread, needs disciplined cleanup, no real springs.
- **Timing:** seconds plus named eases. `power3.out` and `power4.out` suit this style.
- **Scroll:** ScrollTrigger is the strongest tool available.
- **Complex interactions:** Draggable, Observer, Flip.
- **Performance:** good if limited to transforms and a sensible number of triggers.
- **Accessibility:** use `gsap.matchMedia()`.
- **Choose it when** order and scroll choreography are the point.

**Licence:** free for commercial sites and apps, including former paid plugins such as SplitText and MorphSVG. It is **not** MIT. The [standard licence](https://gsap.com/community/standard-license/) restricts building no-code animation tools that compete with Webflow. Ordinary client websites are fine. I read this through a page summary, so check the page itself if you plan to build such a tool.

```tsx
gsap.registerPlugin(useGSAP, ScrollTrigger);

useGSAP(() => {
  const mm = gsap.matchMedia();
  mm.add("(prefers-reduced-motion: no-preference)", () => {
    gsap.from(".item", { opacity: 0, y: 16, duration: 0.6, ease: "power3.out", stagger: 0.08,
      scrollTrigger: { trigger: root.current, start: "top 85%", once: true } });
  });
}, { scope: root });   // everything created here is cleaned up on unmount
```

## 7.6 Web Animations API

- **What it does:** the browser's own keyframe engine, controlled from JavaScript.
- **Best at:** short effects where no library is allowed.
- **Strengths:** no download, can run off the main thread, can play, pause, reverse and seek.
- **Weaknesses:** no springs, no velocity, no layout or exit helpers.
- **Timing:** duration and easing, per animation or per keyframe.
- **Scroll:** accepts native scroll timelines where supported.
- **Complex interactions:** weak.
- **Accessibility:** nothing automatic. Check the media query yourself.
- **Choose it when** you need one or two controlled effects on a page with no framework.

```js
export function enter(el, { y = 16, ms = 600, easing = "cubic-bezier(.22,1,.36,1)" } = {}) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) y = 0;
  return el.animate(
    [{ opacity: 0, transform: `translateY(${y}px)` }, { opacity: 1, transform: "none" }],
    { duration: ms, easing, fill: "backwards" }
  ).finished;
}
```

## 7.7 View Transitions API

- **What it does:** takes a picture of the old state, shows the new one, and animates between them.
- **Best at:** page navigation and thumbnail to detail.
- **Strengths:** no download, works between real pages, an element can escape its container, old and new content never coexist for screen readers.
- **Weaknesses:** the page freezes briefly while updating, text that changes size can ghost, and scrolling during the change throws elements off. Interrupting it snaps to the end before the next one starts.
- **Clicks during the transition:** Motion's docs say the overlay [blocks them](https://motion.dev/docs/react-layout-animations). MDN describes the new view as [live and interactive](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using). Keep it under 400 ms and the question hardly matters.
- **Timing:** CSS on pseudo-elements. Default 0.25 s `ease`.
- **Springs:** none. Use `linear()`.
- **Scroll:** no.
- **Complex interactions:** no.
- **Accessibility:** turn it off or reduce to a fade with a media query.
- **Choose it when** the user is navigating. If they may change their mind midway, use Motion's `layoutId`.

```css
@view-transition { navigation: auto; }              /* opt in on both pages */
::view-transition-group(*) { animation-duration: 400ms; animation-timing-function: cubic-bezier(.22,1,.36,1); }
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
}
```

- Every `view-transition-name` must be unique on the page, or the transition is skipped.
- Safari already animates swipe-back. Check `event.hasUAVisualTransition` and skip yours, or people see two.

## 7.8 Lenis

- **What it does:** smooths wheel scrolling on top of native scrolling.
- **Best at:** marketing pages where canvas and page content must move together.
- **Strengths:** small, MIT licensed, `position: sticky` still works.
- **Weaknesses:** a permanent frame loop, trouble with nested scrolling and iframes.
- **Timing:** exponential smoothing, `lerp: 0.1` by default.
- **Springs:** none. **Complex interactions:** none beyond scroll control.
- **Accessibility:** current versions respect reduced motion by default.
- **Choose it when** scroll feel is part of the design. Never for dashboards or apps. Setup is in chapter 12.

## 7.9 Three.js and React Three Fiber

Both draw real 3D. **React Three Fiber** (R3F) is Three.js written as React components, usually with the `drei` helper library.

| | Three.js | React Three Fiber |
|---|---|---|
| Best use | One bespoke scene, no React | Product viewers and configurators inside a React app |
| Strengths | Full control, least overhead | Components, loading, clean-up, ready-made studio lighting |
| Weaknesses | You write resizing, loading and disposal | You need to know both; careless re-renders are slow |
| Timing | Your own frame loop | `useFrame((state, delta) => …)` |
| Springs | None built in | Through `maath` or React Spring |
| Scroll | Feed it a progress value | Same, or drei's `ScrollControls` |
| Complex interactions | You write hit testing | Pointer events on objects |
| Performance | Limited by the GPU | The same, if movement goes through refs |
| Accessibility | Canvas is invisible to screen readers; add real HTML | Same |

**When 3D is worth it**

| Situation | Use |
|---|---|
| The visitor turns, opens or configures the product | Real-time 3D |
| A fixed cinematic path | Video or an image sequence |
| Card tilt or layered depth | CSS 3D transforms |

If nothing changes when the visitor acts, do not ship live 3D.

**Budget for one product hero** (`MSY synthesis`, from the strict end of the sources): under 100 draw calls, 300,000 triangles and a 2 MB model; pixel ratio capped at 2; one transparent glass material; one shadow-casting light; rendering paused when off screen.

## 7.10 Lottie

- **What it does:** plays vector animation exported from After Effects.
- **Best at:** icon animations, empty states, onboarding art.
- **Strengths:** the designer controls the motion; one file works on web, iOS and Android.
- **Weaknesses:** fixed timing, no live physics, some After Effects features do not export, engine about 500 KB.
- **Timing:** authored frames.
- **Springs:** baked in. **Scroll:** map progress to a frame. **Complex interactions:** dotLottie state machines.
- **Performance:** use the dotLottie player, freeze off screen, avoid many masks.
- **Accessibility:** it draws to a canvas, so add your own label and check reduced motion before autoplay.
- **Choose it when** the motion is made by a designer and does not depend on live input.

## 7.11 Rive

- **What it does:** plays interactive vector scenes with built-in state machines.
- **Best at:** one object that reacts to input, such as an unusual toggle or a character.
- **Strengths:** responds in real time, state logic lives in the file.
- **Weaknesses:** a separate design tool to learn; free exports show a short Rive splash.
- **Timing and springs:** authored in the file. **Scroll:** supported inside the file.
- **Accessibility:** canvas, so label it.
- **Choose it when** the graphic must respond to state. For a fixed loop, Lottie or CSS is simpler.

## 7.12 SVG

- **What it does:** draws, morphs and masks shapes that stay sharp at any size.
- **Best at:** logos, icons, line drawings, charts.
- **Strengths:** tiny, styleable, part of the page.
- **Weaknesses:** filters are slow, morphing needs matching point counts.
- **Timing, springs, scroll:** inherited from whatever drives it: CSS, Motion or GSAP.
- **Accessibility:** add a `<title>`, or `aria-hidden="true"` if decorative.
- **Choose it when** the shape itself is the subject.

```css
/* Draw a line on. Add pathLength="1" to the <path>. */
.draw { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 900ms cubic-bezier(.65,0,.35,1) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
```

## 7.13 Browser support

Checked on 30 December 2026 in the [web features explorer](https://web-platform-dx.github.io/web-features-explorer/). Check again before relying on any of these. The numbers are the first version with support.

| Feature | Chrome | Firefox | Safari | How to treat it |
|---|---|---|---|---|
| `linear()` easing (CSS springs) | 113 | 112 | 17.2 | Safe. Keep a `cubic-bezier` fallback before it. |
| `@starting-style` | 117 | 129 | 17.5 | Safe for entrances. Without it, things simply appear. |
| View transitions, same page | 111 | 144 | 18 | Enhancement. Always check that the function exists. |
| View transitions, between pages | 126 | 162 (8 December 2026) | 18.2 | Enhancement. Very new in Firefox. |
| Scroll-driven animations | 115 | 159 (27 October 2026) | 26 | Enhancement. Wrap in `@supports`. |
| `interpolate-size` (animate to `auto`) | 129 | no | no | Chrome only. Use the grid-rows trick instead. |
| `sibling-index()` (stagger in CSS) | 138 | 154 | 26.2 | Enhancement. Use `--i` for now. These three numbers come from a repository, not from the explorer. |

**One known gap:** Firefox plays the entrance of a `<dialog>` or popover animated with `allow-discrete`, but skips its exit. The element still closes.

```css
/* The pattern: a still page by default, movement only where it is supported and wanted. */
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% entry 60%; }
  }
}
```

---

# 8. Timing and easing reference

These are researched starting points, not rigid rules. Start here, then adjust by eye.

## 8.1 The MSY motion tokens

Copy this block into every project.

```css
:root {
  /* ---------- Interface lane: the user is waiting ---------- */
  --ease-out:   cubic-bezier(.22, 1, .36, 1);   /* default for all interface movement */
  --ease-fade:  cubic-bezier(0, 0, .2, 1);      /* opacity and colour arriving */
  --ease-swap:  cubic-bezier(.4, 0, .6, 1);     /* two things trading places */
  --ease-sheet: cubic-bezier(.32, .72, 0, 1);   /* sheets and drawers */

  --t-press: 80ms;     --t-release: 150ms;
  --t-hover-in: 120ms; --t-hover-out: 200ms;
  --t-tip-in: 150ms;   --t-tip-out: 80ms;
  --t-menu-in: 220ms;  --t-menu-out: 150ms;
  --t-dialog-in: 250ms; --t-dialog-out: 180ms;
  --t-sheet-in: 400ms; --t-sheet-out: 250ms;
  --t-toast-in: 350ms; --t-toast-out: 250ms;
  --t-swap: 250ms;

  /* ---------- Cinematic lane: the page is telling a story ---------- */
  --cine-enter: cubic-bezier(0, .81, .21, 1);   /* DNYX "In": arrives fast, settles long */
  --cine-exit:  cubic-bezier(.8, 0, 1, .21);    /* DNYX "Out": leaves accelerating */
  --cine-move:  cubic-bezier(.8, 0, .22, 1);    /* DNYX "Tight S": morphs, camera */
  --cine-drift: cubic-bezier(.6, 0, .4, 1);     /* DNYX "S-Curve": slow push and drift */

  --t-reveal: 600ms;   --t-hero: 800ms;   --t-scene: 1000ms;
  --stagger: 60ms;     --stagger-hero: 100ms;

  /* ---------- Distances ---------- */
  --d-small: 4px; --d-medium: 8px; --d-large: 16px; --d-section: 24px;

  /* ---------- Scale and blur ---------- */
  --scale-press: .97; --scale-press-icon: .95; --scale-enter: .97; --blur: 2px;
}
```

**Where they come from**

| Token | Source |
|---|---|
| `--ease-out` | Used on DNYX's own website for its navigation morph, and the default in transitions.dev |
| `--ease-fade`, `--ease-swap` | apple.com, together 85% of its custom easings |
| `--ease-sheet` | vaul and Ionic. Widely described as the iOS sheet curve. I found no Apple source for that claim. |
| `--cine-*` | Read from DNYX's easing presets, visible on screen in [this tutorial](https://www.youtube.com/watch?v=f5E_lr2bRcM) |
| Durations | `MSY synthesis` across Apple's CSS, DNYX's site and the skills in chapter 5 |

## 8.2 Duration ranges

| Type | Range | Default | Notes |
|---|---|---|---|
| **Button press** | 80 to 120 ms down, 150 to 200 up | 80 / 150 | Feedback must start within one frame |
| **Hover** | 100 to 200 ms | 120 in, 200 out | Slower out feels calmer |
| **Tooltip** | 125 to 200 ms | 150 | Delay the first one. Neighbours appear instantly. |
| **Menu, popover** | 150 to 250 ms | 220 in, 150 out | |
| **Toggle, tab, icon swap** | 200 to 300 ms | 250 | |
| **Dialog** | 200 to 350 ms | 250 in, 180 out | |
| **Sheet, drawer** | 300 to 500 ms | 400 in, 250 out | Large distance needs more time |
| **Toast** | 250 to 400 ms | 350 in, 250 out | |
| **Page transition** | 200 to 500 ms | 400 | Plain cross-fades: 150 to 200 |
| **Element entrance on scroll** | 400 to 800 ms | 600 | |
| **Hero, each element** | 600 to 900 ms | 800 | Everything done within 1.5 s |
| **Loading indicator** | 700 to 1000 ms per turn | 700 | Always linear |
| **Product showcase move** | 500 to 1200 ms | 1000 | |
| **Number counting up** | 600 to 1800 ms | 1200 | DNYX's site uses 1800 |

**Rules**
- **Exit = 60 to 70% of the entrance.** The user has already decided to leave.
- **Bigger distance or bigger object, longer time.** Not in proportion: twice the distance needs roughly 1.3 times the duration.
- **If in doubt, make it shorter.** If it then looks abrupt, change the easing before adding time.

## 8.3 Easing families

| Easing | Speed | Use for | Avoid for |
|---|---|---|---|
| **Ease-out** | Fast, then slows | Anything arriving. Any reply to the user. | |
| **Ease-in** | Slow, then fast | Things leaving the screen for good, in the cinematic lane | Interface feedback: it feels like lag |
| **Ease-in-out** | Slow, fast, slow | Moving between two visible places. Swaps. Camera. | Small, quick feedback |
| **Linear** | Constant | Spinners, marquees, scroll-scrubbed animation, colour in very short fades | Movement. Looks mechanical. |
| **Overshoot** | Passes the target, returns | One small accent, such as a badge or a check mark | Panels, text, menus |
| **Spring** | Physical | Anything touched or interrupted (chapter 9) | Opacity, colour |

### Reading a cubic Bézier

`cubic-bezier(x1, y1, x2, y2)` has two handles.

- **First handle** controls the start. `0, 1` or similar leaves instantly. `.8, 0` waits before moving.
- **Second handle** controls the end. `x2` near 0 gives a long, soft landing.
- A `y` value above 1 overshoots.

| Curve | Done after 10% | 25% | 50% | Character |
|---|---|---|---|---|
| `ease` (browser default) | 9% | 41% | 80% | Generic |
| `(.22, 1, .36, 1)` | 40% | 76% | 96% | Immediate, soft landing |
| `(.4, 0, .6, 1)` | 2% | 14% | 50% | Calm and even |
| `(.18, 0, .15, 1)` | 12% | 50% | 84% | After Effects "snappy" look |
| `(.8, 0, .22, 1)` | 1% | 5% | 46% | Waits, then moves decisively |

This table is why lanes matter. After 25% of its time, `--ease-out` is three quarters done. `--cine-move` has barely started.

## 8.4 After Effects to CSS

DNYX and most motion designers describe easing as *influence*. With no velocity at either end:

```
influence out = a%, influence in = b%   →   cubic-bezier(a/100, 0, 1 − b/100, 1)
```

| After Effects | CSS |
|---|---|
| Easy Ease, 33 / 33 | `cubic-bezier(.33, 0, .67, 1)` |
| Snappy, 18 / 85 | `cubic-bezier(.18, 0, .15, 1)` |
| Strong S, 80 / 80 | `cubic-bezier(.8, 0, .2, 1)` |

The formula is derived from how both systems define the curve, not from a published source. "Easy Ease" on its own is a starting point. DNYX always adjusts it.

> **Naming trap.** After Effects users call an entrance curve "In" (the object comes *in*). CSS calls the same shape ease-**out**. DNYX's preset named "In" is a CSS ease-out.

## 8.5 Staggering

| Context | Gap | Limit |
|---|---|---|
| Full-screen navigation links (never dropdown menus) | 20 to 30 ms | 6 items |
| List rows | 30 to 60 ms | Under 300 ms in total |
| Cards in a grid | 60 to 80 ms | Under 500 ms in total |
| Hero elements | 80 to 100 ms | 4 or 5 items |
| Words in a headline | 40 to 80 ms | About 8 words |
| Parts inside a morph | 30 to 70 ms | |

- apple.com staggers navigation items by **20 ms**.
- In DNYX's morphs, siblings follow each other by about 2 frames, or **67 ms**.
- A flowing list needs overlap: each item's duration should be 2 to 3 times the gap.
- Never stagger a list the user is waiting to use, such as search results.

## 8.6 Measuring someone else's animation

Frame-by-frame measurement under-reads duration, because a strongly eased move spends much of its time almost still. A tested correction from this research:

```
real duration ≈ measured visible duration ÷ visible share
```

| Curve type | Visible share |
|---|---|
| Easy Ease | 0.97 |
| Strong S, `(.8, 0, .2, 1)` | 0.62 |
| Soft ease-out, `(.22, 1, .36, 1)` | 0.52 |
| Expo ease-out, `(.16, 1, .3, 1)` | 0.42 |

So a move that visibly lasts 300 ms with a soft ease-out was probably set to about 600 ms.

---

# 9. Spring physics reference

## 9.1 What a spring is, and why it beats a curve for interaction

A duration-based curve is a recording. It plays the same way every time, and if you interrupt it, the object's speed drops to zero before the next recording starts. A spring is a rule: "pull this object to its target". It keeps the current position **and** the current velocity, so you can change the target at any moment and nothing jumps. That is why Apple uses springs for everything that can be touched.

| Term | Meaning | Raise it and… |
|---|---|---|
| **Stiffness** (tension) | How hard the spring pulls | faster, sharper |
| **Damping** (friction) | How strongly movement is resisted | less bounce, then sluggish |
| **Mass** | How heavy the object is | slower to start *and* to stop |
| **Damping ratio** | Damping relative to the "just no bounce" point | 1 = no overshoot; below 1 = overshoot |
| **Overshoot** | How far it passes the target before returning | |
| **Perceptual duration** | When it *feels* finished | |
| **Settling duration** | When it is mathematically still, always longer | |

**Do not design with stiffness and damping.** Apple moved its own designers to two numbers, *duration* and *bounce*, because stiffness, damping and mass all affect each other ([Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/)). Use the same two numbers and let the library convert.

## 9.2 The MSY spring tokens

`MSY synthesis`, built from Apple's guidance, Motion's source code and measurements of DNYX's work.

| Token | Use for | Motion settings | Stiffness / damping | Overshoot | Settles in |
|---|---|---|---|---|---|
| **press** | Button press, icon nudge, checkbox | `visualDuration: 0.2, bounce: 0` | 685 / 52.4 | none | 284 ms |
| **ui** | Menus, tabs, toggles, popovers | `visualDuration: 0.3, bounce: 0` | 305 / 34.9 | none | 426 ms |
| **surface** | Cards expanding, layout shifts, dialogs | `visualDuration: 0.4, bounce: 0` | 171 / 26.2 | none | 568 ms |
| **sheet** | Sheets and drawers | `visualDuration: 0.42, bounce: 0.1` | 155 / 22.4 | 0.15% | about 440 ms |
| **flick** | Anything thrown by a finger | `visualDuration: 0.375, bounce: 0.2` | 195 / 22.3 | 1.5% | 517 ms |
| **morph** | Showcase morphs, once per scene | `stiffness: 210, damping: 21` | 210 / 21 | 3.7% | 490 ms |
| **morph-pop** | Video-style hero moment only | `stiffness: 210, damping: 14` | 210 / 14 | 17.7% | 775 ms |

`morph-pop` matches the 17% width overshoot measured in DNYX's [shape morphing tutorial](https://www.youtube.com/watch?v=wNBb8iGc_4E). It looks great once in a launch video. In a product interface it breaks the "no excessive bouncing" rule, so use `morph` instead.

```ts
// motion-tokens.ts  (Motion 12+)
export const spring = {
  press:   { type: "spring", visualDuration: 0.2,   bounce: 0 },
  ui:      { type: "spring", visualDuration: 0.3,   bounce: 0 },
  surface: { type: "spring", visualDuration: 0.4,   bounce: 0 },
  sheet:   { type: "spring", visualDuration: 0.42,  bounce: 0.1 },
  flick:   { type: "spring", visualDuration: 0.375, bounce: 0.2 },
  morph:   { type: "spring", stiffness: 210, damping: 21 },
} as const;
```

## 9.3 Choosing bounce

| Bounce | Feels like | Use when |
|---|---|---|
| **0** | Smooth, certain | Default. Every tap, click and key press. |
| 0.1 to 0.15 | Brisk, not visibly bouncy | Sheets, playful but professional moments |
| 0.2 | A light settle | Released after a drag or flick |
| 0.3 | Clearly bouncy | Rare celebration |
| 0.4 and up | Exaggerated | Avoid in interfaces |

**The momentum rule:** things that were *thrown* may overshoot. Things that were *tapped* may not.

**Who caused it matters too.** In [Explore SwiftUI animation](https://developer.apple.com/videos/play/wwdc2023/10156/), Apple uses a livelier spring when the person taps an item and a calmer one when the app selects it by itself. In the same example the shadow gets a calmer spring than the scale.

## 9.4 Converting between systems

```
stiffness = (2π / duration)²                    with mass = 1
damping   = 4π (1 − bounce) / duration          for bounce ≥ 0
damping   = 4π / (duration (1 + bounce))        for bounce < 0
```

I checked this against both examples in Apple's [Spring documentation](https://developer.apple.com/documentation/swiftui/spring): duration 0.5 with bounce 0.3 gives 157.9 / 17.6, and it matches.

| From | To Motion |
|---|---|
| SwiftUI `.smooth(duration: 0.5)` | `visualDuration: 0.417, bounce: 0` |
| SwiftUI `.snappy` | `visualDuration: 0.417, bounce: 0.15` |
| SwiftUI `.bouncy` | `visualDuration: 0.417, bounce: 0.3` |
| `response`, `dampingFraction` | `visualDuration: response / 1.2, bounce: 1 − dampingFraction` |

> **Trap 1.** Motion's `visualDuration` is Apple's duration divided by 1.2 (confirmed in Motion's source). Copying "0.5" from SwiftUI into Motion's plain `duration` gives a noticeably faster spring, and one that always starts from rest: Motion's docs say a `duration` spring [ignores velocity](https://motion.dev/docs/react-transitions), while a `visualDuration` spring keeps it. **Always use `visualDuration`.**
>
> **Trap 2.** Motion's untouched defaults bounce: about 16% overshoot for `type: "spring"` and 12% for `x` and `y`. If you never set a transition, your interface will not feel like Apple's. Set one globally with `MotionConfig`.

**Weight from size.** For layout animations, Motion accepts `mass: "auto"`. Large elements then move with more weight than small ones, with the same amount of bounce. Use it when several cards of different sizes rearrange together.

```ts
export const fromSwiftUI = (duration = 0.5, bounce = 0) =>
  ({ type: "spring", visualDuration: duration / 1.2, bounce }) as const;
```

## 9.5 Springs in plain CSS

CSS has no springs, but `linear()` can replay a sampled one. Every no-bounce spring has the *same shape*, so one curve plus different durations covers three tokens.

```css
:root {
  /* bounce 0: use with 284ms (press), 426ms (ui), 568ms (surface) */
  --spring: linear(0, .039, .128, .238, .351, .458, .554, .638, .708, .767, .815, .854,
    .885, .91, .93, .946, .958, .968, .975, .981, .985, .989, .991, .993, 1);
  /* bounce 0.2: use with 517ms */
  --spring-flick: linear(0, .038, .131, .25, .377, .5, .611, .708, .789, .853, .904, .942,
    .97, .989, 1.002, 1.009, 1.013, 1.015, 1.015, 1.014, 1.012, 1.01, 1.008, 1.007, 1);
  /* 3.7% overshoot: use with 490ms */
  --spring-morph: linear(0, .038, .131, .252, .384, .514, .633, .736, .822, .891, .943, .981,
    1.007, 1.024, 1.033, 1.036, 1.036, 1.034, 1.029, 1.025, 1.02, 1.015, 1.011, 1.008, 1);
}
.popover { transition: transform 426ms var(--spring), opacity 200ms ease-out; }
```

- The CSS duration is the **settling** time, so it is longer than the time you designed for.
- It looks like a spring but is still a recording. Interrupting it loses velocity. Never use it to finish a drag.
- Put a `cubic-bezier` declaration before it for browsers without `linear()` (Safari before 17.2).

## 9.6 Gestures: handing velocity to a spring

This is what separates a draggable sheet that feels like iOS from one that feels like a website.

1. **Track 1:1** while the finger is down. No spring, no easing. Keep the offset between the finger and the object's origin.
2. **Wait about 10 px** before deciding it is a drag. This is Apple's hysteresis value.
3. **Measure velocity from the last ~100 ms**, not from the whole gesture.
4. **Project** where the object would coast to, and choose the target from *that* point.
5. **Pass the velocity** into the spring.
6. **Rubberband** past the limits instead of stopping.

```js
// velocity in px/s. 0.998 matches normal iOS scroll deceleration; 0.99 stops sooner.
const project = (pos, v, d = 0.998) => pos + (v / 1000) * d / (1 - d);
const nearest = (p, stops) => stops.reduce((a, b) => (Math.abs(b - p) < Math.abs(a - p) ? b : a));
const rubber  = (over, size, k = 0.55) => (over * size * k) / (size + k * Math.abs(over));

// on release
const target = nearest(project(y.get(), velocity.y), snapPoints);
animate(y, target, { type: "spring", visualDuration: 0.375, bounce: 0.2, velocity: velocity.y });
```

At 1000 px/s, `project` adds about 500 px of coasting with 0.998 and about 100 px with 0.99.

> The projection idea is Apple's (WWDC 2018). The constants 0.998 and 0.55 come from the iOS developer community. They are widely used, but I did not find them in an Apple source.

**Dismissing a sheet.** [vaul](https://github.com/emilkowalski/vaul) closes when speed exceeds 0.4 px/ms or the sheet has been dragged 25% of its height. Those are good starting values.

## 9.7 Common spring mistakes

| Mistake | Fix |
|---|---|
| Leaving library defaults | Set tokens globally |
| Bounce on opacity or colour | Use a short ease-out. Opacity cannot go past 1. |
| Waiting for the spring to settle before allowing input | Unlock at the perceptual duration, or never lock at all |
| One spring for every property | Let opacity finish early and position land last |
| Adding damping to fix a slow spring | Shorten the duration instead |
| Springs on scroll-scrubbed values | Use damping once, not a spring on top of smooth scrolling (chapter 12) |

---

# 10. Micro-interaction library

Every value uses the tokens from chapter 8. Most rows combine [transitions.dev](https://github.com/Jakubantalik/transitions.dev), Apple's guidance and DNYX's site. Full code for the main ones is in chapter 16.

## 10.1 What makes a micro-interaction feel premium

1. **Tiny changes.** Scale from 0.96 to 0.99. Travel of 4 to 16 px.
2. **It answers instantly.** Something changes on the first frame after contact.
3. **Exit is quieter than entrance.** Shorter, with less movement.
4. **Nothing around it moves.** A button keeps its width while loading.
5. **Two states bridge with 2 to 3 px of blur** instead of flickering between two images.
6. **Steps inside one interaction are ordered.** The box fills, *then* the tick draws.

## 10.2 Recipes

| Interaction | Properties | In | Out | Start values |
|---|---|---|---|---|
| **Button hover** | background | 120 ms fade | 200 ms fade | Colour only |
| **Button press** | scale | 80 ms | 150 ms | 0.97 |
| **Icon button press** | scale | 80 ms | 150 ms | 0.95 |
| **Large card press** | scale | 100 ms | 200 ms | 0.99 |
| **Icon swap** (play to pause) | opacity, scale, blur | 250 ms swap | same | scale 0.6, blur 2 px |
| **Copy to tick** | same as icon swap | 250 ms | returns after 1500 ms | tick shows on the click itself |
| **Toggle** | knob position, track colour | 250 ms | same | full travel, no bounce |
| **Checkbox** | fill, then tick draws | 150 ms, then 250 ms | 150 ms | |
| **Tab indicator** | position, width | 250 ms or `ui` spring | same | one shared element |
| **Tooltip** | opacity, scale | 150 ms after a delay | 80 ms | scale 0.98 |
| **Menu, popover** | opacity, scale | 220 ms | 150 ms | 0.97 in, 0.99 out, origin at the trigger |
| **Toast** | rise, opacity, scale | 350 ms | 250 ms | 16 px, scale 0.97 |
| **Accordion** | height, content opacity | 250 ms | 220 ms | |
| **Input focus** | border, ring | instant | instant | Never animate a focus ring |
| **Input error** | sideways shake | 280 ms total | | 6, −6, 4, 0 px, on submit only |
| **Number change** | old out, new in | 200 ms swap | same | 4 px, blur 2 px, `tabular-nums` |
| **Skeleton to content** | cross-fade | 300 to 400 ms | together | Same layout as the real content |
| **Card hover** | second shadow fades in | 200 ms | 250 ms | At most 2 px of lift |
| **Link arrow** | arrow slides | 200 ms | 200 ms | 3 px |
| **Notification badge** | scale, opacity | 300 ms | 150 ms | from 0.6, 4% overshoot allowed |

## 10.3 Buttons

**Apple's touch behaviour, step by step**
1. Finger down: highlight at once.
2. Finger slides off: highlight goes away and the action is cancelled.
3. Finger slides back: highlight returns.
4. Finger up inside: the action runs.

The browser's `:active` state gives you most of this for free. Never trigger the *visual* on `click`, which arrives only after release.

**States every button needs:** rest, hover, pressed, focused, loading, success, disabled.

**Details that matter**
- Hover styles go inside `@media (hover: hover) and (pointer: fine)`, or they stick after a tap.
- Older iOS Safari versions need one empty touch listener for `:active` to work: `document.addEventListener("touchstart", () => {}, { passive: true })`.
- While loading, keep the label in place but invisible so the width does not change.
- If a task fails, return to the label. Never show the tick.
- DNYX's site uses `scale(1.05)` on hover and `.98` on press, 200 ms. For dense interfaces skip the hover scale and change only colour.

## 10.4 Toggles

- The current iPhone knob is a wide capsule with no shadow at rest (27.6). It turns to glass while held.
- Animate position on a spring or transition so a fast double-tap reverses smoothly.
- Never rely on colour alone. The knob position must be obvious.
- Hit area of at least 44 px, even if the switch is 28 px tall.

## 10.5 Loading

| Wait | Show |
|---|---|
| Under 300 ms | Nothing. A flash of spinner feels slower than none. |
| 300 ms to 2 s | Spinner |
| Known layout, any length | Skeleton in the same shape as the content |
| Known progress | A determinate bar |
| Over 10 s | A bar plus words describing the step |

- Once a spinner appears, keep it for at least 500 ms.
- Never swap a spinner for a bar partway through (Apple).
- Update progress evenly. A bar that jumps to 90% and stops feels broken.

## 10.6 Notifications

- A new one pushes the stack. Older ones shrink by 5% each and dim. Show three at most.
- Expand the stack on hover or focus, and pause the timer.
- Allow swipe to dismiss: past 45 px, or a fast flick.
- Do not show a toast for something the user can already see.

DNYX has a video on notification animation. Its techniques are in chapter 4.

## 10.7 Icon transformations

| Change | Best method |
|---|---|
| Unrelated icons | Swap with blur and scale |
| Plus to close | Rotate 45° |
| Menu to close | Outer lines meet and rotate, middle line fades |
| Chevron open and closed | `scaleY(-1)`, or rotate 180° |
| Play to pause | SVG morph, or swap |

Do not add `will-change` to an icon that scales up. The browser may keep a blurry small copy.

## 10.8 Never animate these

- Focus rings
- Text the user is typing
- Keyboard highlight moving through a menu
- Scrolling the user is controlling
- Prices, balances and search results appearing
- Theme change on every individual element
- Validation on every keystroke

---

# 11. Page and screen transition library

## 11.1 The rule of continuity

A transition answers one question: *what is the relationship between these two states?* Pick the transition that tells the truth.

| Relationship | Transition | Why |
|---|---|---|
| The item **becomes** the detail page | Shared element | Same object, bigger |
| **Deeper** into a hierarchy | Slide forward; back reverses it | Shows depth |
| **Next** in a sequence | Slide sideways | Shows order |
| **Side by side** (tabs) | Short fade, or nothing | No depth exists, so do not invent it |
| **Temporary task** | Dialog or sheet over a dimmed page | The page is still there |
| **Unrelated** page | 150 to 200 ms cross-fade | Honest and quick |

**Same path in and out.** If it came from the right, it leaves to the right.

## 11.2 Container morph (the DNYX signature)

One shape becomes another: a pill becomes a panel, a card becomes a pill, an icon becomes a widget. DNYX uses it in almost every piece, and their rule is explicit: *"add size and roundness key frames… Do not use scale."* ([shape morphing, 2:38](https://www.youtube.com/watch?v=wNBb8iGc_4E))

**Why it works:** the viewer follows one continuous object, so there is no cut to notice.

**Order of events**, measured frame by frame from the finished animation:

| Time | Event |
|---|---|
| 0 ms | Old content starts to leave **and** the container starts to change |
| 67 ms | New content starts to arrive while the old is still leaving |
| 167 ms | Container first reaches its target width |
| 250 ms | Slight overshoot in width |
| 600 to 700 ms | Everything is at rest |

**Web rules**
1. Animate **width, height and border-radius together**. With Motion, use `layout`, which corrects distortion for you.
2. Start the fill colour change at the same moment as the size.
3. Let the outgoing and incoming content overlap by 60 to 100 ms. Do not use `mode="wait"`.
4. Clip the contents to the container so nothing hangs outside.
5. Hide the content swap in the fastest frames.
6. Use the `morph` spring. The video's 17% overshoot is too much for an interface.

```tsx
<motion.div layout style={{ borderRadius: open ? 28 : 22, overflow: "hidden" }} transition={spring.morph}>
  <AnimatePresence mode="popLayout" initial={false}>
    <motion.div key={open ? "panel" : "pill"} layout="position"
      initial={{ opacity: 0, filter: "blur(4px)" }}
      animate={{ opacity: 1, filter: "blur(0px)", transition: { duration: 0.2, delay: 0.07 } }}
      exit={{ opacity: 0, filter: "blur(4px)", transition: { duration: 0.12 } }}>
      {open ? <Panel /> : <Pill />}
    </motion.div>
  </AnimatePresence>
</motion.div>
```

## 11.3 Shared element (thumbnail to detail)

| Tool | Use when |
|---|---|
| Motion `layoutId` | Same page, and the user may close it midway |
| View Transitions | Real navigation between pages |
| GSAP Flip | Not React, or part of a longer timeline |

- Give image, title and container **separate** ids, so each travels its own path.
- Match the image's aspect ratio, or cross-fade during the change. Otherwise it stretches.
- Text that changes size should fade between sizes, not scale.
- Fade in the rest of the page after the shared element is about halfway there.

## 11.4 Dialogs and sheets

Current iPhone sizes, and how a sheet changes shape as it rises, are in 27.7. The Dynamic Island has its own rules in 27.8.

| | Dialog | Sheet |
|---|---|---|
| Enter | Opacity, scale 0.96 to 1, 250 ms | Slides from the edge, 400 ms, sheet curve |
| Exit | 180 ms, to 0.98 | 250 ms, or at the speed of the flick |
| Backdrop | Fades with it | Fades with it, and follows the drag |
| Page behind | Still | May scale to about 0.95 on phones |
| Closes with | Escape, backdrop click, button | The same, plus drag |

- Large dialogs over 500 px wide start at 0.98, not 0.96. The same percentage looks bigger on a bigger object.
- Open from the trigger if it came from a specific control. Open from the centre if the system raised it.
- Move focus on the first frame of opening. Turn off `pointer-events` on the first frame of closing.
- Never show two dialogs at once.

## 11.5 Navigation menus

- **Morphing nav.** On DNYX's site, once you scroll past 16 px the full-width header becomes a floating glass pill. The links travel to their new places in 450 ms. Everything that does not survive fades out with 8 px of blur in 350 ms. The glass body scales from 0.9 in 400 ms. All start together and finish in that order: leavers first, container second, links last.
- **Dropdown panel.** Animate the panel's height and cross-fade its contents. Let the panel resize between items rather than closing and reopening.
- **Mobile menu.** Fade and 8 px of travel in 150 ms is enough. Items may stagger by 20 to 30 ms.

## 11.6 Page transitions

| Style | Recipe | Use for |
|---|---|---|
| **Quiet fade** | 150 to 200 ms opacity | Most sites |
| **Fade through** | Out 120 ms, in 220 ms with 8 px rise | Unrelated sections |
| **Slide** | 250 to 400 ms, 24 to 40 px plus fade | Step by step flows |
| **Shared element** | 400 ms | Galleries, products, articles |
| **Curtain** | 500 ms close, 600 ms open | Portfolio or campaign sites, sparingly |

- Never make people wait for a transition before the next page starts loading.
- Move focus to the main heading after the change.
- Full-screen slides feel heavy on desktop. Move 24 to 40 px and fade, instead of the full width.

## 11.7 Match cuts and hand-offs (cinematic lane)

These join two scenes so the cut is not felt. All come from DNYX's tutorials.

| Technique | How |
|---|---|
| **Velocity match** | Scene A accelerates out. Scene B is already moving at the same speed and direction, then slows. The cut lands at peak speed. |
| **Direction match** | If A exits left, B enters from the right. If A exits up, B enters from below. |
| **Shape match** | An object in A lines up with an object in B |
| **Rotation match** | Cut halfway through a turn that both objects share |
| **Shape takes over** | A small shape grows to fill the screen and becomes the next background |
| **Blur cover** | A short blur and brightness peak centred on the cut: about 470 ms in video, 350 to 450 ms on the web |

```js
// Velocity-matched text swap: accelerate out, decelerate in, same direction
const tl = gsap.timeline();
tl.to(outWords, { y: -28, opacity: 0, filter: "blur(6px)", duration: 0.36, ease: "dnyxOut", stagger: 0.05 })
  .fromTo(inWords, { y: 28, opacity: 0, filter: "blur(6px)" },
    { y: 0, opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "dnyxIn", stagger: 0.05 }, "-=0.12");
// CustomEase.create("dnyxOut", "0.8,0,1,0.21");  CustomEase.create("dnyxIn", "0,0.81,0.21,1");
```

Under reduced motion, all of these become a 150 ms fade. Apple specifically advises against animating into and out of blur in that mode.

---

# 12. Scroll animation techniques

## 12.1 What Apple does now, and what it avoids

A [dated capture of apple.com product pages](https://github.com/s1gmamale1/apple-design-skills) from May 2026 found that the classic "scroll to scrub a flipbook of frames" hero is mostly the older 2020 to 2022 pattern. The current hero is usually **a video that plays once when it enters the screen**, with a still image before and after. This is second-hand: I read the write-up and did not repeat the capture. My own check of five apple.com pages found no CSS scroll timelines, so their scroll effects run in JavaScript.

The same capture lists what it did **not** find on Apple's pages:

- Forced page-by-page scroll snapping
- Changed scroll speed or direction
- 3D tilt tied to scroll
- Bounce on scroll reveals

**MSY rule:** scroll belongs to the reader. Never take over its speed or direction.

## 12.2 Choosing the technique

| You want | Use | Why |
|---|---|---|
| Something to appear once | `IntersectionObserver` or Motion `whileInView` | Simple, robust, plays at its own speed |
| A progress bar or light parallax | CSS `animation-timeline` | Runs without JavaScript; harmless if unsupported |
| One pinned scene | `position: sticky` plus one progress value | Cheaper and more reliable than JavaScript pinning |
| Several scenes, long choreography, snapping | GSAP ScrollTrigger | Precise timelines and refresh handling |
| Distinct steps | Trigger each step; do not scrub | Readers can stop anywhere and it still looks right |
| A product hero | Play-once video with stills | Lightest, and what Apple currently ships |
| The reader to control an object | Canvas image sequence, scrubbed | Exact and reversible |

## 12.3 Reveal on scroll

| Setting | Restrained default | Source |
|---|---|---|
| Distance | 16 to 24 px up | DNYX's own site uses 16 and 24 |
| Duration | 600 ms | DNYX's site: 600 ms on every section |
| Easing | ease-out | DNYX's site uses `cubic-bezier(0,0,.58,1)` |
| Stagger | 60 to 100 ms, 4 or 5 items at most | DNYX's site: 100 ms across 4 hero items |
| Trigger | When about 15 to 20% is visible | |
| Repeat | Once only | |

```css
/* Enhancement only: without support, the content is simply visible */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 10% cover 35%; }
  }
}
@keyframes rise { from { opacity: 0; translate: 0 24px; } }
```

- `animation-timeline` must come **after** the `animation` shorthand, which resets it.
- Do not reveal every block the same way. A uniform fade-up on everything is the most common sign of a template. Give the headline a distinct entrance, let body text simply be there, and animate only what matters.
- Hide content from JavaScript that is already running, never from the stylesheet. DNYX's own site gets this wrong: the hero ships at `opacity: 0`, so without JavaScript the headline is invisible.

## 12.4 Pinned scenes

**Structure.** Three independent sources agree on the split:

| Phase | Share of the scene | What happens |
|---|---|---|
| Enter | 25 to 30% | The subject arrives |
| **Hold** | 40 to 50% | Nothing moves. People read. |
| Exit | 25 to 30% | It clears or becomes the next scene |

**Length**

| Scene | Scroll length |
|---|---|
| Single idea | 200 to 300vh |
| 3 to 4 beats in one frame | 280 to 400vh |
| Longest useful pin | 300vh, or longer only if every 100vh shows something new |
| Phones, text-led | 60 to 70% of the desktop length |

**Rules**
1. One peak moment per page, at 40 to 70% of the way down. Everything around it stays quiet.
2. Never animate text while someone is reading it. Bring it in, hold it, take it out.
3. Animate the *children* of a pinned element, never the pinned element itself.
4. Show progress inside a long pin, or people think the page is stuck.
5. Never pin pricing, specifications or FAQs.
6. Use `100svh`, not `100vh`, so phone browser bars do not crop the stage.
7. Use `overflow: clip`, not `hidden`. Hidden overflow on a parent disables sticky.

```html
<section class="scene">
  <div class="stage"> <!-- content --> </div>
</section>
```
```css
.scene { height: 300vh; }
.stage { position: sticky; top: 0; height: 100svh; overflow: clip; display: grid; place-items: center; }
@media (prefers-reduced-motion: reduce) { .scene { height: auto; } .stage { position: static; height: auto; } }
```

## 12.5 Smoothing a scrubbed value

Raw scroll arrives in steps, so a scrubbed value needs a little smoothing. Too much and it feels detached.

| Subject | Catch-up time | GSAP `scrub` | Per-frame factor at 60 Hz |
|---|---|---|---|
| Progress bar, wipes | none | `true` | 1 |
| Product image sequence | 80 to 110 ms | 0.3 | 0.18 |
| Text and objects | 130 to 200 ms | 0.5 to 0.6 | 0.08 to 0.12 |
| Heavy camera | about 200 ms | 0.8 to 1 | 0.08 |

- **Smooth once.** If Lenis already smooths the page, set the scene's own smoothing to none. Doubled smoothing is the main cause of a sticky, laggy feel.
- Scrubbed animations use `ease: "none"`. The reader's hand is the easing.
- Make it frame-rate independent: `value += (target - value) * (1 - Math.exp(-9 * dt))`. A fixed `0.1` per frame runs twice as fast on a 120 Hz screen.

## 12.6 Image sequences

| Setting | Value |
|---|---|
| Frames | 48 for a simple turn, 90 to 120 for a premium section |
| Size | 1600 px wide on desktop, 900 px on phones |
| Format | WebP, quality 72 to 78, about 20 to 60 KB per frame |
| Total weight | 3 to 5 MB on desktop, under 1.5 MB on phones |
| Load order | First frame, last frame, then every 32nd, 16th, 8th… |
| Pixel ratio | Cap at 2 |

- Always draw the nearest frame that has loaded, so the canvas is never blank.
- **Decoded memory is the hidden limit.** One 1920 × 1080 frame takes 8.3 MB once decoded, whatever its file size. On weak phones keep only 12 to 15 decoded frames around the current position.
- Make the first frame a normal `<img>` with `fetchpriority="high"`, and swap to the canvas once it has decoded.

A complete implementation is in chapter 16.

## 12.7 Scrubbed video

Smaller than an image sequence, but seeking is slower and Safari is the weakest.

```bash
# desktop: a keyframe every 8 frames, so seeking is quick
ffmpeg -i in.mp4 -an -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -g 8 -keyint_min 8 -sc_threshold 0 -movflags +faststart out.mp4
# phone: 720p and a keyframe every 4 frames
ffmpeg -i in.mp4 -an -vf "scale=-2:720" -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p \
  -g 4 -keyint_min 4 -sc_threshold 0 -movflags +faststart out-m.mp4
```

- A normal export has a keyframe every 250 frames, which stutters badly when scrubbed.
- Never set `currentTime` while the video is still seeking. Keep only the newest target.
- iPhones will not paint a seeked frame until the video has played once. Play and pause it on first touch, and fall back to stills in Low Power Mode.

## 12.8 Parallax

Keep it small: 40 to 80 px of difference at most, 2 or 3 layers, in one place per page. Set the range to zero under reduced motion.

## 12.9 Smooth scrolling (Lenis)

Lenis makes sense on a cinematic marketing page where the page content and a canvas must move together. It costs a permanent frame loop and changes how every page feels.

**Use it for** launch pages, product stories and portfolios. **Skip it for** dashboards, apps, documentation and anything with nested scrolling. DNYX's own portfolio does not use it.

```js
import Lenis from "lenis";
import "lenis/dist/lenis.css";
gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis({ autoRaf: false, anchors: true });   // lerp 0.1 by default
lenis.on("scroll", ScrollTrigger.update);
const tick = (t) => lenis.raf(t * 1000);                      // GSAP gives seconds, Lenis wants ms
gsap.ticker.add(tick);
// teardown: gsap.ticker.remove(tick); lenis.destroy();
```

> Many guides add `gsap.ticker.lagSmoothing(0)` here. Current Lenis documentation advises against it.

| Symptom | Cause |
|---|---|
| Jitter | Two loops are driving Lenis |
| Barely moves | The `* 1000` is missing |
| Animations fire at the wrong place | No `ScrollTrigger.refresh()` after fonts or images loaded |
| Gets worse after each page change | Missing cleanup |
| Modal will not scroll | Add `data-lenis-prevent` to it |

---

# 13. Typography animation techniques

## 13.1 First, get the still frame right

Animation cannot rescue weak type. If the page looks worse with motion turned off, fix the layout first.

**Not for SF Pro or `system-ui` on Apple devices.** That font has its own tracking, which opens up at large sizes: see 27.3.

| Size | Letter spacing | Line height |
|---|---|---|
| 12 px uppercase labels | +0.03 to +0.04em | 1.0 to 1.2 |
| Up to 20 px | 0 | 1.45 to 1.6 |
| 28 to 40 px | −0.02em | 1.05 to 1.15 |
| 56 to 72 px | −0.03em | 0.95 to 1.05 |
| 88 px and up | −0.04em (never tighter) | 0.9 to 1.0 |

These match DNYX's own website, which uses −0.02em at 28 px, −0.03em at 72 px and −0.04em at 88 px, all in one weight of Instrument Sans.

```css
h1, h2 { text-wrap: balance; font-synthesis: none; }
p      { text-wrap: pretty; }
.num   { font-variant-numeric: tabular-nums; }   /* any number that changes */
```

Do not use `text-wrap: balance` on text you will split into lines. The two fight over where lines break.

## 13.2 Choosing a text animation

| Text | Animate by | Technique |
|---|---|---|
| Hero headline, up to 8 words | Word | Rise and fade, or blur to sharp |
| Large headline, 2 to 4 lines | Line | Masked rise |
| Logo or a single short word | Letter | Hard-step type-on |
| Paragraph | Whole block | Simple fade, or nothing |
| A value that changed | Whole value | Swap with 2 px blur |
| A list of alternatives | Whole word | Roll up |

**Use one style of heading animation per page.** Masked line reveals on every section are now one of the most recognisable signs of generated pages.

## 13.3 Recipes

### Word rise (DNYX's default)
Each word starts lower, smaller and transparent, then settles. In the [title sequence of this video](https://www.youtube.com/watch?v=2_ZEy6Xkx1A) words follow each other by 2 frames (67 ms), rise about 8 to 10 px, and fade over about 200 ms. They also start **blue** and turn black as they land.

```tsx
const words = text.split(" ");
<h1 aria-label={text}>
  {words.map((w, i) => (
    <motion.span key={i} aria-hidden style={{ display: "inline-block", whiteSpace: "pre" }}
      initial={{ opacity: 0, y: 12, color: "var(--accent)" }}
      animate={{ opacity: 1, y: 0, color: "var(--ink)" }}
      transition={{ delay: i * 0.067, y: { type: "spring", visualDuration: 0.4, bounce: 0.1 },
                    opacity: { duration: 0.2 }, color: { duration: 0.35 } }}>
      {w + (i < words.length - 1 ? " " : "")}
    </motion.span>
  ))}
</h1>
```

### Blur to sharp
Used on DNYX's booking page. Opacity 0 to 1 and blur 8 px to 0, 450 ms, 70 ms per word, ease-out. Best for short lines that change in response to a choice.

For a large headline in a film or hero, use the slower blur-slide (recipe O in chapter 20). Keep the blur below about 12% of the letter height, or the words turn into colour blobs.

### Masked line rise
Lines slide up from behind an invisible edge.

```js
gsap.registerPlugin(SplitText);                       // GSAP 3.13 or later
gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", () => {
  SplitText.create(".headline", {
    type: "lines", mask: "lines", autoSplit: true,    // re-splits after fonts load or resize
    onSplit: (self) => gsap.from(self.lines, { yPercent: 110, duration: 0.8, ease: "power4.out", stagger: 0.08 }),
  });
});
```

Tight line heights cut off the bottoms of g, y and p. Add `padding-bottom: .15em; margin-bottom: -.15em` to the mask.

### Accent-letter type-on
From [how to animate text without making it look cheap](https://www.youtube.com/watch?v=f5E_lr2bRcM). Letters appear one at a time with **hard steps**, no fade. The newest letter is in the accent colour and turns black when the next one arrives. About 130 ms per letter, and the word stays centred at every step. Use it once, for a logo or one word.

### Text swap in place
Old text accelerates out, new text decelerates in, same direction, with blur strongest at the swap. Code is in chapter 11.

### Soft wipe
The word is revealed through a mask with a **blurred** edge. It looks far more expensive than a hard-edged wipe.

```css
.wipe { -webkit-mask-image: linear-gradient(90deg, #000 40%, transparent 60%); mask-image: linear-gradient(90deg, #000 40%, transparent 60%);
  -webkit-mask-size: 250% 100%; mask-size: 250% 100%;
  -webkit-mask-position: 100% 0; mask-position: 100% 0; animation: wipe 900ms cubic-bezier(.6,0,.4,1) forwards; }
@keyframes wipe { to { -webkit-mask-position: 0% 0; mask-position: 0% 0; } }
```

### Changing numbers
- Always use tabular figures, so digits do not jitter.
- Small change: 150 to 200 ms swap with 4 px of travel. Up if rising, down if falling.
- Big reveal: count up once over 1.2 to 1.8 s with a strong ease-out, starting when visible.
- Announce only the final value to screen readers.

## 13.4 Colour as a sign of motion

This is one of DNYX's most distinctive habits. The accent colour appears on text **only while it is moving**, and the text lands in neutral black. Colour marks change, not importance. On the web, animate `color` over 300 to 400 ms as the word settles.

## 13.5 Layout and reflow

- When text changes a button's width, animate the width (240 ms) and cross-fade the label.
- Use `layout="position"` so text moves without stretching.
- Do not animate `font-size`. Cross-fade between two sizes, or scale a wrapper briefly.
- Do not animate `letter-spacing` on long text. It re-lays the text out every frame.
- Changing `font-weight` smoothly needs a variable font, and it shifts neighbours. Reserve the bold width first.

## 13.6 Accessibility for animated text

1. The full sentence must exist once for screen readers. Put `aria-label` on the heading and `aria-hidden="true"` on the pieces.
2. `aria-label` is reliable on headings and links. On a plain `div`, add a visually hidden copy instead.
3. GSAP SplitText does this for you by default.
4. Wait for `document.fonts.ready` before splitting by line.
5. Split with `Intl.Segmenter` for languages without spaces, and for emoji.
6. Under reduced motion show the final text at once.
7. Never leave text at `opacity: 0` if JavaScript fails.

---

# 14. Glass and depth effects

## 14.1 When to use glass

**Test:** does something meaningful pass behind it? If not, use a solid surface.

| Use glass on | Never use glass on |
|---|---|
| Floating navigation | Cards in a list |
| Toolbars over content | Tables and forms |
| Controls over photos or video | Page backgrounds |
| Command palettes, popovers | Another glass surface |

One main glass surface per view. On phones, three small ones at most.

## 14.2 Recipes

| Source | Fill | Backdrop filter | Edge | Shadow |
|---|---|---|---|---|
| **apple.com navigation**, light | `rgba(250,250,252,.8)` | `saturate(180%) blur(20px)` | none | none |
| **apple.com navigation**, dark | `rgba(22,22,23,.8)` | same | none | none |
| **DNYX floating nav** | `rgb(255 255 255 / .35)` | `blur(24px) saturate(1.8)` | `1px solid rgb(207 207 207 / .8)` | `0 8px 32px rgb(14 14 14 / .08)` plus two inner highlights |

Apple's and DNYX's values were read from their production code. DNYX's version is much more transparent, which works because very little text sits on it and the page behind is nearly white.

### The MSY glass panel

This thicker panel is the safe choice for text over unknown content. For glass that looks like Apple's, use the recipe in 27.4.

```css
.glass {
  position: relative; isolation: isolate; border-radius: 20px;
  background: rgb(252 252 254 / .72);
  -webkit-backdrop-filter: saturate(180%) blur(24px);
          backdrop-filter: saturate(180%) blur(24px);
  box-shadow:
    inset 0 1px 0 rgb(255 255 255 / .8),      /* light catching the top edge */
    inset 0 -1px 0 rgb(255 255 255 / .25),    /* fainter light at the bottom */
    0 0 0 .5px rgb(0 0 0 / .06),              /* hairline definition */
    0 8px 32px rgb(14 14 14 / .08);           /* soft lift */
}
/* Light travels around the rim: bright top-left, fades, returns bottom-right */
.glass::before {
  content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1px; pointer-events: none;
  background: linear-gradient(135deg, rgb(255 255 255 / .9), rgb(255 255 255 / .16) 45%, rgb(255 255 255 / .55));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
          mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0);
}
[data-theme="dark"] .glass {
  background: rgb(28 28 30 / .72);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / .12), 0 0 0 .5px rgb(255 255 255 / .08), 0 12px 40px rgb(0 0 0 / .4);
}
/* Fallbacks: these are required, not optional */
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) { .glass { background: #f7f7f9; } }
@media (prefers-reduced-transparency: reduce) { .glass { background: #f7f7f9; -webkit-backdrop-filter: none; backdrop-filter: none; } }
@media (prefers-contrast: more) { .glass { background: #fff; border: 1px solid rgb(0 0 0 / .5); } .glass::before { display: none; } }
@media (forced-colors: active) { .glass { background: Canvas; border: 1px solid CanvasText; } }
```

### Text on glass

- Use full-strength text. Show hierarchy with size and weight, **not** grey. One repository author measured grey text over glass on photos at 2.3 to 3.9:1, below the 4.5:1 minimum.
- 16 px or larger, weight 500 or more.
- Over bright media, put a dark layer of about 35% behind clear glass.

## 14.3 Animating glass

Apple's glass does not fade in. It gathers, by changing how much it bends light. The web can approximate that:

1. Animate the surface's opacity and scale, 0.96 to 1.
2. Keep the blur radius **constant**. Animating `backdrop-filter` is expensive.
3. Bring the contents in 40 to 80 ms later.

**Expanding glass, such as a pill becoming a panel:** keep **one** surface for the whole animation, change its width, height and radius, and cross-fade the contents inside it. Do not cross-fade two glass panels. The overlap doubles the blur and flickers.

## 14.4 Real refraction (optional)

True lensing on the web uses an SVG displacement filter inside `backdrop-filter: url(#lens)`.

- **It works only in Chromium browsers.** Safari and Firefox need the plain-blur recipe above.
- Bend only a band of 8 to 20 px at the rim. The centre stays flat.
- Use it on one small element: a floating button, a slider knob, a lens.
- Turn it off on touch devices to save battery.

[jcm-developer/liquid-glass-components](https://github.com/jcm-developer/liquid-glass-components) and [xenitV1/liquid-glass-skill](https://github.com/xenitV1/liquid-glass-skill) are both MIT licensed and explain the maths well.

## 14.5 Glass bugs you will meet

| Problem | Cause | Fix |
|---|---|---|
| Glass suddenly shows nothing behind it | A parent has opacity below 1, a filter, mask or blend mode | Move the glass outside that parent |
| Fixed child scrolls with the panel | `backdrop-filter` makes the element a containing block | Render the child elsewhere |
| Crashes on iPhone | `will-change: backdrop-filter` | Remove it |
| Rounded corners leak blur | Clipping differences in Chromium | Use `mask-image` |
| Looks grey and flat | Nothing colourful behind it, or no saturation | Add `saturate(180%)`, or drop the glass |

## 14.6 Shadows

Real objects cast two shadows: a tight dark one where they touch the surface, and a wide soft one from ambient light. A single blurred shadow always looks artificial.

```css
:root {
  --shadow-rest:  0 0 0 1px rgb(0 0 0 / .05), 0 1px 2px -1px rgb(0 0 0 / .06), 0 2px 4px rgb(0 0 0 / .04);
  --shadow-float: 0 0 0 1px rgb(0 0 0 / .05), 0 2px 6px rgb(0 0 0 / .05), 0 16px 40px -12px rgb(0 0 0 / .14);
  --shadow-modal: 0 0 0 .5px rgb(0 0 0 / .1), 0 2px 8px rgb(0 0 0 / .08), 0 8px 30px rgb(0 0 0 / .14), 0 24px 60px rgb(0 0 0 / .08);
}
```

- **One light direction** for the whole page.
- **Tint** shadows toward the background's colour. Pure black only on dark themes.
- Never combine a 1 px border with a wide soft shadow on one card. Use the 1 px ring inside the shadow instead.
- **In dark mode, higher means lighter.** Raise the surface about 3% in lightness per level in dense tools. Apple takes one bigger step, from black to `#1C1C1E`.
- On marketing pages use almost none. apple.com has nearly no shadows.
- **Animate a shadow by fading a second layer that already has it.** Animating `box-shadow` repaints every frame.

```css
.card { position: relative; box-shadow: var(--shadow-rest); }
.card::after { content: ""; position: absolute; inset: 0; border-radius: inherit; box-shadow: var(--shadow-float);
  opacity: 0; transition: opacity 200ms ease-out; pointer-events: none; }
@media (hover: hover) { .card:hover::after { opacity: 1; } }
```

## 14.7 Corners

- **Inner radius = outer radius − padding.** This is Apple's own rule.
- Four sizes cover most web interfaces: 8 (controls), 12 (menus), 20 (cards and panels), 999 (pills). Current iPhone surfaces are much rounder: 26 for cards, 32 for menus, 34 and up for alerts and sheets (27.7).
- App icons: DNYX uses a radius of about 23% of the side, measured in [the shape morphing video](https://www.youtube.com/watch?v=wNBb8iGc_4E).

## 14.8 Light and gradients

- Think of a gradient as a light source, not decoration: one hue, soft and large, coming from one direction.
- Interpolate in OKLab to avoid muddy middles: `linear-gradient(in oklab, …)`.
- A lit stage behind a product: a radial gradient 50 to 60% wide, centred about 40% down, a few percent lighter than the background.
- A progressive blur under text on a photo looks better than a dark bar. DNYX teaches this for profile cards.

```css
/* Photo fades from sharp to soft and dark, with no visible edge */
.photo-scrim { position: absolute; inset: 50% 0 0; pointer-events: none;
  backdrop-filter: blur(6px); background: linear-gradient(transparent, rgb(0 0 0 / .45));
  -webkit-mask-image: linear-gradient(transparent, #000 60%); mask-image: linear-gradient(transparent, #000 60%); }
```

## 14.9 Depth with 3D transforms

| Setting | Restrained value |
|---|---|
| Perspective | 1000 to 1600 px |
| Hover tilt | 4 to 6° at most, no scale above 1.02 |
| Glare | 12% opacity at most |
| Layer separation | 20, 40 and 60 px |
| On touch | Off |

Track the pointer on a flat wrapper, not on the tilting card. Otherwise the edge moves away from the cursor and the hover flickers. Never tilt text people need to read.

---

# 15. Product showcase animation techniques

This is where the cinematic lane belongs. Two kinds of product need two approaches.

| Product | Show it by | Main reference |
|---|---|---|
| **Software** | Rebuilding its interface large and animating one task | DNYX Studios |
| **Physical object** | Light, camera, and opening or turning it | Apple product pages |

## 15.1 Plan it like a film

Fill this in before writing code.

| Field | Example |
|---|---|
| One sentence the viewer should believe | "It writes the brief for me." |
| Beats (3 to 5) | Problem, action, result, name |
| The one peak moment | The brief assembling itself |
| What carries over between beats | The input bar becomes the document |
| Motion family | Morph and slow push. Nothing else. |
| Still version | The finished document |

- **Exactly one peak.** If everything is special, nothing is.
- DNYX's stated aim for the [Nectar launch video](https://www.dnyxstudios.com/works/nectar-mcp-launch-video/) was flow: each sequence carries into the next without a visible seam. For the [Base44 explainer](https://www.dnyxstudios.com/works/base44-explainer/) it was a story rather than a list of features.

## 15.2 Showing software: the DNYX method

1. **Rebuild the interface; do not record the screen.** Draw it cleanly and remove everything not needed for this one task.
2. **Enlarge what matters.** One card or one input can fill the frame.
3. **Follow one task from start to finish.** Type, click, result.
4. **Let the action move the camera.** The camera follows the cursor or the active element.
5. **Morph between steps** instead of cutting.
6. **Keep the frame slightly alive.** A slow 1 to 2.5% push during holds.

### Camera over an interface

Put the whole interface in one group and move the group. Use one wrapper for each camera job, so the movements never compete. DNYX calls these nulls: *"Every null does one job and has overlapping key frames. That's pretty much the whole system."*

```html
<div class="stage">          <!-- perspective: 1400px; overflow: clip -->
  <div class="cam-enter">    <!-- arrives:        --cine-enter, 900ms -->
    <div class="cam-zoom">   <!-- pushes in:      --cine-drift, 1200ms -->
      <div class="cam-drift"><!-- slow 1–2% creep, linear, for the whole hold -->
        <div class="ui"> … </div>
      </div>
    </div>
  </div>
</div>
```

```js
// Frame any point (x, y) of the interface at a given zoom, centred on (cx, cy)
const look = (x, y, s, cx, cy) => `translate(${cx - x * s}px, ${cy - y * s}px) scale(${s})`;
```

| Camera move | Value |
|---|---|
| Push in | 1.3 to 1.5×, 600 to 900 ms on the web |
| Pull back | 1.3×, similar time |
| Hold | At least 1.2 s after any change people must read |
| Drift during a hold | 1 to 2.5% in total |
| Tilted plane | 8 to 20°, perspective 1200 to 1600 px |

Never pan and zoom hard at the same time.

### Clicks and cursors in demos

- The cursor leads, and the camera follows about 70 ms later.
- The camera stops **before** the click.
- The cursor shrinks to about 0.85 on press and springs back.
- The result appears 100 to 170 ms after the press. With no gap, viewers miss the cause. With too long a gap, it looks broken.
- Fake cursors belong in videos and demos, never over a real, usable interface.

### Typing

- 60 to 120 ms per character with small irregularities and a pause between words.
- The caret stays solid while typing and blinks only when idle.
- If the box grows with the text, the caret and icons move with it.

## 15.3 Showing a physical product

### Which medium?

| Need | Use |
|---|---|
| One impressive moment | A video that plays once, with stills before and after |
| The reader scrubs through it | An image sequence on canvas |
| The visitor turns or configures it | Real-time 3D |
| It just needs to be present | One excellent still with a transparent background |

### Play-once hero video

```js
const v = document.querySelector(".hero video");    // muted playsinline preload="none" data-src poster
const still = matchMedia("(prefers-reduced-motion: reduce)").matches || navigator.connection?.saveData;
if (!still) {
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); v.src = v.dataset.src; v.load(); } },
    { rootMargin: "100% 0px" }).observe(v);          // start loading about one screen early
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); v.play().catch(() => {}); } },
    { threshold: 0.4 }).observe(v);                  // if play is refused, the poster stays
}
```

### Light and lens

| Setting | Value |
|---|---|
| Lens (field of view) | 20 to 38°. Wide lenses make products look like toys. |
| Main light | 25 to 55° up, 30 to 60° to the side |
| Fill light | 15 to 35% of the main light |
| Rim light | Behind, 120 to 160° round, just enough to separate the edge |
| Resting pose | Three-quarter view, not dead centre |
| Tone mapping | Neutral when brand colour matters, AgX for dark cinematic shots |
| Bloom | 0.12 to 0.22 at most |

**Use light as the reveal.** A slow highlight travelling across a dark product is more premium than spinning it. The product should *do* something: open, fill, unfold. Rotating on its own is not a story.

### Four-state scroll showcase

| State | Scroll | What happens |
|---|---|---|
| 1. Closed | 0 to 15% | Product at rest, headline |
| 2. Turned | 15 to 45% | Moves, then holds for the caption |
| 3. Open | 45 to 75% | The peak, then holds |
| 4. Detail | 75 to 100% | Moves closer, leads into the next section |

Use 400 to 500vh on desktop and 300 to 350vh on phones. Captions are real HTML and stay still while they are read. The complete code is in chapter 16.

## 15.4 A launch page that works

| Section | Lane | Motion |
|---|---|---|
| Navigation | Interface | Morphs to a floating pill after 16 px |
| Hero | Cinematic | Words rise 80 to 100 ms apart, then the product arrives |
| One proof line | Interface | A number counts up once |
| Showcase | **Cinematic: the peak** | One pinned scene |
| Features | Interface | Simple 600 ms reveals |
| Quotes, prices, questions | None | They simply appear |
| Final call to action | Interface | Button press and hover only |

Text should be readable within 1.2 s of loading, and the main button usable straight away.

## 15.5 Mistakes that make a showcase look cheap

- Coloured glow behind the product or window
- Constant spinning or floating
- A device mock-up with tiny, unreadable interface
- Every feature getting its own pinned scene
- Motion that continues while people are reading
- Hard zooms and shakes. They can make viewers feel sick.
- A loading screen before anything is visible

## 15.6 Checklist for a product film

For a launch video in the DNYX style, made in After Effects or in code. The structure comes from [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft); the notes on MSY's taste are `MSY synthesis`.

**Before any motion**

- [ ] Collect the product's real fonts, colours, spacing and page states.
- [ ] Show the direction as **2 or 3 still frames**, not as a rendered video.
- [ ] Give each feature one shot. A technique leads only once in the whole film. Section 26.6 says how many styles suit each length.
- [ ] Choose one motion voice from the table below and keep it throughout.

| Brand character | Main duration | Arriving curve | Overshoot |
|---|---|---|---|
| **Refined, high-end** (MSY hero moments) | 1600 ms | `(.4, 0, .6, 1)` | 2% at most |
| **Professional, trusted** (MSY interface shots) | 700 ms | `(0, 0, .2, 1)` | None |
| Calm, caring | 1400 ms | Symmetric ease-in-out | None |
| Friendly small business | 870 ms | `(.25, .46, .45, .94)` | 4% |

The source also lists energetic and playful voices with 8 to 12% overshoot. They don't suit MSY.

**Pacing for a 30 to 60 second film**

| Part | Share of the film | Energy |
|---|---|---|
| Opening | 8 to 12% | Low |
| One hero object, one full action of 3 s or more | 12 to 15% | Slowest and most beautiful |
| Features | 55 to 65% | Climbing; busy and steady shots alternate |
| Close | 13 to 16% | The peak |

- [ ] After every one or two feature shots, add a **breathing card** of about 1.8 s: a few words on an empty stage.
- [ ] Set the rests first and the movement second: the logo stays at least 1 s, a group of arriving items 0.5 s, key information 0.7 to 1 s.
- [ ] Something is visible within the first three frames of every shot.
- [ ] The last frame would work as a poster.
- [ ] When unsure, go slower. The author reports that every pacing comment they received asked for slower, never faster.

**Inside the frame (1920 × 1080)**

- [ ] Titles 120 px or larger. Anything that must be read, 32 px or larger.
- [ ] The interface fills 50 to 75% of the width, with at least 96 px of margin.
- [ ] Neutrals plus one accent. Dark stages are tinted, not `#000`.
- [ ] Everything that flies in lands in its real place in the layout.

**Music and sound**

- [ ] Pick the music before the storyboard, and mark its beats.
- [ ] At most three hits that move the whole frame. Other beats move one element.
- [ ] Add sound effects only when the picture is finished. Keep each within 1 to 3 frames of its movement.

**How far to trust it.** These are one author's working values for video. They were not tested on live pages.

## 15.7 Checklist for showreels and edits with real footage

Seventeen corrections from reviewing a finished MSY showreel. Each one was a real mistake. Check them while planning, and again on the finished video.

**Using the footage**

- [ ] **1. Never show the same cut twice.** A video may come back in another scene, but only with a different section of it.
  - Keep a clip list while planning: project, first second, last second, scene. Two lines of the same project never overlap, with at least 1 second between them.
  - Count every second that is visible, including small tiles, video walls, glass and footage inside letters.
  - The new section must also look different. Two parts of one slow shot still look like a repeat.
- [ ] **2. Show as many different projects as possible.** Each scene leads with a different one.
- [ ] **3. Choose the exact moment, not just the clip:** one readable word, a finished graphic or a clear face. No half-changed text, and no caption cut by a crop.
- [ ] **4. Keep the work recognisable.** Dim only the area behind the text, and make shapes that hold footage large.
- [ ] **5. Show each project whole and inside the frame.** No lines, glass or other text across faces and captions.
- [ ] **6. The main picture plays at normal speed.** It never looks frozen.

**Layout and type**

- [ ] **7. Keep margins of at least 96 px** at 1920 × 1080. Centre big words unless there is a reason not to.
- [ ] **8. Text stays readable on a phone,** including taglines and the smaller half of a sentence.
- [ ] **9. Nothing crosses the logo or a headline** while it is being read.
- [ ] **10. Choose clips whose colours suit the film,** or keep a clashing colour to one moment.

**Motion and rhythm**

- [ ] **11. With music, put every cut, landing and key word on a beat.**
- [ ] **12. No empty frame at a cut or on a beat.** The next word or picture is already there.
- [ ] **13. Clear one picture** before the next idea lands on it.
- [ ] **14. Use two or three different text entrances in one film.** The same one every time gets predictable.
- [ ] **15. Interface details must be true to an editor's eye,** such as a waveform on the audio track.

**Story**

- [ ] **16. Show real work within the first second.**
- [ ] **17. End with the name, a readable tagline and a way to get in touch.**

---

# 16. Practical code examples

Ten complete examples. The code below is copied straight from files that were built and run in Chrome on Windows.

**What was tested:** each example was opened, used and measured by an automated script. It checked values such as scale and position, interrupting an animation half way, Escape and focus, reduced motion, and that nothing was logged as an error. The React files also pass TypeScript's strict check.

**What was not tested:** Safari, Firefox, real phones and screen readers. Test those yourself before shipping.

**Versions used:** React 19.3.1, Motion 15.0.4.

## 16.0 Setup

Every example needs these three blocks from other chapters:

1. The **motion tokens** in section 8.1.
2. `--spring` from section 9.5.
3. The **shadows** and `.glass` recipe from chapter 14.

And this base:

```css
*, ::before, ::after { box-sizing: border-box; }
button, input { font: inherit; color: inherit; }
```

Without `border-box`, the panels and dialogs below would overflow on small phones.

For React, save the springs once and import them everywhere:

```ts
export const spring = {
  press:   { type: "spring", visualDuration: 0.2,   bounce: 0 },
  ui:      { type: "spring", visualDuration: 0.3,   bounce: 0 },
  surface: { type: "spring", visualDuration: 0.4,   bounce: 0 },
  sheet:   { type: "spring", visualDuration: 0.42,  bounce: 0.1 },
  flick:   { type: "spring", visualDuration: 0.375, bounce: 0.2 },
  morph:   { type: "spring", stiffness: 210, damping: 21 },
} as const;
```

Wrap the app once, so every Motion component respects the visitor's reduced-motion setting:

```tsx
import { MotionConfig } from "motion/react";
<MotionConfig reducedMotion="user">{children}</MotionConfig>
```

## 16.1 Premium animated button

Press feedback in 80 ms, a calm release, and a loading state that never changes the button's width.

```html
<button class="btn" type="button">
  <span class="btn__label">Get started</span>
  <span class="btn__spin" aria-hidden="true"></span>
</button>
```

```css
.btn {
  position: relative; display: inline-grid; place-items: center;
  min-height: 44px; padding: 0 22px; border: 0; border-radius: 999px;
  font: 500 16px/1 system-ui, sans-serif; letter-spacing: -.01em;
  color: #fff; background: #111; cursor: pointer; user-select: none;
  -webkit-tap-highlight-color: transparent; touch-action: manipulation;
  transition: scale var(--t-release) var(--ease-out), background-color var(--t-hover-out) var(--ease-fade);
}
@media (hover: hover) and (pointer: fine) {
  .btn:hover { background: #2b2b2e; transition-duration: var(--t-release), var(--t-hover-in); }
}
.btn:active:not([aria-busy="true"]) { scale: var(--scale-press); transition-duration: var(--t-press); }
.btn:focus-visible { outline: 2px solid #1f66ff; outline-offset: 3px; }   /* instant, never animated */

/* Loading: the label stays in place, invisible, so the width never changes */
.btn__label, .btn__spin { grid-area: 1 / 1; transition: opacity var(--t-swap) var(--ease-swap), scale var(--t-swap) var(--ease-swap); }
.btn__spin {
  width: 16px; height: 16px; border-radius: 50%; opacity: 0; scale: .6;
  border: 2px solid rgb(255 255 255 / .3); border-top-color: #fff;
}
.btn[aria-busy="true"] { cursor: progress; }
.btn[aria-busy="true"] .btn__label { opacity: 0; scale: .96; }
.btn[aria-busy="true"] .btn__spin { opacity: 1; scale: 1; animation: spin 700ms linear infinite; }
@keyframes spin { to { rotate: 1turn; } }
```

```js
// Shows a spinner only if the work takes longer than 300 ms, then keeps it at least 500 ms
export async function runWithSpinner(button, task, { delay = 300, min = 500 } = {}) {
  if (button.dataset.running) return;              // ignore repeat clicks
  button.dataset.running = "1";
  let shownAt = 0;
  const timer = setTimeout(() => { button.setAttribute("aria-busy", "true"); shownAt = performance.now(); }, delay);
  try {
    return await task();
  } finally {
    clearTimeout(timer);
    if (shownAt) await new Promise((r) => setTimeout(r, Math.max(0, min - (performance.now() - shownAt))));
    button.removeAttribute("aria-busy");
    delete button.dataset.running;
  }
}
```

- Use it like this: `await runWithSpinner(button, () => save())`.
- A task shorter than 300 ms never shows the spinner. Once shown, it stays at least 500 ms, so it never flickers.
- Repeated clicks are ignored while it runs.

## 16.2 Apple-inspired toggle

No JavaScript. The knob stretches towards its destination while held, then slides on a spring with no bounce.

```html
<label class="switch">
  <input type="checkbox" role="switch">
  <span class="switch__track" aria-hidden="true"><span class="switch__knob"></span></span>
  <span>Notifications</span>
</label>
```

```css
.switch { position: relative; display: inline-flex; align-items: center; gap: 12px; min-height: 44px; cursor: pointer; }
.switch input { position: absolute; inset: 0; margin: 0; opacity: 0; cursor: inherit; }   /* still focusable */
.switch__track {
  --w: 39px; width: 64px; height: 28px; padding: 2px; box-sizing: border-box; border-radius: 999px; background: #e4e4e4;
  transition: background-color var(--t-swap) var(--ease-swap);
}
.switch__knob {
  display: block; width: var(--w); height: 24px; border-radius: 999px; background: #fff;
  transition: translate 426ms var(--spring), width var(--t-swap) var(--ease-out);
}
.switch input:checked + .switch__track { background: #34c759; }
.switch input:checked + .switch__track .switch__knob { translate: calc(60px - var(--w)) 0; }
.switch:active .switch__track { --w: 44px; }         /* the knob stretches toward its destination while held */
.switch input:focus-visible + .switch__track { outline: 2px solid #1f66ff; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  .switch__knob { transition: none; }
  .switch:active .switch__track { --w: 39px; }
}
[data-theme="dark"] .switch input:not(:checked) + .switch__track { background: #2e2e30; }
```

- Sizes match the current iPhone switch, measured from Apple's pictures on 1 January 2027 (27.6).
- It is a real checkbox, so keyboard and screen readers work.
- Tapping twice quickly reverses it smoothly, because it uses a transition and not keyframes.

## 16.3 Smooth modal transition

The native `<dialog>` element, with an entrance and an exit in pure CSS.

```html
<button type="button" id="open">Share</button>

<dialog class="modal" id="share" aria-labelledby="share-title">
  <h2 id="share-title">Share this project</h2>
  <p>Anyone with the link can view it.</p>
  <form method="dialog"><button class="btn">Done</button></form>
</dialog>
```

```css
.modal {
  width: min(420px, calc(100vw - 32px)); padding: 24px; border: 0; border-radius: 20px;
  background: #fff; box-shadow: var(--shadow-modal);
  /* the closed state: also where the exit animation ends */
  opacity: 0; scale: .98;
  transition: opacity var(--t-dialog-out) var(--ease-fade), scale var(--t-dialog-out) var(--ease-out),
              display var(--t-dialog-out) allow-discrete, overlay var(--t-dialog-out) allow-discrete;
}
.modal[open] { opacity: 1; scale: 1; transition-duration: var(--t-dialog-in); }
@starting-style { .modal[open] { opacity: 0; scale: .96; } }      /* where the entrance begins */

.modal::backdrop {
  background: rgb(0 0 0 / 0);
  transition: background-color var(--t-dialog-out) linear,
              display var(--t-dialog-out) allow-discrete, overlay var(--t-dialog-out) allow-discrete;
}
.modal[open]::backdrop { background: rgb(0 0 0 / .32); transition-duration: var(--t-dialog-in); }
@starting-style { .modal[open]::backdrop { background: rgb(0 0 0 / 0); } }

/* Reduced motion: the fade stays, the scale goes */
@media (prefers-reduced-motion: reduce) {
  .modal { scale: 1; }
  @starting-style { .modal[open] { opacity: 0; scale: 1; } }
}
```

```js
const modal = document.querySelector("#share");
document.querySelector("#open").addEventListener("click", () => modal.showModal());   // traps focus, Escape closes
modal.addEventListener("click", (e) => {                                              // click on the backdrop closes
  if (e.target !== modal) return;
  const r = modal.getBoundingClientRect();
  const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
  if (!inside) modal.close();
});
```

- The browser traps focus, closes on Escape and returns focus to the button.
- It closes faster than it opens: 180 ms against 250 ms.
- Browsers without `allow-discrete` for `display` skip the exit animation. The dialog still closes.

## 16.4 Expanding navigation menu

One glass surface grows from a bar into a menu, the way DNYX's own site turns its header into a pill.

```tsx
"use client";
import { useEffect, useId, useRef, useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { spring } from "./motion-tokens";

const links = ["Work", "Studio", "Services", "Journal", "Contact"];

export function ExpandingNav() {
  const [open, setOpen] = useState(false);
  const listId = useId();
  const button = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setOpen(false);
      button.current?.focus();
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, [open]);

  return (
    // One surface for both states. Radius is set in style so Motion can correct it while resizing.
    <motion.nav layout aria-label="Main" className="nav glass" data-open={open}
      style={{ borderRadius: 24 }} transition={spring.morph}>
      <motion.div layout="position" className="nav__bar" transition={spring.morph}>
        <a href="#home">MSY</a>
        <button ref={button} type="button" aria-expanded={open} aria-controls={listId} onClick={() => setOpen(!open)}>
          {open ? "Close" : "Menu"}
        </button>
      </motion.div>
      <AnimatePresence initial={false} mode="popLayout">
        {open && (
          <motion.ul id={listId} key="links" layout="position" className="nav__list"
            exit={{ opacity: 0, transition: { duration: 0.12 } }}>
            {links.map((name, i) => (
              <motion.li key={name}
                initial={{ opacity: 0, y: -6 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.06 + i * 0.025, y: spring.ui, opacity: { delay: 0.06 + i * 0.025, duration: 0.18 } }}>
                <a href={`#${name.toLowerCase()}`} onClick={() => setOpen(false)}>{name}</a>
              </motion.li>
            ))}
          </motion.ul>
        )}
      </AnimatePresence>
    </motion.nav>
  );
}
```

```css
.nav { position: fixed; top: 16px; left: 50%; translate: -50% 0; width: 260px; overflow: clip; z-index: 10; }
.nav[data-open="true"] { width: min(360px, calc(100vw - 32px)); }
.nav__bar { display: flex; justify-content: space-between; align-items: center; height: 48px; padding: 0 8px 0 18px; }
.nav__bar button { min-height: 36px; padding: 0 14px; border: 0; border-radius: 999px; background: rgb(0 0 0 / .06); cursor: pointer; }
.nav__list { list-style: none; margin: 0; padding: 4px 10px 12px; }
.nav__list a { display: block; padding: 12px 8px; font-size: 22px; letter-spacing: -.02em; }
```

- The links arrive 25 ms apart. This is a full navigation, like the one on apple.com. Do not stagger ordinary dropdown menus.
- The old state never fades to a new one. The same element changes size, so opening and closing can be reversed at any point.
- If the page behind should not be used while it is open, add a scrim.

## 16.5 Shared-element transition

A card in a grid grows into its detail view. The image and title travel with it.

```tsx
"use client";
import { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { spring } from "./motion-tokens";

type Item = { id: string; title: string; src: string; text: string };

export function Gallery({ items }: { items: Item[] }) {
  const [openId, setOpenId] = useState<string | null>(null);
  const opener = useRef<HTMLElement | null>(null);
  const item = items.find((i) => i.id === openId);

  // Once closed, the grid is no longer inert, so focus can go back to the card that opened it
  useEffect(() => { if (!openId) opener.current?.focus({ preventScroll: true }); }, [openId]);

  return (
    <>
      <div className="grid" inert={!!item}>
        {items.map((i) => (
          <motion.button key={i.id} type="button" layoutId={`card-${i.id}`} className="tile"
            style={{ borderRadius: 20 }} transition={spring.surface}
            onClick={(e) => { opener.current = e.currentTarget; setOpenId(i.id); }}>
            <motion.img layoutId={`img-${i.id}`} src={i.src} alt="" style={{ borderRadius: 12 }} transition={spring.surface} />
            <motion.span layoutId={`title-${i.id}`} layout="position" transition={spring.surface}>{i.title}</motion.span>
          </motion.button>
        ))}
      </div>
      <AnimatePresence>
        {item && <Detail key={item.id} item={item} onClose={() => setOpenId(null)} />}
      </AnimatePresence>
    </>
  );
}

function Detail({ item, onClose }: { item: Item; onClose: () => void }) {
  const closeButton = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    closeButton.current?.focus({ preventScroll: true });
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, []);

  return (
    <div className="detail" role="dialog" aria-modal="true" aria-label={item.title}>
      <motion.div className="detail__scrim" onClick={onClose}
        initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: 0.2 }} />
      <motion.article layoutId={`card-${item.id}`} className="detail__card" style={{ borderRadius: 28 }} transition={spring.surface}>
        <motion.img layoutId={`img-${item.id}`} src={item.src} alt="" style={{ borderRadius: 16 }} transition={spring.surface} />
        <motion.h2 layoutId={`title-${item.id}`} layout="position" transition={spring.surface}>{item.title}</motion.h2>
        {/* everything that did not exist before fades in once the shape is about halfway */}
        <motion.p initial={{ opacity: 0, y: 8 }} exit={{ opacity: 0, transition: { duration: 0.1 } }}
          animate={{ opacity: 1, y: 0, transition: { delay: 0.18, duration: 0.25, ease: [0.22, 1, 0.36, 1] } }}>
          {item.text}
        </motion.p>
        <button ref={closeButton} type="button" className="detail__close" onClick={onClose}>Close</button>
      </motion.article>
    </div>
  );
}
```

```css
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 16px; }
.tile { padding: 8px; border: 0; background: #fff; text-align: left; font: 500 16px/1.4 system-ui, sans-serif; cursor: pointer; }
.tile img, .detail__card img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; }
.tile span { display: inline-block; padding: 10px 8px 4px; }
.detail { position: fixed; inset: 0; display: grid; place-items: center; padding: 16px; z-index: 20; }
.detail__scrim { position: absolute; inset: 0; background: rgb(0 0 0 / .32); }
.detail__card { position: relative; width: min(560px, 100%); padding: 12px; background: #fff; }
.detail__card h2 { display: inline-block; margin: 16px 12px 4px; font: 600 24px/1.2 system-ui, sans-serif; letter-spacing: -.02em; }
.detail__card p { margin: 0 12px 16px; }
.detail__close { position: absolute; top: 20px; right: 20px; min-height: 36px; padding: 0 14px; border: 0; border-radius: 999px; }
```

- `layoutId` links the two states. Radius is set in `style`, so Motion can keep the corners round.
- Text that did not exist before waits until the shape is about half way.
- The grid is `inert` while the detail is open, and focus returns to the card you came from.

## 16.6 Animated product card

The card stays still on hover. The light changes: a deeper shadow fades in and the image moves closer inside its frame.

```html
<a class="product" href="#buds">
  <span class="product__media"><img src="buds.svg" alt="" width="640" height="480"></span>
  <span class="product__body">
    <strong>Studio Buds</strong>
    <span class="product__more">Learn more <span class="product__arrow" aria-hidden="true">→</span></span>
  </span>
</a>
```

```css
.product {
  position: relative; display: block; width: 320px; padding: 8px; border-radius: 24px;   /* 24 − 8 = 16 inside */
  color: #111; background: #fff; text-decoration: none; box-shadow: var(--shadow-rest);
  transition: scale 200ms var(--ease-out);
}
.product::after {                                        /* the lifted shadow, faded in instead of animated */
  content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
  box-shadow: var(--shadow-float); opacity: 0; transition: opacity 250ms var(--ease-fade);
}
.product__media { display: block; overflow: clip; border-radius: 16px; background: #f2f2f5; }
.product__media img { display: block; width: 100%; height: auto; transition: scale 600ms var(--ease-out); }
.product__body { display: flex; justify-content: space-between; align-items: baseline; padding: 14px 8px 8px; }
.product__more { font-size: 14px; color: #6b6b6b; }
.product__arrow { display: inline-block; transition: translate 200ms var(--ease-out); }

@media (hover: hover) and (pointer: fine) {
  .product:hover::after { opacity: 1; transition-duration: 200ms; }
  .product:hover img { scale: 1.03; }
  .product:hover .product__arrow { translate: 3px 0; }
}
.product:active { scale: .99; transition-duration: 100ms; }     /* large surface, so a smaller press */
.product:focus-visible { outline: 2px solid #1f66ff; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { .product:hover img, .product:active { scale: 1; } .product:hover .product__arrow { translate: 0; } }
```

- The large shadow sits on a pseudo-element and only its opacity changes. Animating `box-shadow` itself repaints every frame.
- Hover applies only to devices that really hover, so nothing gets stuck on phones.

## 16.7 Scroll-triggered product showcase

Scroll moves through an image sequence, holding still where there is something to read. No library needed.

```html
<section class="film" id="film">
  <div class="film__stage">
    <img class="film__still" src="frames/000.webp" width="1600" height="900" alt="The product, closed, seen from the front" fetchpriority="high">
    <canvas class="film__canvas" aria-hidden="true"></canvas>
    <p class="film__cap" data-in=".18" data-out=".32">Machined from one block.</p>
    <p class="film__cap" data-in=".60" data-out=".74">Opens with one finger.</p>
  </div>
</section>
```

```css
/* Without JavaScript, or with reduced motion: a still image followed by its captions */
.film__still { display: block; width: 100%; height: auto; }
.film__canvas { display: none; }

/* The pinned layout exists only once the script is running */
.film.is-live { height: 450vh; }
.film.is-live .film__stage { position: sticky; top: 0; height: 100svh; overflow: clip; }
.film.is-live :is(.film__still, .film__canvas) { display: block; position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.film.is-live .film__canvas { opacity: 0; }
.film.is-live.is-ready .film__canvas { opacity: 1; }
.film.is-live .film__cap { position: absolute; inset-inline: 0; bottom: 12svh; margin: 0; text-align: center; opacity: 0; }
@media (max-width: 760px) { .film.is-live { height: 320vh; } }
```

```js
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

export function scrollFilm(section, { count, src, keys, tau = 0.09, inFlight = 5 }) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return () => {};
  section.classList.add("is-live");

  const canvas = section.querySelector("canvas");
  const ctx = canvas.getContext("2d");
  const captions = [...section.querySelectorAll("[data-in]")];
  const frames = new Array(count);
  let frame = 0, drawn = -1, last = 0, visible = true, alive = true, raf = 0;

  // Load coarse to fine: first, last, then every 32nd, 16th, 8th …
  const order = [...new Set([0, count - 1])];
  for (let step = 32; step >= 1; step >>= 1)
    for (let i = 0; i < count; i += step) if (!order.includes(i)) order.push(i);
  let next = 0;
  const load = async () => {
    while (alive && next < order.length) {
      const i = order[next++];
      const img = new Image();
      img.src = src(i);
      try { await img.decode(); frames[i] = img; drawn = -1; } catch { /* a neighbour covers a missing frame */ }
      if (i === 0 && frames[0]) requestAnimationFrame(() => section.classList.add("is-ready"));
    }
  };
  for (let k = 0; k < inFlight; k++) load();

  const nearest = (i) => { for (let d = 0; d < count; d++) { const f = frames[i - d] || frames[i + d]; if (f) return f; } };

  // Scroll progress → frame. Two keys with the same frame make a hold.
  const frameAt = (p) => {
    for (let i = 1; i < keys.length; i++) {
      const [p0, f0] = keys[i - 1], [p1, f1] = keys[i];
      if (p <= p1) return f0 + (f1 - f0) * (p1 > p0 ? clamp((p - p0) / (p1 - p0)) : 1);
    }
    return keys[keys.length - 1][1];
  };

  const sizes = new ResizeObserver(() => {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(canvas.clientWidth * dpr);
    canvas.height = Math.round(canvas.clientHeight * dpr);
    drawn = -1;
  });
  sizes.observe(canvas);
  const seen = new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { rootMargin: "50% 0px" });
  seen.observe(section);

  const tick = (now) => {
    raf = requestAnimationFrame(tick);
    const dt = last ? Math.min(0.1, (now - last) / 1000) : 1 / 60;
    last = now;
    if (!visible) return;

    const box = section.getBoundingClientRect();
    const p = clamp(-box.top / (box.height - innerHeight));
    const want = frameAt(p);
    frame += (want - frame) * (tau ? 1 - Math.exp(-dt / tau) : 1);    // tau: catch-up time in seconds
    if (Math.abs(want - frame) < 0.02) frame = want;

    const i = Math.round(frame);
    const img = i !== drawn && nearest(i);
    if (img) {
      const s = Math.max(canvas.width / img.naturalWidth, canvas.height / img.naturalHeight);
      const w = img.naturalWidth * s, h = img.naturalHeight * s;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
      if (frames[i]) drawn = i;
    }
    for (const c of captions) {
      const a = +c.dataset.in, b = +c.dataset.out;                    // fades over 4% of the scene on each side
      c.style.opacity = Math.min(clamp((p - a + 0.04) / 0.04), clamp((b + 0.04 - p) / 0.04)).toFixed(3);
    }
  };
  raf = requestAnimationFrame(tick);

  return () => { alive = false; cancelAnimationFrame(raf); sizes.disconnect(); seen.disconnect(); section.classList.remove("is-live", "is-ready"); };
}
```

```js
scrollFilm(document.querySelector("#film"), {
  count: 120,
  src: (i) => `frames/${String(i).padStart(3, "0")}.webp`,
  keys: [[0, 0], [0.18, 30], [0.32, 30], [0.6, 85], [0.74, 85], [1, 119]],   // move, hold, move, hold, move
});
```

- `keys` maps scroll to frames. Two keys with the same frame make a **hold**.
- Frames load coarse to fine, so fast scrolling always finds something close to show.
- With reduced motion or no JavaScript, the visitor sees a still image followed by the captions.
- It returns a function that removes everything. Call it when the component unmounts.
- Keep 120 frames under about 6 MB in total, and use smaller files on phones.

## 16.8 Smooth page transition

Two versions: one for ordinary multi-page sites with no JavaScript, and one for single-page apps.

```css
/* In the stylesheet of every page on the same site */
@view-transition { navigation: auto; }

::view-transition-old(root) { animation: page-out 120ms cubic-bezier(.4, 0, .6, 1) both; }
::view-transition-new(root) { animation: page-in 280ms cubic-bezier(.22, 1, .36, 1) 60ms both; }
@keyframes page-out { to { opacity: 0; } }
@keyframes page-in { from { opacity: 0; translate: 0 8px; } }

/* Keep the header still, and let one image travel between pages */
.site-header { view-transition-name: header; }
::view-transition-group(hero) { animation-duration: 400ms; animation-timing-function: cubic-bezier(.22, 1, .36, 1); }

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*) { animation: none; }
  ::view-transition-new(root) { animation: page-fade 150ms linear both; }
}
@keyframes page-fade { from { opacity: 0; } }
```

```js
// Single-page apps: name the clicked image, swap the page, let the browser animate between them
export async function navigate(thumb, render) {
  if (!document.startViewTransition) return render();
  thumb.style.viewTransitionName = "hero";
  const transition = document.startViewTransition(async () => {
    thumb.style.viewTransitionName = "";
    await render();                               // must place an element with view-transition-name: hero
  });
  await transition.finished;
  document.querySelector("main h1")?.focus({ preventScroll: true });   // needs tabindex="-1"
}
```

- Give the matching image on the other page `view-transition-name: hero` and it travels between pages.
- A name must be unique on the page at that moment, or the transition is skipped.
- Browsers without support simply change page. Nothing breaks.

## 16.9 Premium loading indicator

A quiet activity indicator and a progress bar.

```html
<div class="loader" role="status"><span class="visually-hidden">Loading</span></div>

<div class="bar" role="progressbar" aria-label="Uploading" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
  <span class="bar__fill"></span>
</div>
```

```css
/* Eight soft spokes that fade in turn, in the spirit of the system activity indicator */
.loader {
  width: 28px; aspect-ratio: 1; border-radius: 50%; color: #6b6b6b;
  background: conic-gradient(from 0deg, transparent 8%, currentColor);
  -webkit-mask: repeating-conic-gradient(#000 0 14deg, transparent 18deg 41deg, #000 45deg), radial-gradient(closest-side, transparent 52%, #000 54% 96%, transparent);
          mask: repeating-conic-gradient(#000 0 14deg, transparent 18deg 41deg, #000 45deg), radial-gradient(closest-side, transparent 52%, #000 54% 96%, transparent);
  -webkit-mask-composite: source-in; mask-composite: intersect;
  animation: spokes 800ms steps(8) infinite;               /* steps, so it ticks rather than slides */
}
@keyframes spokes { to { rotate: 1turn; } }

.bar { height: 4px; border-radius: 999px; background: #e6e6ea; overflow: clip; }
.bar__fill { display: block; height: 100%; border-radius: inherit; background: #111; scale: var(--p, 0) 1; transform-origin: 0 50%;
  transition: scale 400ms var(--ease-out); }

.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```

```js
export function setProgress(bar, value) {                    // 0 to 100
  bar.style.setProperty("--p", value / 100);
  bar.setAttribute("aria-valuenow", Math.round(value));
}
```

- Show the indicator only after about 300 ms.
- Use the bar whenever you know the real progress. Never fake it.
- The spokes tick in steps. A smooth rotation looks like a generic spinner.

## 16.10 Glass floating panel

A panel you can throw. It lands in the corner the throw was heading for and keeps the speed of your hand.

```tsx
"use client";
import { useRef } from "react";
import type { KeyboardEvent, ReactNode } from "react";
import { animate, motion, useDragControls, useMotionValue, useReducedMotion } from "motion/react";
import { spring } from "./motion-tokens";

const project = (v: number, d = 0.99) => ((v / 1000) * d) / (1 - d);        // how far a throw would coast
const nearest = (p: number, stops: number[]) => stops.reduce((a, b) => (Math.abs(b - p) < Math.abs(a - p) ? b : a));

export function FloatingPanel({ children }: { children: ReactNode }) {
  const area = useRef<HTMLDivElement>(null);
  const panel = useRef<HTMLDivElement>(null);
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const controls = useDragControls();
  const reduce = useReducedMotion();
  const dragged = useRef(false);

  const limits = () => {
    const a = area.current!, b = panel.current!;
    return { right: a.clientWidth - b.offsetWidth, bottom: a.clientHeight - b.offsetHeight };
  };
  const moveTo = (tx: number, ty: number, vx = 0, vy = 0) => {
    if (reduce) { x.set(tx); y.set(ty); return; }
    animate(x, tx, { ...spring.flick, velocity: vx });                       // hand the finger's speed to the spring
    animate(y, ty, { ...spring.flick, velocity: vy });
  };
  const release = (vx: number, vy: number) => {
    const { right, bottom } = limits();
    moveTo(nearest(x.get() + project(vx), [0, right]), nearest(y.get() + project(vy), [0, bottom]), vx, vy);
  };
  // The same result without dragging: click the handle to change side, or use the arrow keys
  const onClick = () => {
    if (dragged.current) { dragged.current = false; return; }
    const { right } = limits();
    moveTo(x.get() > right / 2 ? 0 : right, y.get());
  };
  const onKeyDown = (e: KeyboardEvent) => {
    const { right, bottom } = limits();
    const to = { ArrowLeft: [0, y.get()], ArrowRight: [right, y.get()], ArrowUp: [x.get(), 0], ArrowDown: [x.get(), bottom] }[e.key];
    if (to) { e.preventDefault(); moveTo(to[0], to[1]); }
  };

  return (
    <div ref={area} className="dock-area">
      <motion.div ref={panel} className="glass panel" style={{ x, y }}
        drag dragListener={false} dragControls={controls} dragMomentum={false}
        dragConstraints={area} dragElastic={0.18}
        onDragStart={() => { dragged.current = true; }}
        onDragEnd={(_, info) => release(info.velocity.x, info.velocity.y)}
        initial={{ opacity: 0, scale: 0.96 }} animate={{ opacity: 1, scale: 1 }}
        transition={{ scale: spring.surface, opacity: { duration: 0.2 } }}>
        <button type="button" className="panel__grip" aria-label="Move panel" onClick={onClick} onKeyDown={onKeyDown}
          onPointerDown={(e) => { dragged.current = false; controls.start(e); }} />
        {children}
      </motion.div>
    </div>
  );
}
```

```css
.dock-area { position: fixed; inset: 16px; pointer-events: none; z-index: 30; }
.panel { width: 280px; padding: 20px 16px 16px; pointer-events: auto; font-weight: 500; }
.panel__grip { position: absolute; inset: 0 0 auto; width: 100%; height: 28px; border: 0; padding: 0; background: none; cursor: grab; touch-action: none; }
.panel__grip::after { content: ""; position: absolute; top: 8px; left: 50%; width: 36px; height: 5px; border-radius: 99px; background: rgb(0 0 0 / .2); translate: -50% 0; }
.panel__grip:active { cursor: grabbing; }
```

- The landing corner is chosen from where the throw *would* have ended, not from where you let go. This is Apple's method from *Designing Fluid Interfaces*.
- It also moves without dragging: click the handle to change side, or use the arrow keys.
- Use at most one or two real glass surfaces on screen.

## 16.11 The test results

| Example | Checks | What was confirmed |
|---|---|---|
| Button | 6 | Press at .97, 44 px tall, no spinner for short tasks, constant width |
| Toggle | 6 | No overshoot, no jump on a double tap, works with Space. Resized on 1 January 2027: only its geometry and colours were checked again. |
| Modal | 7 | Entrance and exit play, focus returns, can be interrupted |
| Navigation | 7 | Stays centred, reverses half way, Escape works, exact size on return |
| Shared element | 6 | Starts from the card's own position, recovers when closed half way |
| Card | 1 | Shadow and image change, card stays still |
| Showcase | 4 | Correct frame at eight scroll positions, captions only during holds, full cleanup |
| Pages | 2 | The browser ran a real cross-page transition; the image morphed in the single-page version |
| Loader | 1 | Bar width and announced value match |
| Panel | 6 | Docks in the right corner, small drags spring back, click and arrow keys work |

Snippets in the *other* chapters are shorter illustrations. They were not run one by one.

---

# 17. Performance optimisation

A beautiful animation that drops frames looks cheaper than none.

## 17.1 The budget

| Screen | Time per frame |
|---|---|
| 60 Hz | 16.7 ms |
| 120 Hz (recent iPhones, iPads, laptops) | 8.3 ms |

Your code gets roughly half of that. The browser needs the rest.

## 17.2 What is cheap and what is not

| Cost | Properties | Use |
|---|---|---|
| **Cheap** (compositor only) | `transform`, `translate`, `scale`, `rotate`, `opacity` | Freely |
| **Medium** (repaints a layer) | `filter`, `clip-path`, `mask-position`, `background-color`, `color` | Small areas, short times |
| **Expensive** (repaint) | `box-shadow`, `border-radius`, gradients, `backdrop-filter` | Swap for an opacity fade |
| **Very expensive** (layout) | `width`, `height`, `top`, `left`, `margin`, `font-size`, `letter-spacing` | Avoid, or use FLIP |

**FLIP** gives you a size change at the price of a transform: measure before, change the layout, measure after, then animate the difference with `transform`. Motion's `layout` and GSAP Flip do it for you.

**Reasonable exceptions.** A single small element such as an accordion, a tooltip's width or a growing search bar may animate its real size. The cost depends on how much of the page has to move with it.

## 17.3 Rules

1. **Never animate `transition: all`.** Name the properties.
2. **Do not read layout inside a frame loop.** Reading `getBoundingClientRect()` after writing a style forces the browser to recalculate. This is layout thrashing. Read everything first, then write. Better still, measure once and again on resize.
3. **One frame loop** for the page. Lenis first, then animation, then WebGL.
4. **Use elapsed time, not frame counts:** `x += (target - x) * (1 - Math.exp(-9 * dt))`.
5. **Do not set React state on every frame.** Use motion values or refs.
6. **Stop when nobody is looking.** Pause loops off screen with `IntersectionObserver`, and when the tab is hidden.
7. **Give `x`, `y` and `scale` on one element the same transition.** Motion can then combine them into a single off-thread animation.
8. **Do not add JavaScript for something CSS does.** Hover, press, focus and simple entrances need none.

9. **Do not animate a CSS variable to drive a transform.** It is [never hardware accelerated](https://motion.dev/docs/performance), even though the transform would be. Animate the transform itself. For one small element following a pointer it is acceptable.
10. **Cheaper stand-ins.** Motion's performance guide suggests `filter: drop-shadow()` instead of `box-shadow`, and `clip-path: inset(0 round 24px)` instead of `border-radius`, where the look allows it. Fading a second shadow (17.6) is still the safest.

## 17.4 `will-change`

- Add it just before a heavy movement and remove it after.
- Never apply it to many elements. Each one costs graphics memory.
- Never use `will-change: backdrop-filter`. It has been reported to crash iPhones.
- Avoid it on small icons that scale up, or they stay blurry.

## 17.5 Blur and glass

| Rule | Reason |
|---|---|
| Animated blur up to 8 px on small elements, 14 px on a whole view for under 400 ms | Cost grows with radius *and* area |
| Keep `backdrop-filter` radius constant | Animating it re-blurs the page every frame |
| At most three glass surfaces visible on a phone | |
| Fade between a sharp and a pre-blurred copy for large images | Only opacity animates |
| End with `filter: none` | A leftover `blur(0)` keeps the layer alive |

## 17.6 Shadows

Put the bigger shadow on a pseudo-element and fade its opacity (code in chapter 14).

## 17.7 Images, video and 3D

- Reserve space with `width` and `height`, so nothing jumps when media loads.
- Never hide or fade the main hero image or headline while waiting for fonts or scripts. It delays the largest paint.
- Cap canvas pixel ratio at 2. Going from 2 to 3 more than doubles the work.
- Load 3D only when it is near the viewport, behind a poster image.
- With React Three Fiber use `frameloop="demand"` when the scene is still.

## 17.8 Phones

- Test on a real mid-range phone. A fast laptop hides everything.
- Shorten pinned scenes and turn off parallax, tilt and pointer effects.
- Use `svh` units for full-height stages.
- Do not smooth touch scrolling.
- Low Power Mode caps iPhones at 30 frames per second and blocks autoplay video. Always have a still.

## 17.9 Cleaning up

| Created | Clean up with |
|---|---|
| GSAP tweens, ScrollTriggers, SplitText in React | `useGSAP(…, { scope })` does it for you |
| GSAP outside React | `const ctx = gsap.context(fn, root)`, then `ctx.revert()` |
| `gsap.ticker.add(fn)` | `gsap.ticker.remove(fn)` |
| Lenis | `lenis.destroy()` |
| Event listeners | `AbortController`, one `abort()` removes them all |
| `IntersectionObserver`, `ResizeObserver` | `.disconnect()` |
| `requestAnimationFrame` | `cancelAnimationFrame(id)` |
| Three.js geometry, materials, textures | `.dispose()`. R3F does most of it. |

Symptom of missing cleanup: the site gets slower after each page change.

## 17.10 Traps that only appear in production

- **Minified durations.** Tools rewrite `300ms` as `.3s`. JavaScript that reads a CSS duration with `parseFloat` then gets 0.3.
- **Scroll timelines.** One minifier (lightningcss 1.33, used by Vite 8) was reported to merge `animation-timeline` into the `animation` shorthand, which breaks it. Check the built CSS.
- **`var()` easing inside `@keyframes`** has been reported to fail silently in Chromium. Write the numbers out there. Variables are fine in `transition` and `animation`.

## 17.11 How to check

1. Chrome DevTools, **Performance** panel, CPU slowdown 4×. Record the animation.
2. Look for long tasks over 50 ms, and for purple *Layout* bars in every frame.
3. **Rendering** panel: turn on *Paint flashing*. Green flashes on every frame mean repainting.
4. Turn on *Layout Shift Regions*.
5. Scroll slowly, flick fast, then scroll back up.
6. Repeat on a phone.

---

# 18. Accessibility and reduced motion

Some people get dizzy, nauseous or lose focus because of motion. Reduced motion is a design to be made, not a switch that turns everything off.

## 18.1 What to do under reduced motion

| Motion | Do this |
|---|---|
| **Remove** | Parallax, zooms, spins, pinned scrubbing, smooth scrolling, auto-play, idle loops, 3D camera moves |
| **Replace with a fade of 150 to 200 ms** | Slides, scale entrances, page transitions, morphs, **anything that blurs** |
| **Keep** | Opacity, colour, focus rings, spinners, direct dragging |
| **Tighten** | Springs lose all bounce |

This follows [Apple's accessibility guidance](https://developer.apple.com/design/human-interface-guidelines/accessibility): tighten springs, tie motion to gestures, avoid depth changes, replace slides with fades, and avoid animating into or out of blur.

**Do not** use this common snippet as your solution. It also kills useful fades and makes state changes abrupt:

```css
/* Not recommended */
*, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
```

**Do** change the tokens, so every component adapts by itself:

```css
@media (prefers-reduced-motion: reduce) {
  :root {
    --d-small: 0px; --d-medium: 0px; --d-large: 0px; --d-section: 0px;   /* no travel */
    --scale-press: 1; --scale-enter: 1; --blur: 0px;                     /* no scale, no blur */
    --t-reveal: 200ms; --t-hero: 200ms; --t-sheet-in: 200ms; --t-dialog-in: 200ms;
    --stagger: 0ms; --stagger-hero: 0ms;
  }
  html { scroll-behavior: auto; }
}
```

## 18.2 In each tool

| Tool | How |
|---|---|
| CSS | `@media (prefers-reduced-motion: reduce)` |
| Motion | `<MotionConfig reducedMotion="user">` at the root. Also handle scroll-linked values with `useReducedMotion()`. |
| GSAP | Create motion inside `gsap.matchMedia()` with `(prefers-reduced-motion: no-preference)` |
| Lenis | Respects it by default in current versions |
| View Transitions | Set animations to `none` on the pseudo-elements |
| Three.js / R3F | Jump the camera, stop idle motion, render one still |
| Lottie, Rive | No built-in support found. Check the setting yourself before autoplay. |
| Video | Show the poster with a play button |

> With `reducedMotion="user"`, Motion's layout animations become instant cuts. Add a short opacity fade so the change is still noticeable.

React components should listen for changes, because people can switch the setting while your page is open.

## 18.3 Rules that apply to everyone

| Rule | Standard |
|---|---|
| Nothing flashes more than three times a second | WCAG 2.3.1, level A |
| Anything that moves on its own for more than 5 seconds can be paused | WCAG 2.2.2, level A |
| Motion triggered by interaction can be turned off | WCAG 2.3.3, level AAA |
| A sticky element never fully covers the focused item | WCAG 2.4.11, level AA |
| Text contrast of at least 4.5:1, or 3:1 for large text, **on every frame** | WCAG 1.4.3, level AA |
| Motion is never the only signal | Apple guidelines |

## 18.4 Focus and keyboard

- Focus rings appear instantly. Never animate them.
- Actions triggered from the keyboard should not wait for animation.
- **Dialogs:** use the native `<dialog>` element with `showModal()`. It moves focus, traps it and closes with Escape. When closed, focus returns to the button that opened it.
- **Exiting elements** must not receive focus or clicks. Motion adds `inert` automatically from version 15. In older versions set `pointer-events: none`.
- **Every drag needs a button alternative.**
- Reveal content on focus as well as on scroll, so keyboard users never land on something invisible.
- Hide with `opacity`, not `visibility: hidden`, before a scroll reveal. Hidden visibility removes links from the tab order.

## 18.5 Screen readers

- Split text: full sentence in `aria-label`, pieces `aria-hidden`.
- Canvas and WebGL are silent. Describe the scene in HTML and put its controls outside.
- Rive has an experimental accessibility layer that is **off** by default.
- Status changes (Saved, Copied, 3 new messages) go in an `aria-live="polite"` region.
- Announce the final value of a counter, not every step.

## 18.6 Touch targets

44 × 44 px for touch. Apple's default is 44 × 44 pt and its minimum is 28 × 28 pt. If the visible control is smaller, extend its hit area:

```css
.icon-btn { position: relative; }
.icon-btn::after { content: ""; position: absolute; inset: 50% auto auto 50%; width: 44px; height: 44px; translate: -50% -50%; }
```

## 18.7 Quick test

1. Turn on reduced motion. In Windows: Settings, Accessibility, Visual effects, turn *Animation effects* off. In Chrome DevTools: Rendering, *Emulate prefers-reduced-motion*.
2. Is every piece of content visible? Does anything still slide, zoom or loop?
3. Unplug the mouse. Can you reach, open, use and close everything?
4. Turn off JavaScript. Is the text still there?
5. Zoom the page to 200%.

---

# 19. Recommended implementation workflows

## 19.1 The standard workflow

1. **Design the still version first.** If it is weak without motion, stop and fix it.
2. **List what moves and why.** One line each: element, trigger, job (feedback, continuity, hierarchy, explanation, character). Delete lines without a job.
3. **Assign a lane** to each line: interface or cinematic.
4. **Choose the one peak moment**, if it is a marketing page.
5. **Pick tokens** from chapter 8. Do not invent new numbers yet.
6. **Build the rough version** of everything before polishing anything. DNYX works this way: rough the whole base animation, then go back and refine.
7. **Fix the order and overlap.** Stagger comes last, once each move is right by itself.
8. **Add reduced motion, keyboard and no-JavaScript behaviour.** Do this before polishing, not after.
9. **Review in slow motion** (19.5).
10. **Remove something.** There is nearly always one effect too many.

## 19.2 By project type

| Project | Stack | Motion |
|---|---|---|
| **Dashboard** | CSS + Motion | Interface lane only. No entrance animation on data. Skeletons, menus, sheets, quiet number changes. |
| **App interface** | CSS + Motion | Springs, sheets, shared elements, gestures |
| **Marketing site** | CSS + Motion | 600 ms reveals on about half the sections, one signature moment |
| **Launch page** | CSS + Motion + GSAP, optional Lenis | One pinned showcase |
| **Portfolio** | CSS + Motion | Page transitions, hover previews, shared elements |
| **3D product page** | R3F + Motion, or image sequence | One interactive scene |
| **Launch video** | After Effects, or Remotion / HyperFrames in code | Full DNYX language, with styles picked from chapter 26 |

## 19.3 Writing the motion brief

Give this to a person or an AI agent before any code is written. Words like "smooth" are not enough.

```
Element:       Search bar → results panel
Trigger:       Click or "/" key
Lane:          Interface
Start state:   320 × 44 pill, radius 22
End state:     640 × 420 panel, radius 24
Movement:      width, height, radius together; morph spring
Contents:      old label out 120 ms; results in 200 ms after 70 ms, 4 px rise
Interruption:  Escape midway reverses from the current position
Reduced:       150 ms cross-fade, no size animation
Done when:     no text stretching, 60 fps at 4× CPU slowdown, focus lands in the input
```

## 19.4 Rebuilding a reference animation

DNYX recommends this as the fastest way to improve: take work you admire, rebuild it from scratch, then compare ([source](https://www.youtube.com/watch?v=mio5uSxh61o)).

1. Record the reference at 60 frames per second.
2. Make a sheet of frames:
   ```bash
   ffmpeg -ss 2 -t 1 -i ref.mp4 -vf "fps=30,scale=320:-1,tile=6x5" -frames:v 1 sheet.png
   ```
3. Note the first moving frame, the fastest frame and the last moving frame.
4. Read the easing from the fastest frame. Near the start means ease-out. In the middle means ease-in-out. Near the end means ease-in.
5. Correct the duration with the table in section 8.6.
6. Rebuild, record yours, and compare the two sheets side by side.

Learn the timing and structure. Never reuse someone else's logos, artwork or copy.

## 19.5 Reviewing motion

**Slow it down**
```js
document.getAnimations().forEach((a) => (a.playbackRate = 0.2));   // CSS, WAAPI and accelerated Motion animations
gsap.globalTimeline.timeScale(0.2);                                // GSAP
```

**Freeze a moment for screenshots**
```js
const t = new URLSearchParams(location.search).get("t");           // page.html?t=1.2
if (t !== null) masterTimeline.pause(Number(t));
```

**Look for these five faults**

| Fault | Sign |
|---|---|
| Start jump | First frame differs from the resting state |
| End jump | It snaps on the last frame, often the shadow or blur |
| Crossfade dip | Both layers half transparent, so the background shows through |
| Lingering element | The old item is still visible after the new one lands |
| Replay | The entrance runs again when you scroll back or return |

**Interruption test.** Click open and close five times quickly. It must never jump, queue up, or finish in the wrong state.

## 19.6 Final checklist

- [ ] Every animation has a job
- [ ] Interface feedback starts on press, not release
- [ ] Nothing bounces unless it was thrown
- [ ] Exits are shorter than entrances
- [ ] Popovers grow from their trigger
- [ ] No `transition: all`, no `scale(0)`
- [ ] Hover styles only on devices that can hover
- [ ] Interrupting works
- [ ] Reduced motion looks designed
- [ ] Works with the keyboard alone
- [ ] Text is visible without JavaScript
- [ ] No layout animation on large areas
- [ ] Listeners, timelines and loops are cleaned up
- [ ] Tested on a real phone
- [ ] One peak moment, everything else quiet

---

# 20. Reusable animation recipes

Short recipes to copy. Values use the tokens from chapter 8. Longer, tested examples are in chapter 16.

Each recipe names its lane: **UI** (the user is driving) or **CINE** (the page is telling a story).

## 20.1 Quick index

| I want | Recipe | Lane |
|---|---|---|
| Something to appear politely | A. Quiet entrance | UI |
| A menu to open from its button | B. Grow from the trigger | UI |
| Two icons or labels to swap | C. Soft swap | UI |
| A sheet from the bottom | D. Sheet | UI |
| A new item in a list | E. Make room, then arrive | UI |
| A number to change | F. Count or roll | UI |
| One shape to become another | G. Container morph | UI, CINE |
| A headline to arrive | H. Word rise | CINE |
| Two scenes to feel like one | I. Velocity cut | CINE |
| A list the machine is working through | J. Focus list | CINE |
| A window that opens from a selection | K. Selection frame | CINE |
| Life during a pause | L. Slow push | CINE |
| A glow that isn't cheap | M. Glow that cools | CINE |
| Text over a photo | N. Progressive blur | Both |
| A line of text to come into focus | O. Blur-slide | CINE |
| One word that keeps changing | P. Word slot | CINE |
| A big title to become a heading | Q. Title to label | CINE |
| The product to step back for one button | R. Interface steps aside | CINE |
| An interface to turn into the logo | S. Interface to logo | CINE |
| To compare two versions | T. Before and after | Both |
| One detail, then the whole picture | U. Crane pull-back | CINE |
| The product seen through a word | V. Type as a window | CINE |
| A sentence to fill as you read | W. Read-along | Both |

## 20.2 Interface recipes

### A. Quiet entrance

```css
.enter { transition: opacity 200ms var(--ease-fade), translate 250ms var(--ease-out); }
@starting-style { .enter { opacity: 0; translate: 0 8px; } }
```

### B. Grow from the trigger

```css
.menu { transform-origin: var(--origin, top left); transition: opacity var(--t-menu-in) var(--ease-fade), scale var(--t-menu-in) var(--ease-out); }
@starting-style { .menu { opacity: 0; scale: .97; } }
```

Set `--origin` to the side nearest the button. Radix provides this as `--radix-popover-content-transform-origin`.

### C. Soft swap

Both states sit in the same grid cell. The old one shrinks and blurs while the new one sharpens.

```css
.swap { display: inline-grid; } .swap > * { grid-area: 1 / 1; transition: opacity 250ms var(--ease-swap), scale 250ms var(--ease-swap), filter 250ms var(--ease-swap); }
.swap > [data-hidden] { opacity: 0; scale: .9; filter: blur(2px); }
```

### D. Sheet

```tsx
<motion.div initial={{ y: "100%" }} animate={{ y: 0 }}
  exit={{ y: "100%", transition: { duration: 0.25, ease: [0.32, 0.72, 0, 1] } }} transition={spring.sheet} />
```

If it can be dragged, close it when it is thrown faster than about 500 px/s or dragged 25% of its height (9.6).

### E. Make room, then arrive

```tsx
<AnimatePresence initial={false} mode="popLayout">
  {items.map((i) => (
    <motion.li layout key={i.id} initial={{ opacity: 0, scale: .97 }} animate={{ opacity: 1, scale: 1 }}
      exit={{ opacity: 0, transition: { duration: .12 } }} transition={spring.ui}>{i.name}</motion.li>
  ))}
</AnimatePresence>
```

### F. Count or roll

Use `font-variant-numeric: tabular-nums`, so the width doesn't jump. Count up **once**, when it first comes into view. In a dashboard, change the number instantly and tint it for 600 ms.

## 20.3 Morph recipes

### G. Container morph

```tsx
<motion.div layout style={{ borderRadius: open ? 28 : 999 }} transition={spring.morph} className="shell">
  <AnimatePresence mode="popLayout" initial={false}>
    <motion.div key={open ? "card" : "pill"} layout="position"
      initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0, transition: { delay: 0.07, duration: 0.2 } }}
      exit={{ opacity: 0, transition: { duration: 0.12 } }}>
      {open ? <Card /> : <Pill />}
    </motion.div>
  </AnimatePresence>
</motion.div>
```

- `.shell` needs `overflow: clip`, so contents never stick out.
- Start the exit and the shape together. New content follows about 70 ms later.
- For a video, raise the bounce by lowering damping from 21 to 14.

## 20.4 Cinematic recipes

### H. Word rise

```tsx
<h1 aria-label={text}>
  {text.split(" ").map((w, i) => (
    <motion.span aria-hidden key={i} style={{ display: "inline-block", whiteSpace: "pre" }}
      initial={{ opacity: 0, y: "0.5em", color: "var(--accent)" }}
      animate={{ opacity: 1, y: 0, color: "var(--text)" }}
      transition={{ delay: i * 0.08, duration: 0.6, ease: [0.22, 1, 0.36, 1], color: { delay: i * 0.08 + 0.1, duration: 0.3 } }}>
      {w + " "}
    </motion.span>
  ))}
</h1>
```

### I. Velocity cut

1. The old scene speeds up for 350 ms: scale 1 to 1.3, blur 0 to 8 px, `power3.in`.
2. Swap on the last frame.
3. The new scene continues the same move: scale .7 to 1, blur 8 to 0, 800 ms, `power3.out`.

Keep the background identical on both sides, or change it on exactly that frame. Code is in section 4.5.

### J. Focus list

```css
.list { mask-image: linear-gradient(transparent, #000 25% 75%, transparent); overflow: clip; }
.list li { opacity: .35; transition: opacity 250ms var(--ease-swap); }
.list li[aria-current] { opacity: 1; }
.list ul { transition: translate 500ms var(--ease-out); translate: 0 calc(var(--i) * -1 * var(--row)); }
```

Step `--i` every 900 to 1200 ms. Pause when it is off screen. Use it only where the product really does work through steps.

### K. Selection frame

1. Four 6 px squares in the accent colour gather round the active row: 250 ms, from 8 px further out.
2. Hold for 400 ms.
3. A card opens inside them with the `morph` spring. The squares are children of the card, so they stay on its corners.
4. Meanwhile the list behind goes to `opacity: .4; filter: blur(3px)`.

### L. Slow push

```css
@media (prefers-reduced-motion: no-preference) {
  .hold { animation: push 6s cubic-bezier(.6, 0, .4, 1) both; }
  @keyframes push { to { scale: 1.02; } }
}
```

Only on images and product shots. Never on text or controls.

### M. Glow that cools

```css
.glow::after { content: ""; position: absolute; inset: -20%; z-index: -1; opacity: 0;
  background: radial-gradient(closest-side, var(--accent), transparent); animation: cool 700ms ease-out; }
@keyframes cool { 25% { opacity: .25; } }
```

### N. Progressive blur

```css
.photo::after { content: ""; position: absolute; inset: 50% 0 0;
  background: linear-gradient(transparent, rgb(0 0 0 / .45)); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px);
  -webkit-mask-image: linear-gradient(transparent, #000 55%); mask-image: linear-gradient(transparent, #000 55%); }
```

Check that the text has enough contrast *without* the blur too.

### Recipes O to W: from the film library

These nine come from [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft). Their official IDs, in order: `blur-slide`, `pill-slot-cycle`, `title-demote-to-label`, `ui-strip-away-outro`, `input-morph-assemble`, `before-after-slider-scrub`, `crane-rise-reveal`, `text-as-mask`, `karaoke-fill-sync`. The full catalogue of 150 styles is chapter 26. The timings are the source's own, converted from 30 frames per second. The web code is my translation; it has not been run in the test suite of chapter 16. Play each one **once**, and show the finished state under reduced motion.

### O. Blur-slide

Rise, fade and sharpen must share **one** animation. Three separate ones drift, and the word arrives while still blurred.

```css
.w { display: inline-block; animation: rise 733ms cubic-bezier(.22, 1, .36, 1) both; animation-delay: calc(var(--i) * 133ms); }
@keyframes rise { from { opacity: 0; transform: translateY(.38em); filter: blur(.1em); } }
```

- Split by word, never by letter. With more than eight words, shorten the gap to about 80 ms.
- Start the second line before the first has finished. The source overlaps them by about 870 ms.
- More than 160 ms between words and people start counting them.

### P. Word slot

```tsx
<span className="slot">                      {/* display: inline-grid; everything inside shares one cell */}
  <span aria-hidden style={{ visibility: "hidden" }}>{widest}</span>
  <AnimatePresence mode="popLayout" initial={false}>
    <motion.span key={word} initial={{ y: "1.2em", opacity: 0, filter: "blur(12px)" }}
      animate={{ y: 0, opacity: 1, filter: "blur(0px)", transition: { duration: 0.27, ease: [0.215, 0.61, 0.355, 1] } }}
      exit={{ y: "-1.3em", opacity: 0, transition: { duration: 0.27, ease: "easeIn" } }}>{word}</motion.span>
  </AnimatePresence>
</span>
```

About 270 ms changing and 430 ms still, per word. Five to seven words of similar length. Keep the sentence aligned left, so it never shifts. **Stop on the final word** instead of looping. Wrap the sentence so that screen readers get one complete version.

### Q. Title to label

A large title stands for about 670 ms, then shrinks and travels to the top-left in **one** move, and stays as the section heading. The content starts 400 ms into the flight.

```tsx
<motion.h2 layoutId="section-title" transition={{ duration: 0.867, ease: [0.6, 0, 0.18, 1] }}>{title}</motion.h2>
```

Shrinking first and moving second reads as two actions. Keep the flight path clear.

### R. Interface steps aside

For a final action such as Publish. The interface leaves in about six meaningful layers, 130 ms apart, 470 ms each, accelerating away by 40 to 140 px. The pressed button stays, moves to the centre in 600 ms and grows to 1.5×. Then it gives way to the logo.

### S. Interface to logo

One spring moves position, size and corner radius together, from the input box to the logo shape.

```tsx
<motion.div layoutId="brand" style={{ borderRadius: open ? 34 : 0 }} transition={{ type: "spring", stiffness: 95, damping: 19 }} />
```

The source uses damping 15, which overshoots a little. 19 is the calmer MSY value.

### T. Before and after

A handle rests at 8%, is thrown to 76% in 400 ms, settles at 70%, pauses for 600 ms, then sweeps slowly back to 40% over 1.6 s. The fast-then-slow contrast is what makes people look. On a live page, run it once as a hint and then let the visitor drag it with a real `<input type="range">`.

### U. Crane pull-back

Start on one row at 3× and pull back to the whole dashboard over 3.4 s with `cubic-bezier(.2, 0, .25, 1)`. One progress value drives both the zoom and the focus point (the `look()` helper in section 15.2 does this). Let one small status change after the camera lands, so the still frame feels alive.

### V. Type as a window

The product plays inside large, heavy letters. The word shrinks to 0.965 for 270 ms, like a breath in, then opens to about 46× in 800 ms until the product fills the screen. Set `transform-origin` **inside a stroke** of a letter, never in its hole. It works only with dark or strongly coloured pictures.

### W. Read-along

```css
.line { --fill: calc(var(--p) * 108%);        /* --p from 0 to 1, set by scroll */
  background: linear-gradient(90deg, var(--ink) calc(var(--fill) - 8%), color-mix(in srgb, var(--ink) 13%, transparent) var(--fill));
  -webkit-background-clip: text; background-clip: text; color: transparent; }
```

One short line at a time. The faint text is decoration until it fills, so keep important information out of this effect or repeat it in plain text. Under forced colours, set `color: CanvasText`.

### Light and scanning lines

A travelling light or scanning line moves at a **constant** speed. This is the one place where `linear` is right. With easing, the light seems to have intentions.

## 20.5 Complete sequences

### Product hero (about 1.6 s)

| Time | What happens |
|---|---|
| 0 ms | Headline words begin, 80 ms apart |
| 350 ms | Supporting line fades up |
| 450 ms | Buttons fade up. They can be clicked from the start. |
| 500 ms | Product image rises 24 px and scales from .98, over 1000 ms |
| 1600 ms | Everything is still |

### Search bar to results

| Time | What happens |
|---|---|
| 0 ms | Placeholder starts to fade; the shape starts to grow |
| 70 ms | First results fade in |
| 0 to 490 ms | The shape settles with the `morph` spring |
| Escape | Reverses from wherever it is |

### A 20-second product film, DNYX style

| Seconds | Beat |
|---|---|
| 0 to 2 | One word on a dark stage |
| 2 to 3 | Velocity cut to a light stage, with the logo |
| 3 to 6 | A prompt is typed into a real input |
| 6 to 11 | The work happens: focus list, selection frame, card opens |
| 11 to 15 | The result, shown large, camera pushing in slowly |
| 15 to 17 | Pull back to see everything |
| 17 to 20 | Logo on a dark stage, a glow that cools |

This table is an MSY template modelled on the finished DNYX films in chapter 4.

---

# 21. Source repository index

Every GitHub repository read for this guide, with what was read in full and what was not. Commits are the versions read on 30 December 2026.

**How to read the "Coverage" column**

- **Full:** every Markdown file relevant to motion was read to the end.
- **Mostly:** the main files were read in full; some relevant files only in part.
- **Partial:** only excerpts or a keyword search. Don't treat the repository as studied.

Exact file lists with line counts are in `research/notes/`, in the "Reading log" at the top of each file.

## 21.1 Interface motion and principles

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | 3ee2f06 | 22 files: `emil-design-eng/`, `improve-animations/`, `choreograph/`, `apple-design/`, `gestures/`, `animation-vocabulary/`, `ask-emil/`, `learn-taste/` | React Native, Swift and layout skills | Full |
| [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | cc33d35 | `README.md`, `skills/transitions-dev/` (54 recipes), `transitions-ds/_*.md`, `transitions-polish/`, `transitions-ui-generation/` | 41 generated copies (notes only); 15 paid recipes (names only) | Full |
| [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | 120bddc | `SKILL.md`, animations, interactions, feedback, icons, performance, surfaces, review | `typography.md` | Full |
| [mirayavandiepen/transition-principles](https://github.com/mirayavandiepen/transition-principles) | be0e0ab | `README.md`, `SKILL.md` | None | Full |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | d77a9fc | All 19 Markdown files | None | Full |
| [kylezantos/design-motion-principles](https://github.com/kylezantos/design-motion-principles) | 4a9ca87 | 14 files: `SKILL.md`, `references/`, `workflows/` | About 28 lines of `output-format.md` | Full |
| [luthfierlmbang/Fluke-Motion](https://github.com/luthfierlmbang/Fluke-Motion) | 3e6c3ff | 9 files, including `fundamentals`, `signature-scroll` | `kinetic-typography.md` (start only); 4 files skipped | Mostly |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | 1af5229 | `animation-principles/`, `motion-art-direction/`, `easing-graph-editor.md` | After Effects, logo and colour skills | Mostly |
| [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) | 4aeef54 | `micro-interaction/`, `accessible-animation/`, `60fps-animation/`, `gsap-web/` | SVG, Lottie and glass skills | Mostly |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | eaa7341 | `README.md`, `animation-principles/SKILL.md`, `easing-curves.md` | Video production skills | Partial |
| [dylantarre/animation-principles](https://github.com/dylantarre/animation-principles) | 8359713 | 26 files in `docs/` | About 115 near-duplicate skills | Mostly |
| [JarvixGaby/motion-guide-skill](https://github.com/JarvixGaby/motion-guide-skill) | 420648d | `README.md`, `SKILL.md`, `creative-motion-pack.md` | Most of the 2,229-line database | Mostly |
| [solinkz/micro-interactions-skill](https://github.com/solinkz/micro-interactions-skill) | 3796c3e | `README.md`, `SKILL.md` | None relevant | Full |
| [AiOpcZero/css-skills](https://github.com/AiOpcZero/css-skills) | e391572 | `README.md`, `css-hover-effects`, `css-micro-fx` | None relevant | Full |
| [detaildotdesign/skill](https://github.com/detaildotdesign/skill) | be79a05 | All relevant files | None | Full |
| [e-fiuza/game-feel-ui](https://github.com/e-fiuza/game-feel-ui) | 3ef2fba | `SKILL.md`, principles, checklists, 3 data files | `README.md`, other data files | Mostly |
| [dannyjpwilliams/design-engineer-skill](https://github.com/dannyjpwilliams/design-engineer-skill) | 76a95ed | All 4 files | None | Full |
| [rastian/interaction-design-skills](https://github.com/rastian/interaction-design-skills) | a3f092f | `response-time.md` | `SKILL.md` in part; general UX files | Partial |
| [lexs32/ultimate-design-engineer](https://github.com/lexs32/ultimate-design-engineer) | 7531938 | All 3 files | None | Full |

## 21.2 Motion for React, springs and gestures

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [motiondivision/motion](https://github.com/motiondivision/motion) | 4a149e2 (15.0.4) | READMEs, `AGENTS.md`, `projection.md`, performance plans, main source for springs, inertia and scroll | Older changelog; drag and projection source in part | Mostly |
| [motiondivision/ai-kit](https://github.com/motiondivision/ai-kit) | 293de53 | 14 skill files | Paid Motion+ material | Full |
| [199-biotechnologies/motion-dev-animations-skill](https://github.com/199-biotechnologies/motion-dev-animations-skill) | 3feedfb | Skill, reference, examples | Packaging notes | Full |
| [C-Jeril/framer-motion-skills](https://github.com/C-Jeril/framer-motion-skills) | 837d726 | All skill files | None. Contains API errors; don't copy. | Full |
| [emilkowalski/vaul](https://github.com/emilkowalski/vaul), [sonner](https://github.com/emilkowalski/sonner) | 3e97aac, 0d32cb4 | READMEs, styles, constants | Main source files in part | Mostly |
| [pmndrs/react-spring](https://github.com/pmndrs/react-spring) | 40c3ce8 | Config docs and constants | Other docs | Partial |
| [adelpro/view-transitions](https://github.com/adelpro/view-transitions) | 1bd1f39 | All 4 files | None | Full |
| [adhhamdev/modern-react-guidance](https://github.com/adhhamdev/modern-react-guidance) | 569e90f | All 8 files | None | Full |
| [useFluid/fluidui](https://github.com/useFluid/fluidui) | 94b2f91 | READMEs, reference, 2 skills | Most components | Mostly |
| [jakearchibald/linear-easing-generator](https://github.com/jakearchibald/linear-easing-generator) | 17e22b8 | `README.md`, `notes.md` | None | Full |
| [okikio/spring-easing](https://github.com/okikio/spring-easing) | 7070973 | None | First 200 lines of the README | Partial |

## 21.3 Apple design

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) | 1a49b22 | 11 files and `apple-style.css` | About 115 copies of Apple's own pages | Mostly |
| [naplesblue/apple-design-skill](https://github.com/naplesblue/apple-design-skill) | 060f4d3 | 10 files | End of the README; `tokens.css` | Full |
| [justinwetch/HIGAgentSkills](https://github.com/justinwetch/HIGAgentSkills) | 2206ff9 | `README.md`, `SKILL.md`, 10 distilled topics | `typography.md` in part | Mostly |
| [bowen31337/apple-design](https://github.com/bowen31337/apple-design) | c95fa13 | All 9 files | None | Full |
| [xenitV1/liquid-glass-skill](https://github.com/xenitV1/liquid-glass-skill) | 8cf508b | `SKILL.md`, 6 references, `refraction.js` | End of the README; `tokens.css` | Full |
| [jcm-developer/liquid-glass-components](https://github.com/jcm-developer/liquid-glass-components) | 673b230 | `SKILL.md`, principles, refraction engine, tokens | Component docs in part | Mostly |
| [YordiLorenzo/liquid-glass-skills](https://github.com/YordiLorenzo/liquid-glass-skills) | a6bac94 | 12 files | 9 glass references | Mostly |
| [haider-nawaz/liquid-glass-skill](https://github.com/haider-nawaz/liquid-glass-skill) | 2c1b278 | 5 files | Migration guide | Full |
| [heyparsadev/liquid-glass-skill](https://github.com/heyparsadev/liquid-glass-skill) | 443af09 | Motion and token references | 8 other references | Partial |
| [IskakovDamir/apple-motion](https://github.com/IskakovDamir/apple-motion) | d0a9c10 | 6 files | Audio, scorecards | Full |
| [s1gmamale1/apple-design-skills](https://github.com/s1gmamale1/apple-design-skills) | 8a3fbea | Scrollytelling and media references | Other skills | Mostly |
| [Prisma-Labs-Dev/apple-skills](https://github.com/Prisma-Labs-Dev/apple-skills) | 4986260 | 3 animation files | Rest of a large bundle | Partial |
| [ehmo/platform-design-skills](https://github.com/ehmo/platform-design-skills), [axiaoge2/Apple-Hig-Designer](https://github.com/axiaoge2/Apple-Hig-Designer), [ceorkm/macos-design-skill](https://github.com/ceorkm/macos-design-skill), [mirzaaghazadeh/iphone-duo-skills](https://github.com/mirzaaghazadeh/iphone-duo-skills) | 571fd52, ff17b91, 8f528a2, 7ea4de4 | None | Keyword search only; little motion content | Partial |

## 21.4 Cinematic pages, GSAP and scrolling

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [agiwhitelist/auteur](https://github.com/agiwhitelist/auteur) | 9bca227 | 14 files and 2 scripts | Part of the flight engine; README | Mostly |
| [akseolabs-seo/cinematic-ui](https://github.com/akseolabs-seo/cinematic-ui) | 2677f4e | `SKILL.md`, 5 references | 3 files in part; 13 skipped | Mostly |
| [juliobsz/skills](https://github.com/juliobsz/skills) | f8ffba2 | `awwwards/`: 9 files | Framework and copy files | Mostly |
| [oil-oil/oil-motion](https://github.com/oil-oil/oil-motion) | e89f234 | 11 files (Chinese) | `explainer.md` | Mostly |
| [musoyangrigor/scroll-video-website-skill](https://github.com/musoyangrigor/scroll-video-website-skill) | e61e534 | All 3 files | None | Full |
| [Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills) | abb53d2 | 9 skills, their main references, scroll engine | A few lines of `site-check` | Full |
| [DainoJung/rotoscoper](https://github.com/DainoJung/rotoscoper) | 2e3db20 | 7 files | End of the README | Mostly |
| [Schmandarine/web-motion-skill](https://github.com/Schmandarine/web-motion-skill) | 74b7359 | `SKILL.md` | README | Full |
| [qualixar/brief2motion](https://github.com/qualixar/brief2motion) | 079d20a | 25 files and 2 kit files | Shader and typography blocks | Mostly |
| [cth9191/scroll-world](https://github.com/cth9191/scroll-world) | ab91586 | 5 files | README | Full |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | aed9cfd | All 8 skills | None | Full |
| [greensock/GSAP](https://github.com/greensock/GSAP), [greensock/react](https://github.com/greensock/react) | 5e6c35f, b7f44ca | READMEs, type definitions | Source checked for default values only | Partial |
| [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | a115fba | READMEs, skill, roadmap | Main source in part | Mostly |
| [darkroomengineering/satus](https://github.com/darkroomengineering/satus), [tempus](https://github.com/darkroomengineering/tempus) | 9f56b14, b27f9ff | Lenis layout, easing file, Tempus skill and README | Agent notes and changelog in part | Partial |
| [johnpolacek/animaxxing-skills](https://github.com/johnpolacek/animaxxing-skills) | a2f86c9 | 19 files | Component, SVG and WebGL recipes | Mostly |
| [bendrape1-byte/silk-design](https://github.com/bendrape1-byte/silk-design) | 0f530f0 | All 7 Markdown files | Component source | Full |
| [freshtechbro/claudedesignskills](https://github.com/freshtechbro/claudedesignskills) | 1da73fe | GSAP, Motion, React Three Fiber and Three.js skills | Spline and other skills | Mostly |

## 21.5 Craft and taste

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 04977e1 | 19 files | 48 themes (motion sections only) | Mostly |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 98b3a9d | 17 files | README and `optimize.md` in part; off-topic commands | Mostly |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 033b4aa | 11 files, plus nearly all of `gate.md` | Copy and layout files | Mostly |
| [kosta4a/tactile-design](https://github.com/kosta4a/tactile-design) | 30495a2 | All 9 files | None | Full |
| [h3nryprod01/design-taste](https://github.com/h3nryprod01/design-taste) | 3218793 | All 8 files | Changelog | Full |
| [AThevon/genjutsu](https://github.com/AThevon/genjutsu) | 49f988c | 11 files | Other motion modules | Mostly |
| [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | 434b7f9 | `README.md`, `AGENTS.md` | `command.md` (same rules) | Full |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 18e8440 | Design guidelines, view-transition recipes | Its view-transitions `SKILL.md` past line 140 | Partial |
| [anthropics/skills](https://github.com/anthropics/skills) | 719bc4d | `skills/frontend-design/SKILL.md` | Other skills are unrelated to motion | Full |

## 21.6 Product films in code

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 7c8f06b | All 124 cards in `references/shots/`, `SKILL.md`, 18 more documents (pipeline, music, sound, review, aesthetic rules), code of 9 demos | `jianying-export.md`, `publish-upload-post.md`, `sfx-sourcing.md`, translated READMEs; code of the other demos | Full |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 8c8ec0f | 11 files | Brand, sound and tool files | Mostly |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 3d90d34 | All 3 files | None | Full |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | d99fc1b | 22 files | None | Full |
| [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | e4b1c00 | 12 files | Sound and sales files | Full |
| [lovisdotio/motion2code](https://github.com/lovisdotio/motion2code) | 0f00328 | 8 files | README, adapters | Full |
| [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) | 3f7a55a | 6 files | README | Full |
| [pritamux/ui-perspective-shots](https://github.com/pritamux/ui-perspective-shots) | 907a4b5 | Both files | None | Full |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | f5a5c35 | Timing, motion blur, sequencing, transitions | API reference | Partial |
| [kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code) | d4f0a5d | None | Two of about 80 files, with long lines cut | Partial |

## 21.7 Three.js and WebGL

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | 9dd1234 | 8 skills | 10 skills outside product motion | Mostly |
| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | 9cea4b6 | 18 files | Landscape and nature skills | Mostly |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | d23a8b4 | Performance, pitfalls, canvas, animation docs | Hooks page and changelog | Mostly |
| [pmndrs/drei](https://github.com/pmndrs/drei) | cde4f6a | About 30 component docs | Soft shadows, HTML, portals | Mostly |
| [pmndrs/maath](https://github.com/pmndrs/maath) (now `math`) | f8fbddc | README, skill, spring source | API reference | Mostly |
| [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max) | d077e0e | `SKILL.md`, 6 references | Its JSON knowledge base | Partial |
| [yomotsu/camera-controls](https://github.com/yomotsu/camera-controls) | c516011 | None | First 72% of the README | Partial |
| [N8python/n8ao](https://github.com/N8python/n8ao) | 15fd538 | README | Source | Full |
| [PavelDoGreat/WebGL-Fluid-Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) | a2d2929 | README | Script in part | Partial |

## 21.8 Other agents and formats

| Repository | Commit | Read in full | Not read, or only in part | Coverage |
|---|---|---|---|---|
| [rossark0/rossark-motion-skill](https://github.com/rossark0/rossark-motion-skill) | a64ec17 | All 3 files | None | Full |
| [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) | ac0077c | 6 files | Audio and vector-fitting files | Full |
| [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | f9be468 | All 9 files | None | Full |
| [WICG/view-transitions](https://github.com/WICG/view-transitions) | 7e82709 | README, explainers, defaults | Privacy documents | Mostly |
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | 665f17e | 6 files | Changelogs, other frameworks | Mostly |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | bede03d | README | Changelog in part | Full |
| [rive-app/rive-wasm](https://github.com/rive-app/rive-wasm), [rive-react](https://github.com/rive-app/rive-react) | d231822, f14b18c | READMEs, API notes | Changelogs (keyword search) | Mostly |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | f63ddc6 | 12 motion skills | Copies of other repositories | Mostly |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | ea86873 | 5 motion and UI files | Rest of the collection | Mostly |
| [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | b044f95 | One rule | Keyword search across 257 rules | Partial |
| [wshobson/agents](https://github.com/wshobson/agents) | 6bd8827 | Interaction design, 4 files | Mobile files | Mostly |
| [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | ed43280 | 11 files | Long table lines cut; video files | Mostly |
| [lukePeavey/SplitType](https://github.com/lukePeavey/SplitType) | 36af092 | README | None | Full |

## 21.9 Found but not read

These looked relevant and are a good place to start next time.

- [wilwaldon/Claude-Code-Frontend-Design-Toolkit](https://github.com/wilwaldon/Claude-Code-Frontend-Design-Toolkit)
- [jaywilburn/refactoring-ui-skill](https://github.com/jaywilburn/refactoring-ui-skill)
- [zeative/motion-educator](https://github.com/zeative/motion-educator)
- [sergeyramas/3d-animation-creator-skill](https://github.com/sergeyramas/3d-animation-creator-skill)
- [199-biotechnologies/swiftui-claude-skills](https://github.com/199-biotechnologies/swiftui-claude-skills)
- [ivan-magda/mobile-design-skills](https://github.com/ivan-magda/mobile-design-skills)
- [romanticamaj/awesome-ui-motion-skills](https://github.com/romanticamaj/awesome-ui-motion-skills), an index of 104 tools, partly read

---

# 22. Source documentation index

Official documentation and talks. GitHub repositories are in chapter 21, videos by DNYX in chapter 23.

**How much was read**

| Label | Meaning |
|---|---|
| **Full** | Every line |
| **Mostly** | All but a stated part |
| **Motion parts** | Searched for motion topics, and only those passages were read |
| **Summary** | Read through a tool that returns a summary, not the original text |

All of it was read on 30 and 31 December 2026.

## 22.1 Apple: Human Interface Guidelines

| Page | Read | Used for |
|---|---|---|
| [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) | Full | Purpose, brevity, cancelling, frequent actions |
| [Materials](https://developer.apple.com/design/human-interface-guidelines/materials) | Full | Where glass belongs, regular and clear variants |
| [Loading](https://developer.apple.com/design/human-interface-guidelines/loading) | Full | Placeholders first |
| [Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | Full | Bars and spinners |
| [Modality](https://developer.apple.com/design/human-interface-guidelines/modality) | Full | When to interrupt |
| [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback) | Full | Confirming results |
| [Launching](https://developer.apple.com/design/human-interface-guidelines/launching) | Full | Launch screens |
| [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) | Full | First use |
| [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) | Motion parts | Reduce Motion, touch target sizes |
| [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) | Motion parts | Press states |
| [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles) | Motion parts | State without colour alone |
| [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) | Motion parts | Presentation |
| [Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures) | Motion parts | Direct manipulation |
| [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Motion parts | Adapting layouts |
| [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) | Motion parts | Depth on visionOS |
| [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) | Motion parts, plus the tracking table | Letter spacing |
| [Color](https://developer.apple.com/design/human-interface-guidelines/color) | Motion parts | Meaning of colour |
| [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) | Motion parts | Matching feedback to movement |

## 22.2 Apple: developer documentation

| Page | Read | Used for |
|---|---|---|
| [Spring](https://developer.apple.com/documentation/swiftui/spring) | Full | Conversion formulas (chapter 9) |
| [Animation](https://developer.apple.com/documentation/swiftui/animation) | Full | Default behaviour |
| [Controlling the timing and movements of your animations](https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations) | Mostly: the last third of the keyframe part was cut off | Phases and keyframes |
| [PhaseAnimator](https://developer.apple.com/documentation/swiftui/phaseanimator) and [KeyframeAnimator](https://developer.apple.com/documentation/swiftui/keyframeanimator) | Full | Multi-step animation |
| [matchedGeometryEffect](https://developer.apple.com/documentation/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:)) | Full | Shared elements |
| [NavigationTransition](https://developer.apple.com/documentation/swiftui/navigationtransition) | Full | Zoom navigation |
| [glassEffect](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:)) | Full | Glass API |
| [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views) | Full | Grouping and morphing glass |
| [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) | First half | Design rules |
| `scrollTransition` | **Not read.** The page address returned an error. | |

I also downloaded the reference pages for `UISpringTimingParameters`, `UIViewPropertyAnimator`, `CASpringAnimation` and UIKit's *Animation and haptics*. They only list settings, and no advice in this guide depends on them.

## 22.3 Apple: conference talks

I read the official transcripts. I did not watch the video pictures.

| Talk | Read | Main lesson |
|---|---|---|
| [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/) (2018) | Full | Interruptible, gesture-led motion. The most important source in this list. |
| [Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/) (2023) | Full | Duration and bounce instead of stiffness and damping |
| [Explore SwiftUI animation](https://developer.apple.com/videos/play/wwdc2023/10156/) (2023) | Mostly: the first four minutes were skipped | Springs keep speed when redirected. Curves do not. |
| [Wind your way through advanced animations](https://developer.apple.com/videos/play/wwdc2023/10157/) (2023) | Full | Springs, phases or keyframes |
| [Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/) (2024) | Full | Transitions that can start at any time |
| [Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/) (2025) | Full | How the material behaves |
| [Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356/) (2025) | Full | Concentric corners, sheets |
| [Build a SwiftUI app with the new design](https://developer.apple.com/videos/play/wwdc2025/323/) (2025) | Full | Glass containers, shrinking tab bars |

## 22.4 Apple: product websites

I downloaded 14 production stylesheets from five pages and counted what they contain. The results are in section 6.1.

[Home](https://www.apple.com/), [iPhone](https://www.apple.com/iphone/), [AirPods Pro](https://www.apple.com/airpods-pro/), [Apple Vision Pro](https://www.apple.com/apple-vision-pro/), [MacBook Pro](https://www.apple.com/macbook-pro/)

This covers CSS only. Movement that Apple controls with JavaScript is not in the numbers.

## 22.5 Web platform and libraries

| Page | Read | Used for |
|---|---|---|
| Motion: [Transitions](https://motion.dev/docs/react-transitions) | Full | Spring options, velocity |
| Motion: [Layout animation](https://motion.dev/docs/react-layout-animations) | Full | Shared elements, distortion, comparison with View Transitions |
| Motion: [AnimatePresence](https://motion.dev/docs/react-animate-presence) | Mostly: the last section on `mode` was not read | Exits, `inert` |
| Motion: [Scroll animation](https://motion.dev/docs/react-scroll-animations) | Full | Scroll-linked values |
| Motion: [Accessibility](https://motion.dev/docs/react-accessibility) | Full | Reduced motion |
| Motion: [Performance](https://motion.dev/docs/performance) | Full | What runs off the main thread |
| MDN: [Using the View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using) | Mostly: the later JavaScript examples were not read | Snapshots, names, cross-page setup |
| MDN: [Scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations) | Overview page | Scroll timelines |
| MDN: [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) | Mostly | Where each system hides the setting |
| web.dev: [High-performance CSS animations](https://web.dev/articles/animations-guide) | Mostly | Cheap and expensive properties |
| [Web features explorer](https://web-platform-dx.github.io/web-features-explorer/) | Summary | Browser versions (7.13) |
| GSAP: [Standard licence](https://gsap.com/community/standard-license/) | Summary | Free for commercial use, with its conditions |

GSAP, Three.js, React Three Fiber, Lenis, Lottie and Rive were studied through their repositories and official agent skills (chapter 21), not their documentation websites.

## 22.6 Standards

The accessibility rules in chapter 18 cite [WCAG 2.2](https://www.w3.org/TR/WCAG22/) criteria by number. Those came from repositories and general knowledge. I did not read the standard itself for this project.

---

# 23. YouTube research index

Channel: [@dnyxstudios](https://www.youtube.com/@dnyxstudios), with 36 long videos and 318 Shorts on 30 December 2026. Transcripts are YouTube's automatic captions, so single words may be wrong.

## 23.1 Long videos: transcript read in full, and frames viewed (17)

| Video | Length | Frames viewed | Teaches |
|---|---|---|---|
| [the hidden design principles behind the apple style](https://www.youtube.com/watch?v=2_ZEy6Xkx1A) | 10:12 | Overview and close-ups | Spacing, type, curves, stagger |
| [the easiest apple style techniques](https://www.youtube.com/watch?v=9cZB_yzOe54) | 7:52 | Two passages | Quick wins |
| [the base44 style intro](https://www.youtube.com/watch?v=m7gOUigJwig) | 18:00 | Curve panel | Base44 opening |
| [smooth shape morphing](https://www.youtube.com/watch?v=wNBb8iGc_4E) | 4:14 | Overview, every frame of the morph | Size and radius morph |
| [apple shape morphing (full breakdown)](https://www.youtube.com/watch?v=K6ok5xiwX8Q) | 11:50 | Finished piece only | Morph with contents |
| [how creatoroly makes his edits](https://www.youtube.com/watch?v=UifuFap6vIw) | 12:21 | One passage | Glow, stroke, inner shadow |
| [i fixed the worst after effects edits live](https://www.youtube.com/watch?v=yCLXjqsMU5c) | 11:35 | Overview | Critique |
| [how to animate text without making it look cheap](https://www.youtube.com/watch?v=f5E_lr2bRcM) | 17:38 | Overview and close-ups | Type-on, word swaps |
| [smooth camera movement tutorial](https://www.youtube.com/watch?v=pMKwgRT5g40) | 12:06 | Samples | Overlapping camera moves |
| [5 transitions that got me 500,000 views](https://www.youtube.com/watch?v=prKY7rvS1Kk) | 18:59 | Preview only | Transitions |
| [this grid animation trick is so satisfying](https://www.youtube.com/watch?v=1w04MUm1vs0) | 13:37 | Preview only | Grid build |
| [gaussian blur + exposure = smooth cuts](https://www.youtube.com/watch?v=XlEABK-oAKI) | 12:12 | Three frames | The blur cut |
| [my workflow for creating apple style animations](https://www.youtube.com/watch?v=HHJu3zae-_o) | 12:02 | Coarse overview | Dynamic Island build |
| [the edit is done (part 3)](https://www.youtube.com/watch?v=sM8tz9AA4Do) | 31:52 | Overview of the first 21 minutes | Camera, emojis, shake, finishing |
| [making boring edits sound expensive](https://www.youtube.com/watch?v=Ja_jVP9mp3g) | 10:53 | Overview | Sound design (4.11) |
| [vs after effects](https://www.youtube.com/watch?v=TmO6xV2d1Ow) | 17:56 | Overview | Two-direction words, outline to pill |
| [on earning from editing](https://www.youtube.com/watch?v=6saBJ6wYkGI) | 4:51 | First 100 seconds | Pricing only, nothing on motion |

## 23.2 Long videos: transcript only (18)

What these *look* like was not checked.

| Video | Length | Teaches |
|---|---|---|
| [how to get disgustingly good at the apple style](https://www.youtube.com/watch?v=mio5uSxh61o) | 5:18 | Learning by rebuilding |
| [building a full apple style edit, part 1](https://www.youtube.com/watch?v=a8q8bWIhMvY) | 17:09 | Whole build |
| [Shopify Notification Animation masterclass](https://www.youtube.com/watch?v=VPw2HPyvliI) | 16:31 | Notification grid |
| [why motion designers are using this glass effect](https://www.youtube.com/watch?v=6giN3AT9R6s) | 22:30 | Glass |
| [apple click animation](https://www.youtube.com/watch?v=izKkClOrdEE) | 13:37 | Press and cursor |
| [the secret to buttery smooth 3d cameras](https://www.youtube.com/watch?v=MkTNiuDO4i0) | 6:06 | Three camera rules |
| [why your camera movement sucks](https://www.youtube.com/watch?v=ueXucld1Gsk) | 5:17 | Stacked nulls |
| [how to make this &#36;5,000 animation](https://www.youtube.com/watch?v=9PCrpJTk4Ik) | 20:56 | Drag, drop, ripple |
| [i rated your edits](https://www.youtube.com/watch?v=TIPN8Ulm5OY) | 12:15 | Critique |
| [this saas animation takes 15 minutes](https://www.youtube.com/watch?v=qcN6812PkDo) | 12:53 | Prompt box, click |
| [slack saas explainer](https://www.youtube.com/watch?v=geVpAuiNeAY) | 0:24 | A few words only |
| [a logo opening scene](https://www.youtube.com/watch?v=VFpIPGZ9Eq0) | 4:20 | Logo and text opening, moving soft-edged matte |
| [tried all the effects](https://www.youtube.com/watch?v=6t9R8gePtJU) | 16:40 | Which After Effects effects are worth using |
| [improve your edits without editing](https://www.youtube.com/watch?v=79ITjKli420) | 5:24 | Mood board and storyboard first (4.11) |
| [sound design secrets](https://www.youtube.com/watch?v=T13qg5EfLyo) | 5:53 | Risers, whooshes, impacts, balance (4.11) |
| [best submissions](https://www.youtube.com/watch?v=u17AqrDdHpI) | 4:42 | How edits are judged |
| [plugins ranked](https://www.youtube.com/watch?v=E9KYbpoYKHU) | 17:26 | Paid and free plugins |
| [why you're still stuck](https://www.youtube.com/watch?v=Rw4cX1o0Bes) | 2:28 | Restraint: three or four components per video |

## 23.3 Long video seen without sound or transcript (1)

[editing until it looks expensive](https://www.youtube.com/watch?v=E9xrglF9uuY) (27:57, part 2 of the full Apple-style build): an overview, and the final playback at 6 stills per second. YouTube refused the transcript.

All 36 long videos have now been studied in one of these three ways.

## 23.4 Shorts viewed (20)

**App animations (11).** Whole clip, 2.5 still frames per second. No teaching is spoken in them.

[Notes](https://www.youtube.com/shorts/0z3_ehqv_CE) · [Mail](https://www.youtube.com/shorts/Butt0Qrl-a4) · [Apple Music re-creation](https://www.youtube.com/shorts/h_ixMFt6KQ8) · [Shazam](https://www.youtube.com/shorts/nOHfH0fLMf0) · [Apple TV](https://www.youtube.com/shorts/R5lAHOlGIPA) · [Stocks](https://www.youtube.com/shorts/nCyW92Euq2w) · [Photos](https://www.youtube.com/shorts/Jz_olekFgpw) · [Instagram](https://www.youtube.com/shorts/W6LoFDVnXOg) · [Habitify](https://www.youtube.com/shorts/RSZvEk4Ooy8) · [Whop](https://www.youtube.com/shorts/t4N7BKJIGGQ) · [Memories concept](https://www.youtube.com/shorts/O7L9fM0nJ_s)

**Short lessons (9).** Whole clip as about 30 stills, plus the transcript.

[how to make this notification animation in ae](https://www.youtube.com/shorts/rak3NT2NxXU) · [how to make this dropdown effect in ae](https://www.youtube.com/shorts/lnMKRVVGsTQ) · [newton's third law of camera movement...](https://www.youtube.com/shorts/JH5bN5qwxEA) · [how to shape morph in the big '26](https://www.youtube.com/shorts/S_M8ooY2bf8) · [how to bounce it in ae (unpatched method)](https://www.youtube.com/shorts/lqhjSO9umCQ) · [the cleanest graphs in ae (free game)](https://www.youtube.com/shorts/0kQXWej2oAY) · [the golden rule of UI padding & spacing!](https://www.youtube.com/shorts/X4IOMKc1JYQ) · [the 2026 dnyx method](https://www.youtube.com/shorts/ZTaaP-JUsFE) · [dnyx method cont...](https://www.youtube.com/shorts/hkceWfVOG74)

## 23.5 Shorts selected but not watched (34)

[apple calendar animation](https://www.youtube.com/shorts/bmiJSz__-zk) · [air bnb ui animation](https://www.youtube.com/shorts/wXUYvzV2NAY) · [revolut ui animation](https://www.youtube.com/shorts/3JaDqidaQg0) · [notion UI animation](https://www.youtube.com/shorts/D-bjz5nvJic) · [chatgpt ui animation](https://www.youtube.com/shorts/EADktJdMXbY) · [figma ui animation](https://www.youtube.com/shorts/Hg4hncD_vBc) · [clickup ui animation](https://www.youtube.com/shorts/AO37HyWDBJU) · [attio ui animation](https://www.youtube.com/shorts/s_-1tLlGkII) · [discord ui animation](https://www.youtube.com/shorts/QvYXa3JUIUA) · [widgetsmith ui animation](https://www.youtube.com/shorts/rfQ_GowTQcQ) · [shopify ui animation](https://www.youtube.com/shorts/Ef672uhcsG8) · [myfitnesspal ui animation](https://www.youtube.com/shorts/_clqMZoZ2bk) · [meet up concept animation](https://www.youtube.com/shorts/CIppplRBj-Y) · [how to make this carousel animation in ae](https://www.youtube.com/shorts/ee7QkNIGaj8) · [how to make these 3 text animations in after effects](https://www.youtube.com/shorts/RCw_XNDi0aQ) · [how to make his text morph in after effects](https://www.youtube.com/shorts/AuddpKHZgMc) · [how to make this blur transition in ae](https://www.youtube.com/shorts/oJUF5x1Sytc) · [how to zoom in like a lvl 100 boss](https://www.youtube.com/shorts/S11idh7UIsg) · [how to get smooth movement in ae](https://www.youtube.com/shorts/5g0quu_gKvY) · [how to get the butteriest match cut](https://www.youtube.com/shorts/dkuuzJmuffA) · [if your camera fully stops, your edit dies...](https://www.youtube.com/shorts/ihaEkJUALUE) · [the easiest shape morphing method in 2026](https://www.youtube.com/shorts/ttpBfHbQVCM) · [how to make the bounciest animation in ae](https://www.youtube.com/shorts/2Pzp63ERfZY) · [how to make apples liquid glass in ae (easy version)](https://www.youtube.com/shorts/M198Z5vJ9XM) · [from 0 to 20K: my secret video editing principles](https://www.youtube.com/shorts/WNZjMf3V8vk) · [how to bend over your graphs in ae](https://www.youtube.com/shorts/A76_iFvMswk) · [how to get smooth camera movements in ae](https://www.youtube.com/shorts/rYw2GX2UuVs) · [wireframe vs final render](https://www.youtube.com/shorts/JFSPs5Zmvts) · [the tint text animation](https://www.youtube.com/shorts/DVRjeOAXRNs) · [how to make this viral whip pan transition in after effects](https://www.youtube.com/shorts/BUOW4ZAx4y4) · [how to create the flash cut transition](https://www.youtube.com/shorts/rBEljLgGJBI) · [how ui design makes your editing 10x better](https://www.youtube.com/shorts/8MPt6OvSFgU) · [camera movement is key](https://www.youtube.com/shorts/y9wA9TPSwL0) · [the most gatekept secret in ae](https://www.youtube.com/shorts/K4SoAdzRQww)

---

# 24. DNYX Studios reference index

| Resource | Status |
|---|---|
| [Portfolio](https://www.dnyxstudios.com/works/) | 9 projects, all videos |
| [Website](https://www.dnyxstudios.com/) | Code read (section 4.7) |
| [Base44 case study](https://www.dnyxstudios.com/works/base44-explainer/) and [Nectar case study](https://www.dnyxstudios.com/works/nectar-mcp-launch-video/) | Read |
| [YouTube](https://www.youtube.com/@dnyxstudios) | Chapter 23 |

## 24.1 Portfolio films

| Film | Length | Stated turnaround | Status | Study it for |
|---|---|---|---|---|
| Customer.io | 17 s | 24 hours | Viewed whole, timing measured | Focus list, selection frame |
| Agentgrid | 21 s | 2 days | Viewed whole, timing measured | Split stage, cursor, pixel circle |
| Nectar MCP | 49 s | 24 hours | Viewed whole, timing measured | One object across many scenes |
| Base44 | 30 s | 5 days | Viewed whole | One device used throughout |
| Shopify | 27 s | 3 days | Viewed whole | Progress shown with real results |
| Pinterest | 11 s | 2 days | Viewed whole | A story in one object |
| Figma Agent | 11 s | 24 hours | Viewed whole | Tool first, workspace second |
| Theysaid | 20 s | 24 hours | Viewed whole | Named cursors, comments that highlight, side-by-side findings |
| Symphony | 14 s | 24 hours | Viewed whole | One icon as loader, avatar, bolt and logo |

## 24.2 Find a DNYX technique

| Technique | Section |
|---|---|
| Curves, bounce, durations, stagger | 4.4, 8.4 |
| Morph, matched cut, camera, cursor, glass, type-on | 4.5 |
| What to copy from the website | 4.7 |
| Mistakes to avoid | 4.8 |
| Turning film into interface | 4.9 |
| Sound, planning, restraint | 4.11 |

---

# 25. Final motion-design rules for MSY

If you read only one chapter before starting work, read this one.

## 25.1 The test before anything moves

1. **What is this motion for?** Feedback, continuity, hierarchy, explanation or character. No answer means no animation.
2. **Who is driving?** The user (interface lane) or the story (cinematic lane).
3. **How often will one person see it?** Every day means almost nothing. Once means you may be bold.
4. **Is the still version already good?** If not, fix that first.

## 25.2 The eight principles

| Principle | In practice |
|---|---|
| **Purposeful motion** | Every animation has one of the five jobs. |
| **Natural movement** | Things start from where they are, slow down as they land, and keep the speed of the hand that threw them. |
| **Consistency** | Use the tokens in chapter 8. The same action always moves the same way. |
| **Responsiveness** | Something changes within 100 ms of every touch. Any animation can be interrupted. |
| **Visual continuity** | Objects become other objects. What leaves in one direction is followed from the opposite side. |
| **Hierarchy** | One main movement at a time. The most important thing moves first or moves most. |
| **Restraint** | One peak per page. When unsure, remove it. |
| **Performance** | Animate `transform` and `opacity`. If it drops frames, make it simpler. |

## 25.3 The numbers to remember

| Situation | Value |
|---|---|
| Press | `scale(.97)`, 80 ms down, 150 ms back |
| Hover | 120 ms in, 200 ms out, colour first |
| Menu | 220 ms in, 150 ms out |
| Dialog | 250 ms in, 180 ms out, from `scale(.96)` |
| Sheet | 400 ms in, 250 ms out |
| Section reveal | 600 ms, 16 px, 60 ms apart |
| Hero | 800 ms, 24 px, 100 ms apart |
| Default easing | `cubic-bezier(.22, 1, .36, 1)` |
| Default spring | `visualDuration: .3, bounce: 0` |
| Exits | Always shorter and quieter than entrances |

## 25.4 How to use each visual property

| Property | Interface | Cinematic | Watch out for |
|---|---|---|---|
| **Opacity** | On nearly every entrance, 120 to 250 ms | Shorter than the movement it goes with | A fade alone says "loading", not "arriving" |
| **Translation** | 4 to 16 px | 16 to 60 px | Long journeys on small things look like slides |
| **Scale** | .96 to 1 | .7 to 1.3 across a cut | Never from 0. Never on text people are reading. |
| **Rotation** | Icons only, when the turn means something | Up to 10°, on a photo or card that settles flat | Spinning as decoration |
| **Blur** | 2 px, only between two states | 8 to 14 px, only on a cut | Blur at rest, or on large areas |
| **Shadow** | Grows when something lifts | Soft and wide under a hero object | Fade a second shadow; don't animate `box-shadow` |
| **Gradient** | Almost never | One soft light, moving slowly | Purple-to-blue washes look generated |
| **Glass** | Navigation and floating controls only | One surface over rich imagery | Glass on glass, glass over plain colour |
| **Depth** | Dim or shrink what is behind | Camera moves, focus blur, 8 to 20° tilt | Tilting anything people need to use |
| **Stagger** | Groups that arrive, 30 to 60 ms | Words and cards, 67 to 170 ms | Never on controls or menus |

### Combining them without excess

- **Two properties is normal, three is the limit, four needs a reason.** The usual pair is opacity with one movement.
- **Movement leads and opacity supports.** Opacity finishes first.
- **Bounce one property at most.** Never bounce opacity, colour or blur.
- **If blur and scale are both working, remove the travel.**
- **One accent colour, only while moving.**
- Squint at it. If you can name the effect, it is too strong. If you only notice that it feels good, stop.

## 25.5 Always

- Start from the element the user touched.
- Let every animation be interrupted and reversed.
- Animate size and radius when a shape changes. Never stretch it with scale.
- Hold still long enough to read: about 0.3 seconds per word, plus one second.
- Replace movement with a short fade for people who ask for reduced motion.
- Keep content visible without JavaScript.
- Watch it at one tenth of the speed before calling it finished.

## 25.6 Never

- Bounce in menus, forms or dashboards
- Anything that spins without a reason
- The same fade-up on every section
- Scroll hijacking, preloaders for ordinary pages, or custom cursors over real controls
- A cinematic curve on a click
- `transition: all`
- `ease-in` on anything the user is waiting for
- Several glowing gradients, or glass everywhere
- An effect because a library offers it

## 25.7 When DNYX and Apple disagree

They rarely do. When it happens:

1. **Is the user driving?** Follow Apple: immediate, interruptible, no bounce.
2. **Is it a story?** Follow DNYX: velocity cuts, morphs, a moving camera.
3. **Still unsure?** Look at how [DNYX's own website](https://www.dnyxstudios.com/) behaves. Even DNYX chooses the quiet option when people have work to do.

## 25.8 Before delivery

- [ ] Every animation has a job, and I can say it in one sentence.
- [ ] There is exactly one peak moment, or none.
- [ ] Every duration and curve comes from the tokens.
- [ ] Nothing I click waits for an animation.
- [ ] I interrupted every animation half way.
- [ ] I used it with only the keyboard.
- [ ] I tested reduced motion.
- [ ] I tested on a real, mid-range phone.
- [ ] I removed one thing.

---

# 26. VIDEO SHOTCRAFT — MASTER MOTION REFERENCE

A searchable catalogue of every style in [Video ShotCraft](https://vincentwei1021.github.io/video-shotcraft/) ([source code](https://github.com/Vincentwei1021/video-shotcraft), Apache-2.0, version 7c8f06b). Describe an effect in ordinary words, find its official ID here, then rebuild it in Remotion or HyperFrames.

**The IDs are official names. Never rename, translate or "improve" them.**

## 26.1 What is in it

| | Count |
|---|---|
| Recipe cards (one instruction file each) | **124** |
| Styles, each with its own ID and preview clip | **150** |
| Categories | 10 |

The two numbers differ because 105 cards hold one style, 12 hold two and 7 hold three (105 + 24 + 21 = 150). For a multi-style card the style ID is not the file name: `flash-cut` lives in the card `shot-transitions`. The links below already go to the right file.

**How far each style was checked:** 150 of 150 have a full entry made from the recipe, the demo code and the preview clip. **150 clips were viewed from start to finish**, as evenly spaced still frames (about 20 per clip for most of them), not as live playback. Very fast moments can fall between two frames. **The demo code was read in full for 149 styles**. `flash-cut` has no demo code in the repository.

## 26.2 From a request to a finished shot

For a whole video, start with 26.6: how many styles to use, and the scene plan to get approved. Then do this for each style:

1. **Find the ID.** If the user names one, use exactly that. If they describe an effect, search 26.4, then 26.5 when several fit. Say which ID you chose and why in one line. If nothing fits well, say so and name the nearest.
2. **Read its entry** in the catalogue, then open the original recipe and the demo code through the links. Recipes are written mostly in Chinese. When recipe and code disagree, **the code has the true values**.
3. **Check what it needs** ("Needs" in each entry): a screenshot, SVG paths, a font, `@remotion/motion-blur`, a shared helper file. Get those before writing code.
4. **Look at the project.** Its size, frame rate, fonts, colours and existing components decide the details. Convert frames: `new = recipe frames × project fps ÷ 30`.
5. **Rebuild the idea, not the file.** Keep the mechanism, the order and the ratios. Replace demo content, colours, glow and brand marks.
6. **Tone it.** Calm styles can be used as they are. "Adapt" means lower the overshoot and glow first. "Loud" styles are only for when the user asks for them (chapter 25 still applies).
7. **Render and look.** Make stills at the start, the fastest frame, the landing and the last frame. Fix, then render the whole shot.

**Licence.** Apache-2.0 allows reuse of the code, with its licence notice kept. The ShotCraft logo, name and sample copy belong to the project: replace them.

## 26.3 Rebuilding in Remotion and HyperFrames

### The rule behind every recipe

Every value is a **pure function of the frame**. No CSS transitions, no `Date`, no `Math.random()`, no timers. Otherwise frames render differently each time.

### The parts the demos share

| Helper file in the repository | What it gives you | Do you need it? |
|---|---|---|
| `demos/_fixtures/Polish.tsx` | Eases, `ramp`, `mix`, `velocity`, speed-based blur, two-layer shadow, grain, vignette | Used by nearly every demo. The ten lines below replace most of it. |
| `demos/_fixtures/Look.tsx` | Eight colour looks, type scale, stage, text reveal, sheen | Use your own brand instead |
| `demos/_fixtures/Brand.tsx` | ShotCraft's logo and slogans | **Always replace** |
| `demos/_fixtures/Fixtures.tsx` | A made-up dashboard | Replace with the real product |
| `demos/_fixtures/Motion.tsx` | Older demos drawn at 480 × 270 | Multiply its pixel values by 4 for 1920 × 1080 |
| `demos/_fixtures/PageCam2D.tsx` | A camera over a flat page | Useful for screenshots of long pages |

Only four demos use an extra package, `@remotion/motion-blur`. Everything else is React, Remotion, CSS 3D and SVG.

```tsx
const ramp = (f: number, start: number, dur: number, easing = Easing.bezier(0.22, 1, 0.36, 1)) =>
  interpolate(f, [start, start + dur], [0, 1], { easing, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const speed = (fn: (f: number) => number, f: number) => fn(f + 0.5) - fn(f - 0.5);   // feeds blur
const zoom = (a: number, b: number, t: number) => Math.exp(mix(Math.log(a), Math.log(b), t)); // even zoom to the eye
```

### Shared mechanisms

| Mechanism | How it is built | Example IDs |
|---|---|---|
| Camera over a page | One parent holds the page; move and scale the parent. Interpolate the *target's screen position*, not the camera centre. | `crash-zoom-punch`, `crane-rise-reveal`, `spotlight-hero-card` |
| Depth without a 3D library | `s = P / (P - z)` for each item, or CSS `perspective` with `translateZ` | `flying-words`, `carousel-3d`, `multiplane` |
| Mask opening | `clip-path`, `mask-image` or an SVG mask whose size follows one progress value | `text-as-mask`, `mask-wipe`, `circle-match-iris` |
| Drawing a line | `pathLength={1}` with `strokeDasharray` and `strokeDashoffset` | `draw-svg-trace`, `letterspace-materialize` |
| Hidden cut | Swap scenes on the frame that is covered or fastest | `invisible-cut`, `whip-pan`, `flash-cut` |
| Speed blur | Blur from the measured speed of the move, so it is zero at rest | `blur-slide`, `whip-pan` |
| Travelling light | Position moves **linearly**; never ease a light | `sheen-sweep`, `corner-spotlight-reveal` |
| Overshoot and settle | A damped spring, or `1 + a·e^(−t/τ)·cos(ωt)` after the landing frame | `crash-zoom-punch`, `card-stack` |

### The same recipe in HyperFrames

HyperFrames renders an HTML page by moving a paused GSAP timeline to each frame. **Tested:** the three-shot example below was rebuilt in HyperFrames 0.10.82 and rendered at 1280 × 720, 30 fps, 240 frames, then checked as frame sheets on 31 December 2026. The full source is `motion-design-by-msy/shotcraft/example-hyperframes.html`.

| Remotion | HyperFrames |
|---|---|
| `useCurrentFrame()` | The time HyperFrames seeks to. Seconds = recipe frames ÷ 30. |
| `ramp(f, 12, 22, ease)` | `tl.fromTo(el, from, { ...to, duration: 22/30, ease }, 12/30)` |
| `<Sequence from={68}>` | A position on the timeline: `68/30` |
| `Easing.bezier(a, b, c, d)` | GSAP `CustomEase`, or a plain function passed as `ease` (see `bezier()` in the example), which needs no plugin |
| Per-frame maths, such as a word tunnel or a crash-zoom camera | A `draw(time)` function called from the `hf-seek` event with `event.detail.time` |

```js
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });          // never let it play by itself
tl.fromTo(".word", { y: "0.38em", opacity: 0, filter: "blur(.1em)" },
  { y: 0, opacity: 1, filter: "blur(0px)", duration: 22 / 30, stagger: 4 / 30, ease: "power4.out" }, 0);
window.__timelines["main"] = tl;                     // same name as data-composition-id
window.addEventListener("hf-seek", (e) => draw(Number(e.detail?.time) || 0)); // per-frame maths
```

**Four things that went wrong in the test, and the fix for each**

| Problem | Cause | Fix |
|---|---|---|
| A line drawn with `strokeDashoffset` jumps or never moves | GSAP rounds pixel values to whole numbers, so 0 to -1 has no steps in between | Use `pathLength="1000"` and dash values to match (`160 840`, offset 0 to -1000), or set `autoRound: false`. In Remotion, `pathLength={1}` is fine. |
| The render stalled ("capture_streaming stalled") | A 7000 × 7000 px darkening layer that the camera also scaled up, on a busy laptop | Make the layer only as large as the camera can see (1956 × 1426 here). The next render finished. |
| Segoe UI came out as Roboto | HyperFrames replaces some system fonts with its own (its code maps `segoe ui` to `roboto`) | Ship the font file with the project and load it with `@font-face` |
| Two moves on one element fight each other | The timeline and `draw()` both write `transform` | Give each element one owner. In the example the timeline moves the cards and `draw()` moves the page that holds them. |

Choose **Remotion** when the shot depends on per-item maths, data or reusable React components. Choose **HyperFrames** when it is mostly HTML, GSAP or Three.js.

### In MSY's own toolkit

On MSY's PC, the `CLAUDE SKILLS` folder holds a Remotion project (`projects/remotion-starter`) and HyperFrames (`toolkit.cmd` makes its command available). They are not part of the GitHub repository; anywhere else, use your own Remotion project. Add each shot as a component in `src`, register it in `Root.tsx`, then:

```powershell
cd projects\remotion-starter
npx.cmd remotion still MyShot "..\..\outputs\check.png" --frame=33           # look at one moment first
npx.cmd remotion render MyShot "..\..\outputs\draft.mp4" --scale=0.5          # fast draft
```

### Worked example: three named styles as one sequence

Request: *"Use flying-words for the opening, crash-zoom-punch for the product reveal, and spotlight-hero-card for the final showcase."*

This is an original rebuild in MSY's calmer tone, not a copy of the demos. What was changed and why:

| Recipe | Kept | Changed |
|---|---|---|
| `flying-words` | Golden-angle placing, true perspective, fade curve over each word's life | 12 words instead of 22, no rings, dust or glow, and it leaves by blurring instead of looping |
| `crash-zoom-punch` | Small pull-back, then a 6 to 7 frame push in even (logarithmic) steps | Overshoot cut to 3%. No shake, no flash. |
| `spotlight-hero-card` | Darkened page, one lifted card, one light running round its edge, then it sits back | One lap instead of two, no gold, no camera tilt |

**What holds it together:** the last two shots share one page and one camera, so the card you crash into is the card that gets the light. Rendered with Remotion 4.0.552 at 1280 × 720 and 30 fps and checked frame by frame on 31 December 2026.

```tsx
import { AbsoluteFill, Easing, Sequence, interpolate, useCurrentFrame } from "remotion";

// Shared grammar: every value is a pure function of the frame. No CSS animation, no Date, no Math.random.
const ease = { out: Easing.bezier(0.22, 1, 0.36, 1), smooth: Easing.bezier(0.65, 0, 0.35, 1), exit: Easing.bezier(0.7, 0, 0.84, 0) };
const ramp = (f: number, start: number, dur: number, e: (t: number) => number = ease.out) =>
  interpolate(f, [start, start + dur], [0, 1], { easing: e, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const C = { stage: "#0d0f14", ink: "#f3f5fa", soft: "#8d95a8", accent: "#6f9bff", page: "#f4f5f8" };
const W = 1280, H = 720;

// 1. flying-words: 72 frames. Words are placed by golden angle and travel in z; the title never moves.
const WORDS = ["Timeline", "Easing", "Depth", "Springs", "Layers", "Camera", "Rhythm", "Type", "Light", "Blur", "Colour", "Stagger"];
const FlyingWords: React.FC = () => {
  const f = useCurrentFrame();
  const leave = ramp(f, 58, 14, ease.exit);
  return (
    <AbsoluteFill style={{ background: C.stage, fontFamily: "Segoe UI, Inter, sans-serif" }}>
      {WORDS.map((w, i) => {
        const u = (f / 90 + i / WORDS.length) % 1;                       // 0 far away, 1 past the lens
        const s = 4400 / (4400 - mix(-7000, 3200, u));                   // same maths as CSS perspective
        const a = i * 2.39996, r = 260 + ((i * 97) % 300), spread = 0.5 + u * 1.35;
        const o = interpolate(u, [0, 0.25, 0.6, 0.85, 1], [0, 1, 0.5, 0.2, 0]);
        const blur = u < 0.2 ? (0.2 - u) * 10 : u > 0.86 ? (u - 0.86) * 40 : 0;
        const x = Math.cos(a) * r * spread * s, y = Math.sin(a) * r * 0.62 * spread * s;
        const nearTitle = (x / 460) ** 2 + (y / 110) ** 2 < 1 ? 0.12 : 1; // keep the middle readable
        return <div key={w} style={{ position: "absolute", left: W / 2 + x, top: H / 2 + y, transform: `translate(-50%,-50%) scale(${s})`,
          fontSize: 46, fontWeight: 600, letterSpacing: "-0.02em", color: i % 4 === 1 ? C.accent : C.ink, opacity: o * nearTitle * (1 - leave), filter: `blur(${blur}px)` }}>{w}</div>;
      })}
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", color: C.ink, fontSize: 76, fontWeight: 600, letterSpacing: "-0.04em",
        opacity: 1 - leave, transform: `scale(${1 + leave * 0.35})`, filter: `blur(${leave * 10}px)` }}>Motion, organised.</AbsoluteFill>
    </AbsoluteFill>
  );
};

// 2 + 3 share one page and one camera, so the card that is zoomed into is the card that gets the light.
const CARD = { w: 300, h: 190, gap: 28 }, HERO = 4;
const pos = (i: number) => ({ x: (i % 3) * (CARD.w + CARD.gap), y: Math.floor(i / 3) * (CARD.h + CARD.gap) });
const PAGE = { w: 3 * CARD.w + 2 * CARD.gap, h: 3 * CARD.h + 2 * CARD.gap };
const PUSH = 26, HIT = 33;                                               // crash-zoom-punch: wind-up, then 7 frames

const camera = (f: number) => {
  const wide = 0.86 * mix(1, 0.97, ramp(f, PUSH - 8, 8, ease.smooth));   // small pull-back first
  if (f < PUSH) return wide;
  const p = ramp(f, PUSH, HIT - PUSH, ease.exit);
  const settle = f < HIT ? 1 : 1 + 0.03 * Math.exp(-(f - HIT) / 4) * Math.cos((f - HIT) * 0.75); // 3% and gone in half a second
  const pull = mix(1, 0.86, ramp(f, 116, 26, ease.smooth));
  return Math.exp(mix(Math.log(wide), Math.log(2.1), p)) * settle * pull; // log space: even growth to the eye
};

const PageShots: React.FC = () => {
  const f = useCurrentFrame();
  const z = camera(f), p = pos(HERO);
  const speed = Math.abs(Math.log(camera(f + 0.5) / camera(f - 0.5)));
  const t = ramp(f, PUSH, HIT - PUSH, ease.exit);
  const cx = mix(PAGE.w / 2, p.x + CARD.w / 2, t), cy = mix(PAGE.h / 2, p.y + CARD.h / 2, t);
  const dark = ramp(f, 52, 18, ease.smooth), lift = ramp(f, 66, 16) * (1 - ramp(f, 116, 18, ease.smooth));
  const lap = ramp(f, 80, 24, Easing.linear);                            // light travels at constant speed
  return (
    <AbsoluteFill style={{ background: C.page, opacity: ramp(f, 0, 8), fontFamily: "Segoe UI, Inter, sans-serif" }}>
      <div style={{ position: "absolute", width: PAGE.w, height: PAGE.h, transformOrigin: "0 0", filter: speed > 0.03 ? `blur(${Math.min(5, speed * 9)}px)` : undefined,
        transform: `translate(${W / 2 - cx * z}px, ${H / 2 - cy * z}px) scale(${z})` }}>
        {Array.from({ length: 9 }, (_, i) => i).sort((a, b) => Number(a === HERO) - Number(b === HERO)).map((i) => {
          const hero = i === HERO, q = pos(i), l = hero ? lift : 0;
          return (
            <div key={i} style={{ position: "absolute", left: q.x, top: q.y, width: CARD.w, height: CARD.h, borderRadius: 18, background: "#fff", padding: 22, boxSizing: "border-box",
              opacity: ramp(f, 2 + i * 1.5, 12), transform: `translateY(${mix(24, 0, ramp(f, 2 + i * 1.5, 16)) - 8 * l}px) scale(${1 + 0.03 * l})`,
              boxShadow: hero && f > 52 ? `0 0 0 3000px rgba(9,11,16,${0.95 * dark}), 0 ${26 * l}px ${50 * l}px rgba(0,0,0,.5)` : "0 1px 2px rgba(20,22,30,.08)" }}>
              <div style={{ fontSize: 13, color: C.soft }}>{hero ? "This week" : "Report"}</div>
              <div style={{ fontSize: 40, fontWeight: 600, letterSpacing: "-0.03em", color: "#12141a", fontVariantNumeric: "tabular-nums" }}>
                {hero ? `${Math.round(mix(0, 84, ramp(f, HIT + 2, 26)))}%` : `${31 + ((i * 17) % 60)}%`}</div>
              <div style={{ marginTop: 26, height: 8, borderRadius: 4, background: "#eceef3" }}>
                <div style={{ width: `${hero ? 84 * ramp(f, HIT + 2, 26) : 31 + ((i * 17) % 60)}%`, height: 8, borderRadius: 4, background: hero ? C.accent : "#c9cedb" }} /></div>
              {hero && lap > 0 && lap < 1 && (
                <svg width={CARD.w} height={CARD.h} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
                  <rect x={1} y={1} width={CARD.w - 2} height={CARD.h - 2} rx={17} fill="none" stroke={C.accent} strokeWidth={2} pathLength={1}
                    strokeDasharray="0.16 0.84" strokeDashoffset={-lap} strokeLinecap="round" opacity={Math.min(1, lap * 8, (1 - lap) * 8)} />
                </svg>)}
            </div>);
        })}
      </div>
      <div style={{ position: "absolute", bottom: 56, width: "100%", textAlign: "center", color: C.ink, fontSize: 32, fontWeight: 600, letterSpacing: "-0.02em",
        opacity: ramp(f, 122, 14), transform: `translateY(${mix(12, 0, ramp(f, 122, 18))}px)` }}>One card. The whole story.</div>
    </AbsoluteFill>
  );
};

export const LAUNCH_DURATION = 68 + 180;
export const LaunchSequence: React.FC = () => (
  <AbsoluteFill style={{ background: C.stage }}>
    <Sequence durationInFrames={72}><FlyingWords /></Sequence>
    <Sequence from={68}><PageShots /></Sequence>
  </AbsoluteFill>
);
```

Register it with `<Composition id="LaunchSequence" component={LaunchSequence} durationInFrames={LAUNCH_DURATION} fps={30} width={1280} height={720} />`.

**The HyperFrames version** of the same sequence is in `motion-design-by-msy/shotcraft/example-hyperframes.html`. To run it, create a project with `hyperframes init`, replace its `index.html` with this file, put `gsap.min.js` in a `vendor` folder beside it, then run `hyperframes render`.

## 26.4 Find a style by describing it

Search this list for the words the user used. One line per style: ID, then what people might call it.

### Opening & Brand

- `brand-ink-open`: logo intro, brand name appears letter by letter, letterpress, ink stamp, elegant opening, crosshair, paper background, minimal title **(calm)**
- `crane-rise-reveal`: zoom out reveal, pull back camera, start close on one row, reveal full dashboard, crane shot, camera rises, big picture reveal **(calm)**
- `dataviz-landscape-open`: data landscape, glowing lines, light streams, flowing data, rivers of light, futuristic data intro, lines merging, dark cinematic opening **(adapt)**
- `fracture`: shatter, broken pieces come together, explode, flying tiles, puzzle assembles, fragments, mosaic explosion, 3d shards **(loud)**
- `icon-field-colorize`: icon grid, app icons light up, grey to color, wave of color, many features, integrations wall, icons fill the screen **(adapt)**
- `letterspace-materialize`: logo draws itself, wide spaced letters, cinematic title, handwriting letters, elegant wordmark, letters grow, sunset title **(calm)**
- `magician-card-flourish`: magic trick, spinning card, card flies at camera, starburst flash, blue light burst, card throw, trading card reveal **(loud)**
- `orbit-ring-title-open`: cards circling a title, orbit, rotating ring of videos, carousel around text, showreel intro, floating cards, highlighted headline **(adapt)**
- `spotlight-hero-card`: spotlight on a card, dark page one card lit, card lifts, glowing border, focus on one feature, camera pushes in, highlight feature **(calm)**
- `stroke-segment-build`: neon sign turning on, flickering neon, letters light up, puzzle word, teaser title, broken letters form a word, suspense reveal **(loud)**
- `text-as-mask`: video inside text, text mask, words as window, zoom through letters, big bold letters, knockout text, footage in letters **(calm)**

### Typography

- `blur-slide`: words fade in one by one, blurry text gets sharp, soft focus title, words rise up, apple style text reveal, blur in text, calm headline animation, title and subtitle entrance **(calm)**
- `brace-expand`: curly brackets open, braces reveal title, code brackets animation, curtain text reveal, developer title card, brackets spread apart, coding logo intro **(adapt)**
- `countdown-arc-scatter`: numbers on a dial, spinning number wheel, number becomes headline, countdown title, minutes to install, gauge stops on number, rotating numbers arc, time saving claim **(adapt)**
- `document-typewriter-reveal`: document writes itself, ai writing a report, page typing animation, auto generated document, notes app demo, cursor writing page **(calm)**
- `flying-words`: words flying at the camera, warp tunnel text, words rushing past, star wars word tunnel, keyword cloud in 3d, hyperspace text, zooming words, infinite word loop **(loud)**
- `glitch-cycle`: glitch text, scrambled letters, decoding text effect, hacker text, rgb split text, matrix text scramble, loading status text, cyberpunk title **(loud)**
- `gradient-word-sweep`: gradient text fill, glowing word, electric text, lightning on text, rainbow gradient sweep, word charging up, neon slogan, ai glow text **(loud)**
- `lead-word-zoom-assemble`: big word shrinks into sentence, introducing product title, word zooms out, sentence builds around word, keynote title animation, apple launch text, large text scales down **(calm)**
- `marker-underline-title`: marker underline, hand drawn underline, highlighter stroke under word, brush stroke text, sketch underline, emphasize one word, pen line under text **(calm)**
- `outline-word-fill`: outlined text fills in, hollow text to solid, word lights up, dashed circle around word, target lock title, stroke text animation, text switches on **(adapt)**
- `paper-title-card`: quote card, serif sentence on paper, words stamp in, chapter card, breathing title, letterpress text, one highlighted word, statement between scenes **(calm)**
- `pill-chip-slot-cycle-handled`: changing word in a pill, rotating word in sentence, slot machine text, word swaps in badge, resizing pill, rolling words, text pushes apart **(calm)**
- `pill-slot-cycle`: rotating words in a pill, slot machine word, changing word at end of sentence, flipping badge, cycling features text, word carousel **(calm)**
- `text-column-converge`: two words slide together, text joins in the middle, words on left and right, changing feature names, small monospace title, minimal tech outro **(calm)**
- `title-demote-to-label`: big title shrinks to corner, headline becomes label, title moves to top left, section header animation, chapter title transition, sticky heading **(calm)**
- `split-text-stagger`: letters slide up one by one, masked text reveal, text rises from line, letter stagger, split text animation, letters pop up from below **(calm)**
- `drift-assembly`: letters float together, scattered letters form word, letters drift in, stranger things title, letters assemble, blurry letters join **(adapt)**
- `text-on-path`: text follows a curve, words along a line, text on path, letters ride the graph, growth chart title, curved text straightens **(adapt)**
- `letter-drop-physics`: letters falling, bouncing letters, text drops from top, gravity text, letters hit the ground, playful title, wobbly letters, cartoon title **(loud)**
- `font-weight-pump`: text pulses to music, bold text on beat, font weight animation, thick thin letters, music synced text, beat typography **(loud)**
- `karaoke-fill-sync`: karaoke text, words light up as spoken, text fills with color, read along highlight, scroll text reveal color, lyrics animation **(calm)**
- `error-retype`: typing text, typewriter effect, delete and retype, text corrects itself, cursor typing animation, backspace text **(calm)**
- `vertical-word-roll-blur-cycle`: rolling words, word wheel, text picker scroll, rotating last word, words scroll up with blur, built for text loop **(calm)**
- `word-relay-filmstrip`: scrolling screenshots with changing word, film strip pages, split screen text and images, verb changes with picture, editorial layout, features with screenshots **(calm)**
- `word-relay-geometry`: three words with shapes, spinning circle behind word, interlocking circles text, metallic text shine, faster better stronger, outline to filled text **(adapt)**

### UI Entrance

- `avatar-bracket-carousel`: swap the picture in a sentence, rotating avatars, focus bracket, viewfinder corners, icon carousel in text, cycling roles, slot changes while text stays, vertical icon queue **(calm)**
- `bezier-source-converge-merge`: many into one, lines converge to logo, sources merge, data flowing along curves, icons sucked into logo, connect the tools, integration animation, dots moving on lines, unified platform **(calm)**
- `card-stack`: cards fan out, hand of cards, stack of cards, cards pile up then spread, template library intro, pick one card, deck opens, playing cards fan **(calm)**
- `carousel-3d`: spinning ring of cards, 3d carousel, rotating gallery, cards in a circle, merry go round, looping showcase, circular slider **(adapt)**
- `cloner-depth-echo`: duplicate the card, clones behind, echo trail, copies in a line, one becomes many, multiply, ghost copies, depth trail **(adapt)**
- `deck-deal-flyin`: dealing cards, cards fly into grid, deck of cards, fill the page fast, cards thrown onto table, grid fills up, lots of content, camera over desk **(adapt)**
- `doc-park-left-pill-deal`: document slides left, findings one by one, key takeaways, pills appear with captions, source document stays, ai summary, recommendations list, word by word caption **(calm)**
- `draw-svg-trace`: line draws itself, outline animation, pen draws box, stroke animation, ink border, draw then reveal, hand drawn frame, svg path drawing, underline a word **(calm)**
- `contact-shadow-lift`: card lifts up, floating card, realistic shadow, card picked up, hover effect, shadow gets softer, choose a plan, select a card, depth and weight **(calm)**
- `integration-hub-map`: page flips over, app icons connect, integrations hub, light tubes, connected apps, neon lines to center, ecosystem, pulses along lines **(loud)**
- `list-reveal`: menu items appear one by one, list animation, sidebar entrance, staggered list, rows fade in, navigation reveal, gentle scale in, settings menu **(calm)**
- `list-stack-press`: cards stack up with counter, list builds from below, cards land with weight, number goes up, feed fills, stack bounces, inbox filling, rolling counter **(adapt)**
- `neon-frame-forerun`: neon frame, glowing border draws, light traces the screen, cyber ui reveal, glowing outline, parts drop into page, tron style, laser frame **(loud)**
- `neon-frame-orbit-drop`: camera circles the screen, everything drops at once, orbit around ui, neon border, page assembles in air, 3d screen turn, floating elements land **(loud)**
- `page-waterfall-wall`: scrolling wall of screens, infinite columns, tilted grid moving, endless content, pages flowing up and down, 3d marquee, template wall, background of screenshots **(calm)**
- `product-card-progressive-assemble`: card fills itself in, autofill animation, skeleton loading to content, price crossed out, product card builds, form fills automatically, highlight text, ai fills fields, discount reveal **(calm)**
- `radial-wave`: dot grid ripple, wave from center, dots light up, power on effect, pulse grid, ripple of dots, network activation, led matrix **(adapt)**
- `research-card-stack-scroll`: cards keep piling up, papers stacking, reading many documents, stack scrolls down, fast document pile, research papers, blurred stack, processing files **(adapt)**
- `row-embed`: table rows drop in, rows fall into place, data fills table, rows snap into page, glow line on landing, table builds itself, rows slot in **(calm)**
- `value-stagger-gradient`: bars rise one by one, equalizer bars, gradient bars, bar chart intro, wave through bars, blue to purple bars, staggered bars, pulse from the middle **(adapt)**
- `bento-light-up`: bento grid lights up, cards light one by one, glowing border runs around card, feature grid reveal, dark cards turn on, light traces edge, feature wall, amber glow **(calm)**
- `wireframe-draw-on`: wireframe to real design, blueprint draws itself, sketch becomes app, scan line reveal, design to product, line drawing ui, interface draws on, glowing scan **(calm)**

### Camera

- `basic-3d-scene`: 3d slides, camera flies between cards, prezi style, impress.js, chapter cards, floating cards, zoom out to overview, three steps **(calm)**
- `crash-zoom-punch`: crash zoom, fast zoom in, punch in, snap zoom, zoom into card, impact zoom, sudden close-up **(loud)**
- `cursor-flyover`: cursor tour, mouse moves and clicks, dashboard walkthrough, camera follows cursor, zoom to each feature, product demo, screen recording style, click ripple **(calm)**
- `multiplane`: parallax, layered depth, 2.5d, sliding cards, blurred foreground, depth of field, side scroll, horizontal pan, multiplane camera **(calm)**
- `graze-face-tour`: macro shot of UI, low angle, close-up interface, shallow depth of field, skim over screen, floating text shadow, camera glides over app, cinematic UI **(adapt)**
- `tilt-reveal`: page stands up, screen tilts up, laptop lid opening, dashboard reveal, 3d reveal, flat to upright, hero product reveal, perspective tilt **(calm)**
- `overhead-tabletop-drop`: top down desk, pages on a table, overhead camera, pick one page, drop into page, tabletop, papers on desk, zoom into website **(calm)**
- `exploded-view`: exploded view, layers separate, UI comes apart, 3d layers, isometric app, product anatomy, floating panels, reassemble, layer stack **(adapt)**
- `drone-dive-landing`: drone shot, dive in, bird's eye view, top down zoom, swoop down, land on card, fly into dashboard, aerial **(adapt)**
- `steep-tilt-glide`: steep angle, side view of screen, gliding past UI, perspective wall, long panel slide, speed trail, tilted website, cinematic pan **(adapt)**
- `bullet-time-freeze-orbit`: bullet time, matrix effect, time freeze, frozen chart, camera orbits, pause and rotate, 3d chart, slow motion, dramatic stats **(adapt)**
- `pull-back-isolation`: zoom out, pull back, isolate one card, others fade to black, lonely card, spotlight metric, dark background, focus on number **(calm)**
- `terminal-3d`: terminal window, command line, code typing, 3d terminals, developer tool, cli demo, hacker screen, camera flies between windows, install command **(adapt)**

### Data Visualization

- `before-after-slider-scrub`: before and after, comparison slider, drag to compare, split screen, wipe reveal, old vs new, image slider, grey to colour **(calm)**
- `oscilloscope-stream`: live graph, moving line chart, heartbeat line, monitor, spike alert, real time data, streaming chart, stock line **(calm)**
- `unit-dot-swarm-regroup`: dots form a number, particles become chart, dot swarm, bubbles to bars, people as dots, data story, big number, infographic **(calm)**
- `axis-rescale-shock`: chart breaks out, off the charts, line shoots up, growth spike, axis rescales, record sales **(adapt)**
- `needle-sweep-selftest`: speedometer, gauges, needle sweep, car dashboard, dials, system check **(calm)**
- `tape-scroll-fixed-pointer`: scrolling ruler, moving scale, number jumps, speed tape, limit broken, vertical meter **(calm)**
- `changelog-scroll-brake`: fast scroll, scroll stops, changelog, release notes, long list, highlight row **(calm)**
- `brake-reticle-lock`: target lock, corner brackets, scroll stops, viewfinder, focus on item, fast list **(adapt)**
- `timeline-travel`: timeline, milestones, history, roadmap, camera moves sideways, version history **(calm)**

### Interaction

- `autolayout-gap-dial`: spacing slider, gap changes, blocks spread apart, number counting up, design tool, selection box, elastic spacing, layout adjusts **(calm)**
- `panel-to-canvas`: rows turn into cards, list to board, items fly out of panel, checkbox select, cards land tilted, add to board, drag to canvas, kanban **(calm)**
- `diagram-cascade`: diagram builds itself, tree grows, flowchart animation, org chart, mind map, lines connect boxes, AI generates diagram, prompt to chart **(calm)**
- `chip-grid-single-select-blackout`: choose a plan, select option, pills, button turns black, pricing reveal, price drop, single choice, others fade **(calm)**
- `cast-ensemble`: multiplayer cursors, team working together, name tags, whiteboard, live collaboration, many mouse pointers **(calm)**
- `glass-pill-dictation-typing`: glass search bar, AI prompt box, typing text, glowing input, frosted pill, dictation **(calm)**
- `hashtag-to-pill-materialize`: hashtag becomes tag, word turns into pill, typing a tag, label animation, text to button, notes app, instant switch, shrink into place **(calm)**
- `picker-carousel-feature-cycle`: wheel picker, scrolling list, iphone picker, feature list, snap scroll, rotating options **(calm)**
- `segmented-thumb-hero`: toggle, switch, segmented control, button slides, mode change, tab switch **(calm)**
- `theme-sweep-toggle`: dark mode, light to dark, theme switch, night mode, diagonal wipe, day and night **(calm)**
- `palette-theme-ripple`: circle reveal, dark mode, command palette, ripple, theme change, spotlight search **(calm)**
- `type-and-filter`: search, filter results, typing in search, find item, cards disappear, click result **(calm)**
- `voice-waveform-live`: voice recording, sound wave, audio bars, speech to text, microphone, voice message **(calm)**

### Transitions

- `bottom-push-stack-wipe`: page pushes up from below, slide up transition, colour block pages, stacked sections, chapter change, push transition, next slide shoves old one out, vertical swipe **(adapt)**
- `card-flip-reveal`: flip cards, card turns over, 3d card flip, numbers on the back of cards, front and back of card, stats reveal, before and after numbers, dark cards turn white **(calm)**
- `card-flock-tumble`: cards tumbling in 3d, windows spinning into a stack, sucked into the centre, smoke ring, energy burst, giant glowing word, portal ring, screens collapse into logo **(loud)**
- `circle-match-iris`: circle transition, iris wipe, avatar turns into chart, circle opens to next scene, match cut, round reveal, progress ring, dot expands to fill screen **(calm)**
- `gradient-transition`: moving gradient background, animated colours, colour mesh background, soft colour shift, rotating colour wheel, ambient background, stripe style gradient, purple pink blue background **(calm)**
- `line-carry-transition`: line leads the camera, progress bar turns into a frame, follow the line, continuous line, line draws a box, sideways camera move, saul bass style, one line animation **(calm)**
- `mosaic-reframe`: photo grid rearranges, layout morph, tiles shuffle into new layout, bento grid animation, gallery transition, pictures fan out, polaroids spread, grid to collage **(calm)**
- `barn-door-split`: doors open, screen splits in half, page opens like curtains, split reveal, light through the crack, old version to new version, two halves slide apart, version launch **(adapt)**
- `ink-bleed-reveal`: ink spreading, ink drop transition, watercolour reveal, liquid mask, organic edge, ink on paper, bleeding ink, brush reveal **(adapt)**
- `flash-cut`: white flash, flash transition, camera flash cut, quick white cut, flash between scenes, bright cut, hidden cut, zoom then flash **(adapt)**
- `whip-pan`: whip pan, fast sideways camera, swish pan, motion blur transition, camera whips to next scene, cards rushing past, spin and stop, smear transition **(adapt)**
- `mask-wipe`: card expands to full screen, zoom into a card, open card transition, window grows, app store card animation, shared element transition, thumbnail becomes page, step into the screen **(calm)**
- `glitch-displace`: glitch transition, screen tearing, digital distortion, signal error, rgb split, broken tv effect, horizontal strips shaking, data corruption **(loud)**
- `invisible-cut`: object passes in front of camera, seamless cut, hidden cut, one take feel, foreground wipe, blurred object swipes past, continuous shot, cut behind an object **(calm)**
- `versus-slam`: versus screen, two sides crash together, split screen comparison, vs animation, old way vs new way, red and black halves, collision, diagonal split **(loud)**
- `light-leak-burn`: light leak, film burn, warm flare transition, sunlight sweep, orange glow transition, vintage film look, golden hour, lens flare wipe **(adapt)**
- `letterform-zoom`: zoom through a letter, fly through text, camera goes inside the word, letter cut out reveal, text mask zoom, enter the title, type portal, knockout text zoom **(adapt)**
- `white-flash-logo-simplify-cut`: logo white flash, shiny logo becomes flat, liquid metal text, chrome logo reveal, iridescent word, flash to white logo, holographic text, logo simplifies **(adapt)**
- `blinds-slice`: window blinds transition, vertical strips flip, page turns in slices, louver effect, strips rotating, slices turn over, venetian blinds wipe, 3d strips **(adapt)**

### Rhythm

- `paparazzi-flash`: camera flash, paparazzi, photo shoot, white flashes, viewfinder, award reveal, snapshots, zoom in with flashes **(loud)**
- `beat-step-list-theme-cycle`: word list scroll, changing words, color changes on beat, pill highlight, rotating adjectives, theme switch, slot machine words, make it modern **(adapt)**
- `comic-panel-split`: comic book panels, split screen, slanted panels, manga layout, three angles, diagonal cuts, graphic novel **(loud)**
- `quad-split-parallel-scenes`: four screens at once, split screen, 2x2 grid, multitasking, many features fast, parallel scenes, busy montage **(adapt)**
- `jump-cut-punch-in`: jump cut, zoom in steps, punch in, closer and closer, sudden zoom, documentary zoom, focus on number **(adapt)**
- `sakuga-timing-shift`: stop motion to smooth, choppy then smooth, anime dash, flipbook, hand drawn, frame rate change, speed lines **(loud)**
- `freeze-annotate`: pause and circle, freeze frame, marker circle, hand drawn arrow, annotate, video paused, highlight one card **(adapt)**
- `trailer-bumper`: trailer intro, fast cuts, cut to black, teaser hook, cold open, quick montage, black screen then title **(adapt)**

### Light & Emphasis

- `assemble-then-type-flyin`: page builds itself, website assembling, letters flying in, tumbling letters, 3D letters land, skeleton then text, blocks fly into place, hero section reveal **(adapt)**
- `aurora-bloom-bg-flip`: background turns dark, light to dark, purple glow, aurora gradient, everything changed moment, soft colour cloud, blurry text swap, mood change, gradient rising **(calm)**
- `brand-frame-snap`: coloured border around video, brand frame, frame changes colour, mode switch, design to dev mode, screen recording frame, thick outline, instant colour swap **(adapt)**
- `reticle-lock-on`: target brackets, camera focus corners, lock on target, highlight one card, look here, viewfinder frame, corner marks snap, sci-fi interface, focus box **(adapt)**
- `glow-orb-ambient`: glowing blobs, soft colour lights, ambient background, frosted glass card, dark mood, floating glow, blurred orbs, glass effect, slow background movement **(calm)**
- `flyline-arc`: glowing line between cards, light trail, connect two points, data flow, curved line, comet line, linking, beam of light, arc animation **(calm)**
- `orb-flyline-relay`: three step process, glowing nodes, light passes along, relay of light, connected circles, chain reaction glow, pipeline animation, energy travelling, step by step dark **(calm)**
- `attention-bounce`: bouncing icon, dock icon jump, app icon bounce, notification badge, cartoon squash, look at me, new feature popup, jumping logo, playful icon **(adapt)**
- `hit-counter`: combo counter, game hit effect, damage numbers, cards slam down, freeze frame hit, arcade style, points popping up, x3 combo, video game look **(loud)**
- `anime-impact`: anime impact frame, negative flash, speed lines, manga lines, punch zoom, inverted colours, comic hit, dramatic crash, red blue fringe **(loud)**
- `spotlight-sweep`: spotlight on text, torch light reveals words, swinging lamp, stage light, theatre title, light finds the text, dark title reveal, searchlight, pendulum light **(calm)**
- `sheen-sweep`: shine across card, light glint, metal card, credit card shine, gloss sweep, reflection passes, premium card, glare effect, black card **(calm)**
- `radial-ripple-phone-chips`: phone in the middle, app mockup, circles in background, water ripple, floating labels, feature callouts, auto scrolling phone, app promo, concentric circles **(calm)**
- `misregistration-hit`: print misalignment, riso print, two colour offset, pink and blue text, screen print look, poster title hit, colour split text, ink layers, stamp effect **(adapt)**
- `scan-bracket-sweep`: scanning document, scanner line, AI reads file, corner brackets, document upload, laser line up and down, analysing file, OCR animation, processing **(calm)**
- `scanline-annotate-focus`: website analysis, scanning a page, labels appear, AI understands page, annotate parts, detect elements, blue scan line, brand audit, boxes around sections **(calm)**
- `scanline-assemble-flyin`: website builds itself, blueprint grid, blocks fly in, scan line builds page, construction animation, page assembling, AI builder, parts snap into place, neon line **(adapt)**
- `kanada-perspective-snap`: card swings in, warped perspective, fisheye card, anime camera, fast 3D entrance, snap flat, speed lines, dramatic card reveal, tilt and snap **(loud)**
- `score-slam`: card slams down, big number impact, scoreboard, shockwave ring, screen shake, heavy drop, shards fly, sports result, thud landing **(loud)**
- `impact-burst-kit`: card drops into place, neighbours pushed away, shockwave, screen shake, middle card lands, cards react, heavy landing, burst ring, empty slot filled **(loud)**
- `glow-wake-sleep-panel`: light passes over interface, purple edge glow, dark teaser, panel lights up then fades, sneak peek, glowing edge, reveal in the dark, light sweep on screen **(calm)**
- `slide-spotlight-pan`: glow along edge, camera pans across dashboard, purple light line, dark interface tour, light travels, neon edge, wide screen pan, light follows border **(calm)**
- `corner-spotlight-reveal`: screen lights up, light from corner, reveal from black, spotlight grows, lights on, dark to visible, soft circle reveal, product first look, glow opens screen **(calm)**

### Outro

- `grain-dissolve`: dissolve to grain, text turns to dust, particles, noise, sand text, logo forms from particles, disintegrate, static, glowing wordmark **(adapt)**
- `logo-shrink-wordmark-lockup`: logo reveal, end card, ring shrinks, logo and name, tagline, spinning circle, neon ring, brand outro, lockup, logo animation **(adapt)**
- `neon-triple-marquee`: neon sign, scrolling text, marquee, neon letters, ticker, flickering lights, night club, brick wall, retro neon, three words **(loud)**
- `outro-group-photo-launch`: everything flies in, group photo, features around logo, collage ending, launch finale, floating cards around title, recap ending, gold dust **(adapt)**
- `ui-strip-away-outro`: interface disappears, UI fades away, only button left, publish button, clean ending, strip away, end on logo, minimal outro, click to finish **(calm)**
- `icon-flip-bloom`: icon flips into logo, coin flip, logo reveal, icon morph, app icon to logo, spin and change, wobble icon, brand transformation **(adapt)**
- `input-morph-assemble`: input becomes logo, search bar morph, chat box to logo, shape morph, logo builds from parts, send button, blueprint outlines, assemble logo, ai prompt box **(calm)**

## 26.5 Styles that are easy to confuse

| You want | Choose | Not |
|---|---|---|
| **A zoom into something** | `crash-zoom-punch` for a hit in 6 frames; `drone-dive-landing` to fall from above and brake | `crane-rise-reveal` does the opposite: it starts close and pulls out |
| **A light on one card** | `spotlight-hero-card` for a full story with camera and lift; `bento-light-up` to light many cells in turn | `sheen-sweep` is one quick glint; `spotlight-sweep` lights text |
| **Pulling back to isolate one thing** | `pull-back-isolation` darkens the neighbours | `ui-strip-away-outro` removes the interface for good, as an ending |
| **Text through or inside letters** | `text-as-mask` plays footage in the letters | `letterform-zoom` travels *through* a letter into the next scene |
| **Words that change in place** | `pill-slot-cycle` for a pill; `vertical-word-roll-blur-cycle` for a bare word; `pill-chip-slot-cycle-handled` when the width must adapt | `glitch-cycle` dissolves into noise |
| **Typing** | `document-typewriter-reveal` for a page; `error-retype` for a correction; `glass-pill-dictation-typing` for voice input | `type-and-filter` is a whole search interaction |
| **Cards arriving** | `card-stack` springs up and fans out; `deck-deal-flyin` deals into a grid; `list-stack-press` stacks a list with a counter; `research-card-stack-scroll` piles papers | `product-card-progressive-assemble` builds *one* card from its parts |
| **Cards round a circle** | `carousel-3d` is a true 3D ring; `orbit-ring-title-open` circles a title | `card-flock-tumble` tumbles and bursts |
| **An interface drawing itself** | `wireframe-draw-on` for blueprint to real; `scanline-assemble-flyin` for parts landing behind a scanner; `draw-svg-trace` for one outline | `assemble-then-type-flyin` brings frames first, then letters |
| **A frame closing round a target** | `reticle-lock-on` once; `scan-bracket-sweep` with a scanning line; `scanline-annotate-focus` with captions; `brake-reticle-lock` after a fast scroll | `avatar-bracket-carousel` keeps the frame still and moves the content |
| **A hidden cut** | `whip-pan` sideways; `flash-cut` in a flare; `invisible-cut` behind a passing card; `mask-wipe` through a card that grows | `barn-door-split` and `blinds-slice` are visible wipes |
| **A round opening** | `circle-match-iris` lands on a matching circle; `palette-theme-ripple` changes the theme from a point | `corner-spotlight-reveal` opens from a corner with light |
| **Light to dark** | `aurora-bloom-bg-flip` as a turning point; `theme-sweep-toggle` as a feature | `brand-frame-snap` flips a coloured frame |
| **A logo ending** | `logo-shrink-wordmark-lockup` for a clean lock-up; `input-morph-assemble` when the interface becomes the logo; `icon-flip-bloom` when an icon becomes it | `outro-group-photo-launch` is a stage finale |
| **A freeze** | `freeze-annotate` to add notes; `bullet-time-freeze-orbit` to circle it | `paparazzi-flash` is a burst of flashes |

`MSY synthesis`, based on the recipes and the official descriptions.

## 26.6 Sequences that work together

| Film | Sequence |
|---|---|
| **MSY's example** | `flying-words` → `crash-zoom-punch` → `spotlight-hero-card` |
| Calm software launch | `letterspace-materialize` → `blur-slide` → `crane-rise-reveal` → `type-and-filter` → `ui-strip-away-outro` |
| AI assistant demo | `glass-pill-dictation-typing` → `scanline-annotate-focus` → `product-card-progressive-assemble` → `input-morph-assemble` |
| Feature list | `title-demote-to-label` → `pill-slot-cycle` → `bento-light-up` → `logo-shrink-wordmark-lockup` |
| Data story | `chart-live-moves` styles such as `axis-rescale-shock` → `unit-dot-swarm-regroup` → `before-after-slider-scrub` |
| Energetic teaser (loud) | `trailer-bumper` → `whip-pan` → `score-slam` → `outro-group-photo-launch` |

### How many styles to use

MSY's preference: several main styles and only a few supporting ones, so a video feels full but not crowded.

| Length | Main styles | Supporting styles |
|---|---|---|
| 20 seconds | 4 to 5 | 1 to 2 |
| 30 seconds | 5 to 6 | 2 |
| 60 seconds | 8 to 10 | 2 to 3 |

- A **main** style carries a whole scene. A **supporting** style is a small touch inside a scene, such as a text entrance or a transition.
- **15 is the most, not the target.** A showreel can sit at the top of the range, because variety is its point. A client or product film sits at the bottom, because the message comes first.
- **To fill a scene, don't add a style.** Use a slow camera move, some depth, or one small thing that keeps moving.
- Choose styles MSY has not used yet before repeating old ones.

### Rules for joining them

- One main style per scene, and each main style leads only once in the film.
- One or two big moments. Every other scene is quieter, so people have time to read and look.
- Something carries over every cut: an object, a colour or a position.
- One look throughout: the same colours, fonts and smoothness.
- 0.5 to 1 s of rest after each landing.

**Before animating, write the plan:** one line per scene with its time, what happens and its style ID, marked main or supporting. Get it approved first.

## 26.7 The complete catalogue

### Opening & Brand (11 styles)

#### `brand-ink-open`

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

#### `crane-rise-reveal`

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

#### `dataviz-landscape-open`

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

#### `fracture`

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

#### `icon-field-colorize`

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

#### `letterspace-materialize`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/letterspace-materialize.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/letterspace-materialize.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/letterspace-materialize/LetterspaceMaterialize.tsx) · Calm: use as it is

- **What you see:** A violet dusk landscape over still water. Tiny white marks appear across the sky at the same moment and grow into one widely spaced wordmark, all letters finishing together, with a soft glow and a faint reflection. Then stillness.
- **How it works:** Every letter is one stroke path with pathLength 1, drawn by dash offset from the same progress on bezier(.5,0,.3,1), no stagger. Thin 5.5px lines, 30px gaps. Glow rises in the last 30% of the drawing and falls after it. Faint mirrored copy in the water. The word stays still while the vector dusk scene pushes in slowly: far 1.02, near 1.035.
- **Timing (30 fps):** 105f. Rest 16f, drawing f16-68 with no stagger, glow falls f68-82, final hold 37f.
- **Use for:** Premium brand opening, calm trailer title, chapter card.
- **Combine with:** `text-as-mask` (name first, then a window to the product); `crane-rise-reveal` (slow name, slow camera); `sheen-sweep` (one light pass on the next card)
- **Choose it instead of:** draw-svg-trace traces a drawing or logo; brand-ink-open prints letters one by one. Use this when the name should appear as one object.
- **Needs:** shared _fixtures: Polish; letter paths must be redrawn for your own name
- **Watch out:** Staggering the letters was rejected by the author: a name is one object. Needs stroke paths, not a normal font.

#### `magician-card-flourish`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/magician-card-flourish.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/magician-card-flourish.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/magician-card-flourish/MagicianCardFlourish.tsx) · Loud: only on request

- **What you see:** A blue starburst flashes on black and a tiny card leaves it, spinning along an arc toward the viewer. It stops facing front and nearly fills the height. A sheen crosses it once and a headline rises on the right.
- **How it works:** Card flies from scale about .10 with true perspective scale F/(F+z), F 900, z 14000 to 0, on an arc (470px right, 230px up) back to x 700. Spins 13 whole turns around its diagonal axis with rotate3d, perspective 1300x1.72. Final scale 1.72. CameraMotionBlur (shutter 150, 7 samples) wraps only the flight. Sheen is a clipped screen-blend band.
- **Timing (30 fps):** 156f. Flash 0-9 (tail to 12), flight 9-57 with slow first 7f, freeze at f57 without bounce, light pulse 57-79, sheen 65-91, headline 67/74, subline 86, then hold.
- **Use for:** Showy launch of a card, ticket, pass or collectible.
- **Combine with:** `sheen-sweep` (same card, one calm light pass); `paparazzi-flash` (award mood after the freeze)
- **Choose it instead of:** card-flip-reveal turns once with meaning; tilt-reveal is quieter still. Choose this only when a trick is wanted.
- **Needs:** @remotion/motion-blur; shared _fixtures: Polish, Look, Brand
- **Watch out:** Turns must be a whole number or the card stops at an angle. Lay the card out at final size or the text is soft. Stop dead, no bounce.

#### `orbit-ring-title-open`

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

#### `spotlight-hero-card`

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

#### `stroke-segment-build`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/opening/stroke-segment-build.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/stroke-segment-build.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/opening/stroke-segment-build/StrokeSegmentBuild.tsx) · Loud: only on request

- **What you see:** On a dark wall, separate pink neon tube pieces flicker on in a scrambled order and make no sense yet. After a short silence the last pieces strike and the word SHIP is suddenly readable, with a surge of light and a long rest.
- **How it works:** The word is cut into 16 stroke segments, started from a fixed ORDER list; unlit ones are not rendered. Each flickers through opacity 0, 1, .12, .95, .4, 1, then rests at .58 with a 3.5% hum. The last three are the key pieces. At the reveal all go to 1 and surge to 1.25, scale 1.02. A blurred mirror copy gives a reflection.
- **Timing (30 fps):** 165f. First 13 segments start f12-72, gaps shrinking; 14f silence; key pieces at 86, 93, 99; 7f per strike; reveal f105; surge 3f up, 19f down; subtitle f113-129; hold to 165.
- **Use for:** Teaser for a one-word message or launch date.
- **Combine with:** `white-flash-logo-simplify-cut` (tension, then the clean mark); `neon-frame-orbit-drop` (same neon world)
- **Choose it instead of:** draw-svg-trace draws in reading order with no suspense; letterspace-materialize is the calm version. Use this to hide the word until the end.
- **Needs:** shared _fixtures: Polish, Look, Brand; hand-drawn letter segments
- **Watch out:** If the word can be guessed early the shot is dead: keep the key strokes for last. Without the neon look, thin plain strokes suit calm brands.

#### `text-as-mask`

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

### Typography (25 styles)

#### `blur-slide`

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

#### `brace-expand`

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

#### `countdown-arc-scatter`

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

#### `document-typewriter-reveal`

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

#### `flying-words`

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

#### `glitch-cycle`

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

#### `gradient-word-sweep`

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

#### `lead-word-zoom-assemble`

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

#### `marker-underline-title`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/marker-underline-title.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/marker-underline-title.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/marker-underline-title/MarkerUnderlineTitle.tsx) · Calm: use as it is

- **What you see:** A bold two-line title, Meet the new / video-shotcraft, rises softly into focus on a pale grey-white page. After a short pause a rough black marker stroke is drawn left to right under the italic word new, thicker in the middle and climbing slightly. Then it rests. No exit.
- **How it works:** Lines: y 36px, blur 8px, opacity on one (.16,1,.3,1) progress. Stroke: generated polygon 252px wide, seeded wobble, thin ends, revealed by a growing clip rect with 1-(1-t)^2.2. SVG filter adds rough edge (displacement 1.8) and dry-brush gaps; multiply blend; bottom -20px. Title 118px/700.
- **Timing (30 fps):** 75f. Line 1 0-22, line 2 4-26. Stroke 32-42 (10f). Still 42-75 (33f) with a push to 1.015.
- **Use for:** Stress one word (new, free, AI) for a warm, human or editorial brand.
- **Combine with:** `blur-slide` (Reveal the line first, then underline); `scanline-annotate-focus` (More annotation marks on a real page)
- **Choose it instead of:** draw-svg-trace draws any outline; karaoke-fill-sync underlines while reading; paper-title-card uses a clean straight rule.
- **Needs:** _fixtures Polish, Brand; the stroke is generated in code
- **Watch out:** Left end low, right end high; the reverse looks fake. Slower than 14f looks like a loading bar. Too low reads as a divider. Refit the stroke length per word.

#### `outline-word-fill`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/outline-word-fill.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/outline-word-fill.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/outline-word-fill/OutlineWordFill.tsx) · Adapt: tone it down first

- **What you see:** A huge outlined word, Faster, snaps down to normal size on warm black. A dashed circle slowly closes around it and dashed lines reach in from both sides with before and after figures. The outline warms, then in one frame the word turns solid white, lines turn orange, a glow and one ring flash and die. Small lines rise.
- **How it works:** Two stacked words, 2px text-stroke and solid white, swapped hard at frame 54. Word scale 3.2 to 1 on (.16,1,.3,1) with speed blur. SVG circle r=410, dash 22 18, scale 2.8 to 1, rotates .22deg/f, then glides 6deg more and stops by 68; inner 72-tick ring keeps turning back. Flash: white 14px and orange 60px shadows; ring grows 160px. 220px/500.
- **Timing (30 fps):** 90f. Word 2-13 (11f). Circle 8-52 (44f). Side lines 28-46. Outline warms 44-53. Switch at 54 in 1f. Glow gone by 62, ring by 68. Small lines 56-73. Hold about 17f.
- **Use for:** One short benefit word on a strong beat: Faster, Safer, Done.
- **Combine with:** `before-after-slider-scrub` (Prove the before and after figures); `blur-slide` (Calm sentence after the hit)
- **Choose it instead of:** word-relay-geometry hands over three words; gradient-word-sweep fills gradually; stroke-segment-build is slower suspense.
- **Needs:** _fixtures Look, Polish, Brand; static Helvetica Neue (variable fonts show inner outlines)
- **Watch out:** Fill must be one frame; over 3f becomes a soft wipe. One short word only, about 6 letters. Weight 500, not 800. Dark ground only.

#### `paper-title-card`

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

#### `pill-chip-slot-cycle-handled`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/pill-chip-slot-cycle-handled.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/pill-chip-slot-cycle-handled.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/pill-chip-slot-cycle-handled/PillChipSlotCycleHandled.tsx) · Calm: use as it is

- **What you see:** On white, the bold line Your [chip] Handled. The dark chip holds an emoji and a word that rolls up to the next: Shots, Camera, Sound, Renders. The chip grows or shrinks for each word and pushes the side words apart or lets them close in. Faint grey words show above and below. Starts and ends still.
- **How it works:** Column in an overflow-hidden chip moves -pos*48px; pos adds three in-out cubic windows. Chip width lerps between measured word widths +74px; flex centring moves the side words. Ghost words at -38/+58px, opacity up to .13, half speed. Drawn at 480x270, scaled x4: at 1920 the chip is 192px high, side text 120px.
- **Timing (30 fps):** 150f. Changes start at 25%, 47%, 69% (about f37, 70, 103), 18f each, about 15f rest between, about 29f rest at the end.
- **Use for:** We handle ___ for you: services, agents, SaaS feature lists on a light page.
- **Combine with:** `chip-grid-single-select-blackout` (Then pick one of the features); `product-card-progressive-assemble` (Show the handled thing being built)
- **Choose it instead of:** vertical-word-roll-blur-cycle: bare word, fixed width. pill-slot-cycle: pill at the end, sentence gets finished. Choose this when the changing word sits in the middle.
- **Needs:** _fixtures/Motion (DesignStage); system emoji; measured word widths
- **Watch out:** Measure after the font loads or the chip width is wrong. Side words need flex:none. Word lengths within 2x. Replace emoji with own icons.

#### `pill-slot-cycle`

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

#### `text-column-converge`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/text-column-converge.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/text-column-converge.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/text-column-converge/TextColumnConverge.tsx) · Calm: use as it is

- **What you see:** On near black, small monospace text: NEW is fixed on the left, feature names swap by hard cut on the right. After the product name appears, both sides slide together once and lock into one phrase in the centre. A soft glow and a small italic line appear below. Ends still.
- **How it works:** NEW pinned by its left edge at x 618, the other word by its right edge at 1302. One in-out cubic slide to positions computed from the mono advance (.6em + 3px). NEW brightens from grey. Horizontal speed blur max 4px. One bright frame per swap. 42px mono.
- **Timing (30 fps):** 180f. Black 0-8. Words hold 16/12/9/8/7/8/10/12f. Last word at 90, waits 10f, slides 100-136. Small line at 154 in 4f. Still about 22f.
- **Use for:** Recap or version reveal: NEW x many features, then the product name.
- **Combine with:** `logo-shrink-wordmark-lockup` (Phrase first, then the final logo); `ui-strip-away-outro` (Clear the interface, then this reveal)
- **Choose it instead of:** word-relay-filmstrip pairs words with pictures; pill-slot-cycle is friendlier. Use this when two halves becoming one phrase is the point.
- **Needs:** _fixtures Polish; a monospace font
- **Watch out:** No gradual closing before the end. Margins equal within 2px. Proportional fonts break the join. Slide under 24f snaps, over 50f drags.

#### `title-demote-to-label`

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

#### `split-text-stagger`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-assembly-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/split-text-stagger.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-assembly-moves/SplitTextStagger.tsx) · card `type-assembly-moves` · Calm: use as it is

- **What you see:** On a light page the letters of FRAME MOTION. rise one after another out of an invisible line, go slightly too high and drop back into place. An indigo line grows below from left to right. Then everything stays still.
- **How it works:** Each letter in an overflow-hidden box. Inner span translateY 115% to -10% (ease-out cubic), then to 0 (ease-out quad). Vertical blur by speed, max 10. Line width 0 to 100% on (.16,1,.3,1), 3px. 136px/700.
- **Timing (30 fps):** 130f. Empty 0-12. Letter i at 12+2i, 14f up plus 6f back; last settles at 56. Line 12-42. Still 74f.
- **Use for:** General title entrance: short headlines, section names, app launch text.
- **Combine with:** `blur-slide` (Subtitle in blur after the letters land); `marker-underline-title` (Another way to accent the next title)
- **Choose it instead of:** blur-slide is softer and per word; letter-drop-physics is playful; drift-assembly is more dramatic. This is the neutral letter version.
- **Needs:** _fixtures Fixtures, Polish
- **Watch out:** For a premium look drop the 10% overshoot. Leave head room in the box or the overshoot is cut; letters with tails need room below.

#### `drift-assembly`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/type-assembly-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/drift-assembly.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/type-assembly-moves/LetterformDriftAssembly.tsx) · card `type-assembly-moves` · Adapt: tone it down first

- **What you see:** On a light page the letters of Shotcraft float in from different directions, blurred, turned and a little too large, and settle one by one. Each darkens and thickens for a moment when it locks. The word swells slightly, relaxes and stays still above a faint shadow.
- **How it works:** One value p per letter (ease-out cubic) drives offset 260-360px in a seeded direction, rotation up to 24deg, scale 1.22 to 1, blur 8 to 0, opacity .35 to 1. All letters are visible, faint and scattered, from f0. Lock pulse: colour to black, stroke 0-3-0px. Word scale 1 to 1.04 to 1. Soft ground shadow fades in. 148px/700.
- **Timing (30 fps):** 150f. Letters 3f apart, 45f each; last of nine locks at 69. Pulse 8f. Ground shadow 63-93. Word swell 80-104. Still 46f.
- **Use for:** Brand name appearance at the start of a film; title sequence mood.
- **Combine with:** `paper-title-card` (Then say what the brand does); `letterspace-materialize` (Quieter alternative for the same moment)
- **Choose it instead of:** split-text-stagger is cleaner and faster; fracture does it with picture tiles; letterspace-materialize draws letters in place.
- **Needs:** _fixtures Fixtures, Polish, Brand
- **Watch out:** All properties share one p or letters arrive still blurred. No camera move at the same time. Calmer: shorter distance, no rotation.

#### `text-on-path`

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

#### `letter-drop-physics`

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

#### `font-weight-pump`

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

#### `karaoke-fill-sync`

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

#### `error-retype`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/typewriter-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/error-retype.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/typewriter-moves/TypewriterErrorRetype.tsx) · card `typewriter-moves` · Calm: use as it is

- **What you see:** Under a small line Introducing video-shotcraft, a cursor types just a slideshow, stops and blinks twice, deletes a slideshow, keeps just and types your cinematic crew faster. A soft marker colour runs behind the last words. The cursor blinks and disappears. Then stillness.
- **How it works:** Text is cut by frame, no easing. Fixed 60px slot per character at 100px monospace, left edge fixed. Cursor solid while typing or deleting, 4f on/off while hesitating. Highlight grows from the left on (.16,1,.3,1).
- **Timing (30 fps):** 160f. Type 2f per letter (f2-32), pause 16f, delete 1.5f per letter f48-63, short gap, retype 1.5f per letter f68-95. Highlight f96-110. Cursor blinks once more and is gone from f110. Still 50f.
- **Use for:** Not this, but that messages: the old way against your product.
- **Combine with:** `type-and-filter` (Typing continues in the real product); `blur-slide` (Follow with a calm statement)
- **Choose it instead of:** document-typewriter-reveal writes a full page; glass-pill-dictation-typing shows voice input. Choose this for one slogan that changes its mind.
- **Needs:** _fixtures (Polish, Brand, Fixtures); a monospace font
- **Watch out:** The three speeds must differ clearly or it looks like a bug. Fixed letter slots or the line jitters. Once per film.

#### `vertical-word-roll-blur-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/vertical-word-roll-blur-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/vertical-word-roll-blur-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/vertical-word-roll-blur-cycle/VerticalWordRollBlurCycle.tsx) · Calm: use as it is

- **What you see:** The bold words Crafted for stay still on pale grey while the last word rolls upward like a drum: Launches, Demos, Promos, Every Shot. Rows above and below are grey and blurred. A word turns indigo as it reaches the centre. At the end the whole line fades out.
- **How it works:** Reel translateY by p rows (44px) in a 3-row mask with soft edges. Curve = .7 outQuint + .3 outBack. By distance d: vertical-only SVG blur 3d, max 5, plus up to 4 from roll speed; opacity 1-.65d; scaleY down to .86; accent colour only when d<.42. Drawn at 480x270, multiply px by 4 for 1920. 30px/800.
- **Timing (30 fps):** 150f. Changes start at 16%, 36%, 56% (about f24, 54, 83), about 16f each, 13f rest. Last word holds from about f100. Fade out 90-98.5% (about f134-147).
- **Use for:** Built for ___ lines: audiences, use cases, on a clean light page.
- **Combine with:** `picker-carousel-feature-cycle` (Same wheel, with product pictures); `blur-slide` (Short proof line after the last word)
- **Choose it instead of:** pill-chip-slot-cycle-handled changes width in a dark chip; pill-slot-cycle ends the sentence. Choose this for a bare word on a soft wheel.
- **Needs:** _fixtures/Motion (DesignStage, E, seg), Polish (Backdrop, FONT, Grain)
- **Watch out:** Mask width is fixed: refit it for the longest word. The time windows must not overlap or the wheel skips.

#### `word-relay-filmstrip`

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

#### `word-relay-geometry`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/typography/word-relay-geometry.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/word-relay-geometry.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/typography/word-relay-geometry/WordRelayGeometry.tsx) · Adapt: tone it down first

- **What you see:** On a graphite stage three big words take turns. Faster has a spinning dashed circle with a comet arc. Tighter has three circles that draw themselves, then move closer and lock. Stronger has only a metal shine before it turns pure white with a light under it.
- **How it works:** Outline first, then a white fill wipes in with a soft mask. Enter scale 1.06, blur 10px; leave to .86, blur 12px. Dashed circle r=400 grows from .4 and brakes; comet 7.5deg/f. Three circles r=218, spacing 340 to 300, with small lights where they cross. Sheen is a moving gradient. Camera 1 to 1.025.
- **Timing (30 fps):** 180f. Words 2-62, 56-122, 116-180. In 14f, out 10f. Fill 18f from 10f after the word enters. Circles at 58, 64, 70, 22f each; close 92-106; crossing lights about f100. Sheen 124-148, white 146-158, hold 22f.
- **Use for:** Three-benefit statements: faster, better, stronger, in a dark brand film.
- **Combine with:** `blur-slide` (Calm sentence explaining the three words); `sheen-sweep` (Repeat the final shine on the product)
- **Choose it instead of:** outline-word-fill is one word with a hard switch; do not use both. pill-slot-cycle lists more items with less drama.
- **Needs:** _fixtures; static Helvetica Neue
- **Watch out:** Special light only on the last word. Under 3f overlap reads as a cut, over 12f words fight. Geometry must be dimmer than the type.

### UI Entrance (22 styles)

#### `avatar-bracket-carousel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/avatar-bracket-carousel.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/avatar-bracket-carousel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/avatar-bracket-carousel/AvatarBracketCarousel.tsx) · Calm: use as it is

- **What you see:** Dark frame. 'Your' and 'agent' appear with a violet four-corner bracket between them. A round icon sits in the bracket, a small role pill below. Three times the icon queue moves up one step: the new icon grows and sharpens, the old one shrinks, dims and blurs above. Director, Editor, Animator, Sound. Holds on Sound.
- **How it works:** Drawn at 480x270 and scaled x4. One continuous position: sum of 3 springs (E.spring, bounce 0.25). For each avatar d=|k-pos|: scale max(.5,1-.38d), opacity 1-.62d, blur min(3,2.4d)px, y (k-pos)*76px, plus a small speed stretch. Labels fade faster (1-2.2d). Bracket corners close in 14px at the start and pulse 7% on each switch (sine). The sentence never moves.
- **Timing (30 fps):** 156f. Bracket locks at 3-17% of the shot. Switches at 24%, 46%, 68%, 34f apart, each 22f, so about 12f still. Words enter over 13% with 10px rise and 2px blur. Holds from about 82% to the end.
- **Use for:** One sentence that lists several roles, presets, integrations or audiences without a bullet list.
- **Combine with:** `card-stack` (follow the roles with the set of things they make); `blur-slide` (same soft focus for the next line)
- **Choose it instead of:** pill-slot-cycle and picker-carousel-feature-cycle also swap content in one place. Choose this one when the swapped item is a face or icon inside a sentence.
- **Needs:** _fixtures/Motion, _fixtures/Polish. Inline SVG icons and bracket paths.
- **Watch out:** All px values are in the 480x270 layout: multiply by 4 for 1920. A fifth avatar needs a fourth entry in SWITCHES that ends before 86%, or it never enters the bracket. Position and bracket pulse both read that list.

#### `bezier-source-converge-merge`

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

#### `card-stack`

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

#### `carousel-3d`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/carousel-3d.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/carousel-3d.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/carousel-3d/Carousel3D.tsx) · Adapt: tone it down first

- **What you see:** Dark green-black stage, a ring of upright cards; the front card has a lime outline and its name sits below. The ring turns, the next card lights up and the caption rolls to its name. 8 cards, one full turn, and the last frame matches the first so it loops.
- **How it works:** Each card: rotateY(i*45deg) translateZ(700px, +44 at the front). Parent rotates by -spin. Front and back faces hold the same content with backface hidden, so nothing is mirrored. Perspective 2200, ring rotateX -9deg, camera fixed. Highlight is computed from angle within 26 degrees. Floor reflection is a scaleY(-1) copy.
- **Timing (30 fps):** 168f, one turn. Half constant rotation, half stepped: 8 steps of 21f, each 8f rest and 13f smooth move. Caption rolls on the same step. No entrance or exit; seamless loop.
- **Use for:** Portfolio, template gallery or integration list as a looping hero or background.
- **Combine with:** `card-stack` (open with a pile, then show the ring); `spotlight-hero-card` (stop on one card and focus it)
- **Choose it instead of:** page-waterfall-wall shows endless volume with no focus; picker-carousel-feature-cycle is a flat list. Use this when each item needs a turn at the front.
- **Needs:** _fixtures/Polish, Look, Brand. CSS 3D, no three.js.
- **Watch out:** Never put opacity or filter on the preserve-3d parent: the ring goes flat. Keep turns and steps whole numbers or the loop jumps. More than 12 cards needs a larger radius.

#### `cloner-depth-echo`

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

#### `deck-deal-flyin`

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

#### `doc-park-left-pill-deal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/doc-park-left-pill-deal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/doc-park-left-pill-deal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/doc-park-left-pill-deal/DocParkLeftPillDeal.tsx) · Calm: use as it is

- **What you see:** A white document on a light stage scrolls slowly, then slides left until it is partly out of frame. Only about a third stays visible, and three outlined pills arrive on the right one at a time, each with a highlighted source line, a thin connector and a caption that darkens word by word. The pills stay as a list.
- **How it works:** Document: translateX 0 to -55%, scale 1 to .92, origin left centre, inner text scrolls at constant speed. Each pill has two clocks: opacity fast (outQuad), position slower with outBack (y 14 to 0, scale .94 to 1). Marker highlight and connector line draw in the document. Each caption is cleared before the next pill.
- **Timing (30 fps):** 174f. Document moves at 6-24% inOutCubic. Pills at 26%, 48%, 70% (38f apart): opacity 6f, movement 11f. Connector draws 7-19f after its pill, highlight 10-23f after, caption from 9f after. Caption and connector clear before the next pill.
- **Use for:** Voice-over led findings: document analysis, recommendations, review notes with the source still visible.
- **Combine with:** `marker-underline-title` (same marker language for the closing line); `list-reveal` (turn the findings into a product list)
- **Choose it instead of:** list-reveal shows a menu without a source. scanline-annotate-focus marks things inside the page. Use this when conclusions must visibly come from a document.
- **Needs:** _fixtures/Motion, Polish.
- **Watch out:** Pixel values are on a 480x270 stage, so multiply by 4 at 1080p. Pill position and document exposure belong together. Four pills do not fit in this length. Do not loop the scroll with a modulo: it jumps.

#### `draw-svg-trace`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/draw-svg-trace.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/draw-svg-trace.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/draw-svg-trace/DrawSvgTrace.tsx) · Calm: use as it is

- **What you see:** Warm paper stage, small crop marks at four corners; a black ink line with a pen tip runs clockwise and closes a large rounded rectangle, then a white card fills it and its header appears. Bars grow, text comes in, and a red marker line underlines the key number.
- **How it works:** SVG rect with pathLength 1, dash offset 1 to 0. Pen tip is three short thicker dashes on the same path plus a dot. On closing, the stroke goes black and swells 6 to 11px, then fades as the card's hairline takes over. Content rises 14px with 6px blur. Bars grow from the base. The underline is a second path drawn the same way.
- **Timing (30 fps):** 132f. Crop marks from f0, 2f stagger, 12f each. Trace f10-50 ease in-out cubic. Flash f50-52, back by 58. Outline fades 56-66. Content from f52, 3f stagger, 12f each; bars 1.5f stagger. Underline f74-92 ease-out. Hold 40f with .9% push.
- **Use for:** Names one card, chart or headline as the subject, with a designed or hand-made feel.
- **Combine with:** `marker-underline-title` (carry the marker stroke into the next title); `contact-shadow-lift` (once drawn, the card can lift off the page)
- **Choose it instead of:** wireframe-draw-on draws a whole interface as blueprint; this draws one object. Do not use both drawing styles in one film.
- **Needs:** _fixtures/Polish, Look, Brand. SVG rect must match the card's size and corner radius.
- **Watch out:** If the drawn corner radius differs from the card's, the handover jumps. Under 28f it does not read as drawing, over 60f it looks like loading. No content before the loop closes.

#### `contact-shadow-lift`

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

#### `integration-hub-map`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/integration-hub-map.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/integration-hub-map.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/integration-hub-map/IntegrationHubMap.tsx) · Loud: only on request

- **What you see:** A white document page fills a dark violet frame, sits still about half a second, then starts turning in 3D like a door. It flips 180 degrees with a brief edge flash and shows a new hub page; five app icons pop in together, then five coloured light tubes connect together and pulses run to the hub.
- **How it works:** Two-sided card, rotateY 0 to 180deg, perspective 1500, backface hidden. CSS zoom 2.05 to 1 on bezier(.55,0,.18,1) keeps text sharp. Edge bloom peaks at f21. Icons scale .72 to 1, rise 22px, bezier(.34,1.5,.64,1). SVG tubes grow by dash length and reach the hub together, each with a small ripple. Pulses: bright dashes, 4.6px per frame, 74px apart.
- **Timing (30 fps):** 150f. Camera zoom f0-96, one curve. Flip f14-49 ease-out cubic, bloom f19-27, icons all at f52 for 13f, tubes all at f62 for 9f, pulses from f71 to the end.
- **Use for:** Integration or ecosystem section: an old page turns into a connected hub.
- **Combine with:** `bezier-source-converge-merge` (light, calm version of the same message); `glow-orb-ambient` (quiet dark backdrop before or after it)
- **Choose it instead of:** bezier-source-converge-merge absorbs the sources into a logo; this leaves every app connected.
- **Needs:** _fixtures/Polish, Brand. Inline app icons and SVG tube paths.
- **Watch out:** Straight horizontal or vertical SVG lines have an empty box, so gradients and filters vanish: use userSpaceOnUse gradients. Icons together, then lines together; one by one was rejected.

#### `list-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/list-reveal.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/list-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/list-reveal/ListReveal.tsx) · Calm: use as it is

- **What you see:** Dark stage; a white 'Home' row grows and sharpens into place at left, then darker rows 'Shots' and 'Renders' appear below it one at a time while the list creeps upward. Six rows arrive in total, and a large headline rises on the right once the list is half built.
- **How it works:** Two separate layers. The list moves at constant speed, +48 to -48px. Each row: scale .82 to 1, y 44 to 0, blur 8 to 0, curve bezier(.3,1.18,.5,1) for 1.5% overshoot; opacity finishes at 45% of the move. Icon follows 2f later, shortcut 4f later and slides 14px. Only the active row is white, with one sheen sweep.
- **Timing (30 fps):** 120f. Rows start at f2 + 10f each, 24f per row, so 2-3 overlap; last row settled at f76. Sheen f22-48. Small line f40, headline f46-75, sub line f66-84. Then 36f of hold with drift.
- **Use for:** Navigation, settings or feature menu entrance; low-energy bed under a voice-over.
- **Combine with:** `doc-park-left-pill-deal` (same calm pace for findings after a menu); `blur-slide` (matching soft-focus headline)
- **Choose it instead of:** list-stack-press adds weight and a counter; row-embed drops rows into a page. Choose this for the quietest list entrance.
- **Needs:** _fixtures/Polish, Look (Sheen, Stage, TextReveal, Dust).
- **Watch out:** The list ends 48px above centre, not at 0: plan the next cut or ease it back. Over 8 rows, shorten the stagger. Keep the drift far slower than the row movement.

#### `list-stack-press`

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

#### `neon-frame-forerun`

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

#### `neon-frame-orbit-drop`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/neon-frame-orbit-drop.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/neon-frame-orbit-drop.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/neon-frame-orbit-drop/NeonFrameForerunOrbit.tsx) · Loud: only on request

- **What you see:** Black stage with faint neon rectangles; a violet-orange frame is traced around a page standing at an angle, and the page goes from dark grey to light with its text hovering on soft shadows. The view swings from the left side to the right while every part drops and lands on the same frame, then all is still.
- **How it works:** One orbit value drives rotateY +38 to -26deg and moves the perspective origin 30% to 64%, perspective 1500. All parts share one landing time (.52 of the drop) and one fall window (.3). Height is faked with 2D offsets and a blurred black silhouette that tightens with the fall. Fall curve bezier(.5,.05,.6,1).
- **Timing (30 fps):** 140f. Frame f0-14, page lights f8-30, orbit f0-128 on bezier(.42,.05,.32,1). All parts start falling about f34 and touch down together about f66. Frame dims f96-130, background dims f100-136.
- **Use for:** One grand entrance of a single screen in a dark neon film.
- **Combine with:** `glow-orb-ambient` (quiet dark opening before the frame); `theme-sweep-toggle` (bring the page back to a light look)
- **Choose it instead of:** neon-frame-forerun: steadier view, parts land in order. graze-face-tour: camera passes and parts land one after another. Use this when the whole page must arrive at once.
- **Needs:** _fixtures/Polish, Brand. CSS 3D approximation, no three.js.
- **Watch out:** Any stagger makes it read as a tour. Centre the fall inside the camera swing. It is not a true orbit, so extreme angles flatten the glow.

#### `page-waterfall-wall`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/page-waterfall-wall.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/page-waterfall-wall.mp4) · [code 1](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/page-waterfall-wall/PageWaterfallWall.tsx) · [code 2](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/page-waterfall-wall/VerticalTicker.tsx) · Calm: use as it is

- **What you see:** A dark, backward-leaning wall of white page cards in three columns, fading out at top and bottom. The middle column moves down while the outer two move up. This continues without an end while the view pushes in slowly. No entrance or exit of its own.
- **How it works:** Wall: perspective(1000px) rotateX(20deg), three 420px columns, gap 26. Each column holds its items twice and moves translateY 0 to -50% (or the reverse) by a modulo of time, so it loops without a seam. Middle column runs the other way. Outer CSS zoom 1.2, grown by a linear 1 to 1.06 push, keeps text sharp. Gradient fades hide the edges.
- **Timing (30 fps):** 150f used. Column loops of 12, 9 and 14 seconds, linear. The push is linear over the whole composition and does not loop; only the wall does.
- **Use for:** Shows breadth: many templates, pages or customers. Good behind a headline or in a montage.
- **Combine with:** `bento-light-up` (light a wall first, then let content flow); `spotlight-hero-card` (stop the flow on one card)
- **Choose it instead of:** deck-deal-flyin fills a grid once; carousel-3d presents items one at a time. Use this when nobody needs to read a single item.
- **Needs:** _fixtures/Polish; local VerticalTicker.tsx; page card screenshots via staticFile.
- **Watch out:** Equal speeds look like one picture. Use margin-bottom, not flex gap, or the loop jumps by half a gap. Each column must be taller than the view, with no repeated image across columns.

#### `product-card-progressive-assemble`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/product-card-progressive-assemble.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/product-card-progressive-assemble.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/product-card-progressive-assemble/ProductCardProgressiveAssemble.tsx) · Calm: use as it is

- **What you see:** A white card full of grey placeholder bars. A blue AUTOFILL frame jumps to the image area and the picture appears, then to the title, the tags and the price, each filling as it arrives. The $449 price is struck out and a blue 'Free' springs in, copy gets marker highlights, colour chips pop and the button fills.
- **How it works:** One focus frame interpolates position and size between field boxes. Large fields rise 10-26px and unblur from 6px; small ones spring from scale .4 (damping 13, stiffness 260). Skeleton bars fade as fields land. Old price scales to .46, greys and is struck; the new price, here the word Free, springs 1.18 to 1 (damping 14, stiffness 240). Card creeps 1 to 1.035.
- **Timing (30 fps):** 172f. Card enters 14f. Frame arrives f8, 20, 30, 42, 76, 96, 114, 6f per jump; fields land 2f later over 14f, 3f apart within a group. Price change f62-68, tag f69, highlights f86 and f90 (6f each), button f116-128. Hold 40f.
- **Use for:** AI autofill, product listings, structured extraction, price change or offer.
- **Combine with:** `cloner-depth-echo` (multiply the finished card into many); `contact-shadow-lift` (lift the finished card as the choice)
- **Choose it instead of:** assemble-then-type-flyin throws parts in from all sides. Use this when the card should look filled in by a system.
- **Needs:** _fixtures/Polish, Look (springAt), Brand.
- **Watch out:** Field boxes are fixed coordinates: new copy needs new boxes or the frame misses. Leave about 18f to read the old price before striking it. Equal gaps feel mechanical.

#### `radial-wave`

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

#### `research-card-stack-scroll`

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

#### `row-embed`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/row-embed.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/row-embed.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/row-embed/RowEmbed.tsx) · Calm: use as it is

- **What you see:** A light project page with an empty table. As the view moves slowly down, a table row appears in the air, tilted back and slightly large, then falls into its slot and flattens; the next row follows. Five rows land, faster and faster, each with a brief thin accent line at its lower edge.
- **How it works:** Row = crop of the real page screenshot. transform: perspective(900px) translateY(-120*air) rotateX(16deg*air) scale(1.06 to .995), then back to 1. Curve bezier(.5,0,.8,.75) keeps speed at impact; vertical blur up to 3.2px. A page-coloured patch with a dashed slot hides the row until landing. A 2px accent seam opens from the centre. Camera cy 500 to 740, zoom 1.12 to 1.25.
- **Timing (30 fps):** 68f. Rows start f12,22,31,39,46, 12f fall each, last lands f58. Bounce 4f. Seam opens in 5f, gone by 8f after landing. Patch disappears in 2f. Camera moves through the whole shot.
- **Use for:** Detail pages and tables filling with data while the camera moves past.
- **Combine with:** `list-stack-press` (list first, then the detail page fills); `cursor-flyover` (then guide the eye through the filled page)
- **Choose it instead of:** list-reveal grows rows in place; list-stack-press brings cards from below. Use this when rows must look built into an existing page.
- **Needs:** _fixtures/PageCam2D, Polish; _textures/live-layout.json; full page screenshot.
- **Watch out:** Without a patch in the exact page colour the row in the screenshot shows early as a double. Keep the seam on the bottom edge and inside rounded corners.

#### `value-stagger-gradient`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/value-stagger-gradient.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/value-stagger-gradient.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/value-stagger-gradient/ValueStaggerGradient.tsx) · Adapt: tone it down first

- **What you see:** On a dark stage sixteen glowing bars rise from left to right, tall and blue at the start, short and violet at the end; the first ones travel and blur more. A line of code names the setting. The code line changes, then a pulse starts at the middle bars and spreads to both ends, weaker as it goes. The row then holds still.
- **How it works:** The index sets the value as well as the delay: height 92 to 32px, hue 200 to 320, travel 46 to 14px, blur 8 to 2px across 16 bars, one progress per bar. Second beat: distance from centre sets delay (*.13) and pulse size (42% in the middle, 6% at the ends), a sine on height and brightness. Drawn at 480x270, multiply px by 4.
- **Timing (30 fps):** 150f. Bars start at 6% of the shot, 3f apart, 33f each, outCubic, done at 58%. Code line swaps at 52%. Pulse 56-74% at the centre, 69-87% at the ends. About 20f still at the end.
- **Use for:** Data, audio or analytics mood shots; a bar-chart style entrance.
- **Combine with:** `radial-wave` (the same centre-out wave on a grid); `voice-waveform-live` (bars become a live voice signal)
- **Choose it instead of:** radial-wave lights a dot grid; voice-waveform-live is a voice signal; axis-rescale-shock is a chart event. This is a decorative ramp of bars.
- **Needs:** _fixtures/Motion, Polish.
- **Watch out:** Replace the on-screen code caption in real films. More bars or longer stagger runs into the pulse at 56%: move it later. Bar positions are set by hand for 16.

#### `bento-light-up`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/ui-entrance/wall-reveal-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bento-light-up.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/ui-entrance/wall-reveal-moves/BentoLightUp.tsx) · card `wall-reveal-moves` · Calm: use as it is

- **What you see:** A dark wall of six cards, two rows with mixed widths, waits almost unlit under a headline. An amber streak runs round the first card's border and its content brightens and lifts slightly; then the next card, at an even beat, until all six are lit. The view pushes in slightly and stops.
- **How it works:** Unlit card: opacity .18, y 20px. Border: SVG rect with normalised path length; a bright comet about 22% long leads and leaves a 1.5px line. Content pops with bezier(.3,1.4,.5,1). Border then fades to 40%. Whole wall scales 1 to 1.04, bezier(.33,0,.2,1).
- **Timing (30 fps):** 150f. Hold 20f, then one card every 12f (f20 to f80). Border 8f ease-out; content starts 6f after it, 8f long. Border fades from +12f to +26f. Push f96-121, then about 29f still.
- **Use for:** Calm, formal feature overview on a dark brand film; all features in one place.
- **Combine with:** `spotlight-hero-card` (after all are lit, focus on one); `list-reveal` (same dark tone for the detail list)
- **Choose it instead of:** deck-deal-flyin pours cards in; wireframe-draw-on draws the interface. This one keeps everything in place and only turns it on.
- **Needs:** _fixtures/Fixtures (Card), Brand, Polish.
- **Watch out:** Start the border before the content, or the card just flashes on. Needs a dark ground: 18% opacity on light looks broken. Do not add sliding entrances. Use once per film.

#### `wireframe-draw-on`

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

### Camera (13 styles)

#### `basic-3d-scene`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/basic-3d-scene.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/basic-3d-scene.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/basic-3d-scene/Basic3DScene.tsx) · Calm: use as it is

- **What you see:** A dark card says Frame. with a big faint 01. The camera swings away with motion blur and lines up with a second card, Craft., then rolls to a third, Ship. Titles rise from a mask on arrival. Finally it pulls back to show all three cards hanging at different angles, with the serif line Craft the shot. below.
- **How it works:** Cards have fixed 3D poses; the camera applies the inverse pose: scale(1/s) rotateZ rotateY rotateX translate3d, all negated. Poses: ry -38 card 2, rz 90 card 3, overview s 2.7. Perspective 2600, cards 1240x700. Flights add a 30% sine pull-back (not the last one) and time-sampled motion blur (.5f shutter, up to 8 copies). Unfocused cards blur 7px, fade to .22; 70 dust motes.
- **Timing (30 fps):** 225f. Flights f36-64, 96-128, 158-190 on bezier(.62,0,.16,1). Stops of 30 to 36f with a 1.5% creep. Titles start 8f before arrival. Overview copy fades from f176, text from f184; last push f196-225.
- **Use for:** Three chapters, steps or benefits, then a summary frame that shows them as one system.
- **Combine with:** `title-demote-to-label` (chapter title becomes the next scene label); `blur-slide` (calm closing line on the overview)
- **Choose it instead of:** terminal-3d flies between typing windows with a sideways look; cursor-flyover stays on one flat page. Choose this for title cards with an overview ending.
- **Needs:** _fixtures Polish, Look, Brand (serif font for the last line)
- **Watch out:** Camera transforms must be the exact inverse in reverse order, or cards land crooked. Draw cards at native size so text stays sharp.

#### `crash-zoom-punch`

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

#### `cursor-flyover`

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

#### `multiplane`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/depth-layer-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/multiplane.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/depth-layer-moves/MultiplaneReal.tsx) · card `depth-layer-moves` · Calm: use as it is

- **What you see:** On warm sand, a row of white cards sits between a pale blurred page behind and big blurred pills in front. The title "Your page, in depth." rises word by word while the layers slide left at different speeds. The row stops, and one card lifts and gets an outline and a small label.
- **How it works:** One drive value moves the layers at different speeds: background x.35 (blur 5px, opacity .75), cards x.7 and sharp, front pills x1.4 (blur 7px, opacity .92, SpeedBlur max 10). The title does not move. Cards 440px wide, 500px apart; cards travel 1020px so card 4 stops at x 960, then lifts 14px and scales to 1.035.
- **Timing (30 fps):** 165f. Drive f6-136 on bezier(.45,0,.18,1), then 4px drift. Small heading f4, title f8, subtitle f26. Hero lift f122-144 on out, ring and tag f128-144 on snappy.
- **Use for:** Calm depth for screenshots or integrations; ends on one chosen feature.
- **Combine with:** `spotlight-hero-card` (keeps attention on the landed card); `blur-slide` (matching soft headline)
- **Choose it instead of:** steep-tilt-glide moves along a steep 3D page; carousel-3d is the ring version. This stays flat and is the calmest way to add depth.
- **Needs:** _textures/live-layout.json and page screenshots; _fixtures Polish, Look, Brand
- **Watch out:** All layers must use the same drive value or they slip. Keep front pieces few and away from the text.

#### `graze-face-tour`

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

#### `tilt-reveal`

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

#### `overhead-tabletop-drop`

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

#### `exploded-view`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/space-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/exploded-view.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/space-camera-moves/ExplodedView.tsx) · card `space-camera-moves` · Adapt: tone it down first

- **What you see:** A light app page lies tilted in space. Its sidebar, top bar, numbers, chart and AI panel lift apart into floating layers, and thin lines lead to name labels on both sides. The layers hang while the view turns slightly, the labels go, everything drops back into one page, and the title "Built in layers." rises at the top left.
- **How it works:** Five UI layers rise in z to 150, 270, 400, 520 and 640px, spring damping 15, stiffness 120. Camera: rotateX 54 to 50, rotateZ -34 to -22, scale .56 to .47 while tall, times a 4% push; perspective 2400. Each layer has a thickness slab and a shadow on the base. A project() helper uses the same matrix to anchor numbered labels.
- **Timing (30 fps):** 170f. Dip f18, explode from f24, 5f apart; orbit f30-104; labels f52-94, gone by f120; reassemble from f108 in reverse, 3f apart, 14f each, closed at f134 with an 8px thud; sheen f138-162; camera right f132-162, title from f140.
- **Use for:** Explaining what a product is made of, or its feature layers.
- **Combine with:** `sheen-sweep` (one light pass once the page is whole); `tilt-reveal` (page stands up before or after)
- **Choose it instead of:** diagram-cascade explains with a diagram; bullet-time-freeze-orbit keeps the UI whole. Choose this to separate a UI into parts.
- **Needs:** _fixtures Look, Polish, Brand; UI layers built separately
- **Watch out:** A flat screenshot cannot be exploded: cut each layer separately. The page goes blank around f19-25 because the 6px dip pushes the layers below the opaque base plate: lower the base too, or keep the dip under 2px.

#### `drone-dive-landing`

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

#### `steep-tilt-glide`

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

#### `bullet-time-freeze-orbit`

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

#### `pull-back-isolation`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/camera/tension-camera-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/pull-back-isolation.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/camera/tension-camera-moves/PullBackIsolation.tsx) · card `tension-camera-moves` · Calm: use as it is

- **What you see:** A white card with 99.9% and a green uptime bar fills a light frame; the camera eases back and more cards appear all round. The other cards then go dark by distance and the background turns dark, leaving the glowing card alone.
- **How it works:** Camera container scale 2.2 to .62. It is laid out at 2.2x with CSS zoom and only scaled down, so the close-up stays sharp. Eight sibling cards, ranked by distance, nearest first: each fades to 0 with brightness down to .3, blur up to 5px and scale .97. The background darkens and a rim glow grows on the hero card.
- **Timing (30 fps):** 150f. Pull-back f0-110 on ease-out cubic; siblings start at f30, 8f apart, 16f each, last gone at f102; background f60-110 and glow f60-100 on in-out quad; still for the last 40f.
- **Use for:** Making one metric, plan or promise stand alone.
- **Combine with:** `spotlight-hero-card` (another way to keep one card lit); `grain-dissolve` (dark field leads into the logo)
- **Choose it instead of:** crane-rise-reveal opens up to show more; this opens up and then removes everything else.
- **Needs:** _fixtures Fixtures (Card), Polish
- **Watch out:** The hero shrinks to .62, so its number must be large. If all cards fade together the distance effect is lost.

#### `terminal-3d`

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

### Data Visualization (9 styles)

#### `before-after-slider-scrub`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/before-after-slider-scrub.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/before-after-slider-scrub.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/before-after-slider-scrub/BeforeAfterSliderScrub.tsx) · Calm: use as it is

- **What you see:** A dashboard is dull and grey except a strip at left. A round handle whips right, revealing the crisp colour version with blurred speed, eases back a little, pauses, then slowly slides left and stops with After on the left and Before on the right.
- **How it works:** Two identical layouts stacked; the clean layer is clipped at the bar x. Bar goes 8% to 6.5% to 76% to 70% to 40%. The before layer has blur 1.6px, saturate 0.18, contrast 0.72. Handle stretches with speed.
- **Timing (30 fps):** 150f. Pull back f10-14, whip f14-26 ease-out, settle to f38, pause to f56, slow scrub f56-104 smooth, still 46f.
- **Use for:** Before and after for AI enhancement, redesign or cleanup.
- **Combine with:** `sheen-sweep` (polish the final version); `needle-sweep-selftest` (then show measured gains)
- **Choose it instead of:** theme-sweep-toggle changes the theme across the whole screen; this compares two states with a visible handle.
- **Needs:** Fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Both versions need the same layout and framing. Bar and clip edge must share one value. Use a believable before, not an ugly fake.

#### `oscilloscope-stream`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/oscilloscope-stream.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/OscilloscopeStreamV2.tsx) · card `chart-live-moves` · Calm: use as it is

- **What you see:** A dark blue monitor shows a glowing line streaming left from a bright "now" point while large fps numbers change. The line spikes red, the readouts flash red and a BURST 2,453 tag sticks to the peak. The stream brakes, LIVE becomes PAUSED, and the camera eases in.
- **How it works:** A pure function gives the wave; the sample window moves 8px per frame past a fixed write point at 86% width. A gaussian pulse (2.2x) makes the spike. Out-cubic brake over speed x frames / 3 px, so speed never jumps. Big number updates every 3f. Event colour #ff6b5b; a Burst tag pops at the peak and flows left.
- **Timing (30 fps):** 165f. Grid opens 0-16, stream from f0, spike written f46-68 with peak near f57, tag about f60, brake f104-118, camera push 1 to 1.025 from f114 to the end while the chart stays still.
- **Use for:** Monitoring, analytics, trading or infrastructure that is live.
- **Combine with:** `needle-sweep-selftest` (system check before live data); `scanline-annotate-focus` (explain the peak)
- **Choose it instead of:** axis-rescale-shock is about growth too big for the chart; this is about live data and one event.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Use real labels and units. Only one spike. Avoid random() so frames stay repeatable.
- **Recipe, code and clip disagree:** Card asks for true stillness after the brake, but the p99 readout keeps changing by about 2ms: the code adds a sine of the frame number that never stops.

#### `unit-dot-swarm-regroup`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/unit-dot-swarm-regroup.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/UnitDotSwarmRegroupV2.tsx) · card `chart-live-moves` · Calm: use as it is

- **What you see:** Dots burst out under "Every dot is 40 renders". They gather into three coloured, labelled circles, fall into three bar columns, then stream together to spell a large blue 12,847 with a legend below. It holds.
- **How it works:** 320 dots, radius 10, keep their identity through three layouts: sunflower spiral (12.6*sqrt k), columns 8 wide, and points sampled along digit strokes in a double row. Spring damping 13, stiffness 150, mass 0.8, fitted to 24f. Fast dots stretch into capsules (speed x .45, at most 20px). All dots turn cobalt in the final number.
- **Timing (30 fps):** 192f. Dots pop in over the first 10f from the centre out. Moves start f24, f62, f100; each 24f, with stagger up to 8, 10 and 13f. Legend from f120, 4f apart. Slow push to 1.02 from f120. Hold to end.
- **Use for:** User numbers or yearly totals where each dot stands for people or items.
- **Combine with:** `hit-counter` (alternative number payoff); `axis-rescale-shock` (next growth beat)
- **Choose it instead of:** hit-counter only counts; this shows what the number is made of.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Precompute digit points so all dots are used. Too few or tiny dots cannot spell the number. Cap the stretch.
- **Recipe, code and clip disagree:** The code header says the final digits keep the three group colours; the code recolours every dot cobalt as it lands.

#### `axis-rescale-shock`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/axis-rescale-shock.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/AxisRescaleShockV2.tsx) · card `chart-live-moves` · Adapt: tone it down first

- **What you see:** A black line climbs across a chart titled "Monthly renders". The last value is so high that a terracotta line shoots out through the top of the chart and across the total in the corner. After a beat the axis changes to a larger scale, the old line flattens, the new point fits, a "340k" label pops beside it and the total counts from 493k to 833k. It holds.
- **How it works:** Line shoots 226px above the ceiling on bezier(.7,0,.36,1.06). The ceiling line cracks at the crossing, shards fly, the chart shakes 10px. After a hang, one range value goes 100 to 400 on (.16,1,.3,1), so the old line flattens and the peak falls into place. Old ticks slide down, new ones slide in, blur up to 3px, 2f apart.
- **Timing (30 fps):** 168f. Draw f14-56, warning colour f50-60, burst f62-76 (breaks the ceiling about f69), hang f76-94, rescale f94-108, marker f106, label f110, total counts up f108-128, then hold.
- **Use for:** Growth too big for the chart.
- **Combine with:** `hit-counter` (count the new total)
- **Choose it instead of:** oscilloscope-stream is live data; this is one record jump.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Use once only, with real labels. Keep the 18f hang, or the overflow is not read. Drive line, area and end point from the same range value.
- **Recipe, code and clip disagree:** Site says 220px, card and code say 226px.

#### `needle-sweep-selftest`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/gauge-readout-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/needle-sweep-selftest.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/gauge-readout-moves/NeedleSweepSelftest.tsx) · card `gauge-readout-moves` · Calm: use as it is

- **What you see:** Three dark gauges light up and their amber needles sweep to full one after another, then fall back and settle on the real values. The numbers 70, 44 and 87 appear below and the status label turns green.
- **How it works:** Needle goes 0 to 270 degrees on cubic ease-out, then a spring (stiffness 120, damping solved per gauge for 8 degrees overshoot) brings it back to its value. An amber arc follows the needle, ticks light as it passes, and 4 ghost needles show while it moves over 4 degrees per frame.
- **Timing (30 fps):** 140f. Starts f12, 16, 20; sweep 12f. Each value pops 32f after its start (f44, 48, 52). Each needle is locked to a constant 46f after its start (f58, 62, 66). Status changes from f60, then hold.
- **Use for:** Dashboard opening or system ready.
- **Combine with:** `oscilloscope-stream` (then live data)
- **Choose it instead of:** tape-scroll-fixed-pointer moves the scale, not the needle.
- **Needs:** Fixtures: Polish, Brand
- **Watch out:** No drift after settling.
- **Recipe, code and clip disagree:** Comments say everything is still from f60 and values pop as the needle settles; the last needle locks at f66, and values pop 14f before the lock.

#### `tape-scroll-fixed-pointer`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/gauge-readout-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/tape-scroll-fixed-pointer.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/gauge-readout-moves/TapeScrollFixedPointer.tsx) · card `gauge-readout-moves` · Calm: use as it is

- **What you see:** A blue readout stays still while a tall ruler scrolls behind it. It crawls from 60k to 122k and stops short of a line marked OLD LIMIT, pulls back slightly, then sprints with blur to about 430k. It swings a little and stops at 420k beside NEW LIMIT, and the word "tripled." rises under the title.
- **How it works:** Pointer window stays fixed at centre; the tape moves 5px per unit behind it, tick every 10, number every 50. One value function drives tape and readout. Vertical SpeedBlur (.12, max 12). Sprint 117 to 444 on bezier(.55,0,.25,1), then spring stiffness 140, damping about 11.7, dips to 416 and settles at 420. Old limit line splits and fades.
- **Timing (30 fps):** 150f. Crawl 60 to 122 f10-48, stop f48-56, old limit breaks f52-66, pull back f56-61, sprint f61-83, spring f83-110, then locked. Result word f98, chip f108, recap f114.
- **Use for:** One metric making a huge jump.
- **Combine with:** `hit-counter` (final number payoff)
- **Choose it instead of:** needle-sweep-selftest suits several dials; this suits one number.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Needs motion blur at speed and a still ending. Fade the tape numbers before they slide behind the window. Lock the value to a constant after the spring.
- **Recipe, code and clip disagree:** Site says 45px/f and card says peak about 100px/f; the code's sprint curve works out to about 210px/f at its peak.

#### `changelog-scroll-brake`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/scroll-brake-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/changelog-scroll-brake.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/scroll-brake-moves/ChangelogScrollBrake.tsx) · card `scroll-brake-moves` · Calm: use as it is

- **What you see:** A white changelog list rests, then shoots upward into vertical blur under a fixed title. It brakes, one row lifts with an outline and a tag, and the other rows fade. It holds.
- **How it works:** 34 rows of mixed height (72, 94, 116px, gap 20) move by translateY, about 2890px, on bezier(.45,0,.06,1). Vertical blur follows speed x0.32, max 30, so it clears at the stop. Target row 28 stops at centre, then scales to 1.03 with a deeper shadow, 2px accent outline and NEW badge; others fade to 0.38. Fixed header, soft mask top and bottom.
- **Timing (30 fps):** 150f. Still f0-14, scroll f14-64 (50f), short pause, lift and dimming f68-82, then still to f150.
- **Use for:** Release history landing on today.
- **Combine with:** `timeline-travel` (alternative history shot)
- **Choose it instead of:** brake-reticle-lock adds brackets and overshoot.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Stop the target at the exact centre. Drive blur from the real speed, not hand-set keys. Mix row heights, or the fast part has no rhythm. Do not fade other rows to 0.
- **Recipe, code and clip disagree:** The card says the list moves about 2400px; the row sizes in the code give about 2890px.

#### `brake-reticle-lock`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/scroll-brake-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/brake-reticle-lock.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/scroll-brake-moves/BrakeReticleLock.tsx) · card `scroll-brake-moves` · Adapt: tone it down first

- **What you see:** A white changelog list waits, then scrolls faster and faster into vertical blur. It stops, corner brackets close round one row, a black "Just shipped" label pops out on the right and the other rows fade.
- **How it works:** List speeds up with sin-in, then out-cubic brakes 30px past the stop and returns. Vertical SpeedBlur = speed x .15, max 32. On the brake frame four L brackets (46px, 6px thick) fly in from +-620, +-320px with Easing.back(2.4) and stop 10px outside the row. Row gets accent outline and deeper shadow; others fade to .38. Label scales .6 to 1, back(2.6).
- **Timing (30 fps):** 150f. Still to f12, speed up f12-50, brake f50-59, return f59-63. Brackets f59-68, highlight f59-65, other rows dim f61-73, label f63-71, then still for about 77f.
- **Use for:** Stronger highlight of one entry.
- **Combine with:** `reticle-lock-on` (same bracket language)
- **Choose it instead of:** changelog-scroll-brake is calmer.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Brackets must start on the brake frame. Place them from the moving row position, so they follow the 4f return.

#### `timeline-travel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/timeline-travel.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/timeline-travel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/timeline-travel/TimelineTravel.tsx) · Calm: use as it is

- **What you see:** Under the fixed title "Shipping every month", a card stands up on a thin timeline, with a faint giant month name behind it. The view speeds sideways with blur past more release cards while the month changes from Jul to Oct. It brakes on a larger last card marked "Today" and rests.
- **How it works:** Only the world layer moves: translateX over 4200px, 1400px between stops, with sideways speed blur .16, max 9. Cards stand up from the axis by scaleY, origin bottom, spring damping 11, stiffness 160, mass .9. Large month words behind move at .35 speed and cross-fade. The end zooms to 1.28 around the last stop, ease-out cubic.
- **Timing (30 fps):** 160f. Travel f12-104 in three ease-in-out parts (slow to 26, fast to 93, last push to 104). Cards start 6f before the camera reaches each stop: f6, 48, 63, 98, 26f each. Zoom 104-114. Still from f124.
- **Use for:** Company or version history.
- **Combine with:** `changelog-scroll-brake` (vertical alternative)
- **Choose it instead of:** changelog-scroll-brake is a vertical list.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Keep the minor ticks (4 between stops), or speed cannot be felt. Hold at least 30f at the end. Easing applies to each part separately, so the camera nearly stops at f26 and f93.
- **Recipe, code and clip disagree:** Code comment says fully still from f114; the last card's spring starts f98 and runs to f124.

### Interaction (13 styles)

#### `autolayout-gap-dial`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/autolayout-gap-dial.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/autolayout-gap-dial.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/autolayout-gap-dial/AutolayoutGapDial.tsx) · Calm: use as it is

- **What you see:** On a dark stage a row of five nav blocks appears inside a selection box, under a huge "12 px" readout and ruler. The gap dips to 6, then the blocks slide apart to 104 while the numbers count up in gold. It holds, snaps back past the start, and settles at 12 in white.
- **How it works:** One gap value drives block x, measure lines, badges, ruler and readout. Gap 12 to 6 to 104 by ramp, back by spring damping 9, stiffness 80, mass 1.1, with overshoot scaled 0.45 so the gap never goes negative. Readout rounds to steps of 2 and turns gold with speed. Horizontal motion blur follows each block speed. Camera pushes 2.5%.
- **Timing (30 fps):** 150f. Dip f22-32, widen f32-66 (swift ease), hold to f86, spring back, settled about f118, then hold. Blocks enter 2f apart.
- **Use for:** Design tool or no-code feature: change one number and the layout obeys.
- **Combine with:** `segmented-thumb-hero` (another control close-up); `panel-to-canvas` (then place content on the board)
- **Choose it instead of:** before-after-slider-scrub compares two states; this shows one value moving a layout live.
- **Needs:** Fixtures: Polish, Look
- **Watch out:** Number and positions must come from the same value in the same frame. Change only one parameter per shot. Small gap changes are invisible, so go at least 4 to 5 times.

#### `panel-to-canvas`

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

#### `diagram-cascade`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/canvas-materialize-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/diagram-cascade.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/canvas-materialize-moves/DiagramCascadeBuild.tsx) · card `canvas-materialize-moves` · Calm: use as it is

- **What you see:** On a dark purple stage a prompt bar types "Map the data model for Shotcraft" and lights up. A glowing dot drips down and a Project card opens; lines with bright heads run to two children, then four grandchildren, as the camera pulls back. The bar ends with "7 tables, 6 links".
- **How it works:** SVG elbow paths start 10f ahead of each node with a glowing comet dot at the tip. A dotted line drips from the prompt bar to the root first. Nodes scale .7 to 1 from the top edge on a spring (damping 14, stiffness 190). Camera scale 1.3 to 1.0. The finished tree breathes 1 to 1.03 to 1.
- **Timing (30 fps):** 180f. Typing f8-46, submit f50, camera out f52-124 smooth, drip f56, root f64, levels 22f apart, siblings 5f apart, lines 16f ease-out, last node f123, breathe f145-173.
- **Use for:** AI product turning one sentence into a diagram, schema or plan.
- **Combine with:** `glass-pill-dictation-typing` (prompt entry before the tree); `integration-hub-map` (follow with connected tools)
- **Choose it instead of:** panel-to-canvas moves existing items; integration-hub-map shows a finished network. Use this for structure being generated.
- **Needs:** Fixtures: Polish, Look
- **Watch out:** Lines must lead the nodes. Scale from the top port, not the centre. Breathe from the tree centre, or the whole screen seems to zoom.

#### `chip-grid-single-select-blackout`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/chip-grid-single-select-blackout.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/chip-grid-single-select-blackout.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/chip-grid-single-select-blackout/ChipGridSingleSelectBlackout.tsx) · Calm: use as it is

- **What you see:** "How would you like to pay?" rises above five white pills. A cursor clicks Annual billing: it turns black with a tick while the others fade but stay put. They vanish, the black pill moves to top centre, $42.00 is struck out, $34.44 rises and a blue Save 18% pill pops in.
- **How it works:** One-frame grey press overlay, then a 5f linear change from white to a #1d2438 to #0b1020 gradient while a tick grows in. Bounce is 1 + sin(p*pi)*0.04. Other chips drop to 18% opacity with transform none. Chosen chip moves to centre y 330 and scale 0.88 using fixed chip widths.
- **Timing (30 fps):** 165f. Chips from f8, 3f apart, 16f each. Press f56, black f57-62, bounce and fade f57-66, collapse f101 for 18f, old price f108, new price f116-136, strike f118-126, saving f128-142, hold from f142.
- **Use for:** Pricing, plan or option choice showing what the choice gives you.
- **Combine with:** `segmented-thumb-hero` (a second choice control); `hit-counter` (extend the price payoff)
- **Choose it instead of:** picker-carousel-feature-cycle scrolls through options; segmented-thumb-hero is a two-way switch. This picks one of several.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Never let unselected chips reflow. Update the fixed width table when text changes. Keep the grey flash to one frame.
- **Recipe, code and clip disagree:** The comment says everything is still from 134f; the saving badge runs until 142f.

#### `cast-ensemble`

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

#### `glass-pill-dictation-typing`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/glass-pill-dictation-typing.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glass-pill-dictation-typing.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/glass-pill-dictation-typing/GlassPillDictationTyping.tsx) · Calm: use as it is

- **What you see:** A blurred glass bar lands over a warm orange glow and a caret types "Cut a launch film for my app". The glow fades as the sentence finishes, the caret disappears, and it holds.
- **How it works:** Fixed 1240x132 pill, scale 1.25 to 1 on snappy, blur 6 to 0, backdrop blur 26px with saturate 1.3. Warm gradient inside the glass, faint left to strong right. One value g (1 to 0) fades the inner light, the glow behind, the floor glow and the voice button from solid to outline.
- **Timing (30 fps):** 100f. Opaque in 2f, land 20f, blur clears in 14f, caret in f2-4, type f8-64 at 2f per letter, glow fades f10-72 on smooth, caret out f66-74, then hold.
- **Use for:** AI or voice prompt box entrance.
- **Combine with:** `diagram-cascade` (prompt produces a result)
- **Choose it instead of:** voice-waveform-live shows recording; this is a quiet input.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Keep width fixed and put the glow behind the glass.

#### `hashtag-to-pill-materialize`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/hashtag-to-pill-materialize.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/hashtag-to-pill-materialize.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/hashtag-to-pill-materialize/HashtagToPillMaterialize.tsx) · Calm: use as it is

- **What you see:** On white, "#shots" types beside a steady red cursor. It instantly becomes a wide grey pill with a clapperboard icon, holds, then shrinks and slides left. Another instant cut reveals a cream note page titled "My favorite shots" with the pill in place, now green.
- **How it works:** Two one-frame hard cuts around one move. Text stays 132px across the first cut; an icon replaces the #. Pill 740x236 settles 1.03 to 1 in 3f, then translate and scale to 0.554 share bezier(0.5,0,0.25,1). transformOrigin is 0 0. The pill's 10px lift shadow drops to 0 as it lands. SpeedBlur (max 7) during the slide.
- **Timing (30 fps):** 120f. Typing from f8 at 4-6f per letter. Cut to pill f48, move f66-80, cut to page f83, then still.
- **Use for:** Tags, labels or categories in notes and organising apps.
- **Combine with:** `type-and-filter` (search by the new tag); `document-typewriter-reveal` (continue writing the page)
- **Choose it instead of:** input-morph-assemble is the smoother morph family; choose this for crisp hard cuts.
- **Needs:** Fixtures: Polish; Futura or similar font
- **Watch out:** Do not soften the cuts into fades. Keep transform origin at 0 0 or the pill lands off target. Do not blink the cursor.

#### `picker-carousel-feature-cycle`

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

#### `segmented-thumb-hero`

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

#### `theme-sweep-toggle`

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

#### `palette-theme-ripple`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/theme-switch-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/palette-theme-ripple.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/theme-switch-moves/PaletteThemeRipple.tsx) · card `theme-switch-moves` · Calm: use as it is

- **What you see:** A colourful light gallery app blurs and darkens as a white command palette opens. "dark" is typed and the first row turns red. The panel closes, and from its centre a circle of dark theme spreads until the whole app is dark. Nothing in the layout moves.
- **How it works:** Command panel drops on a spring (17/190). On enter it collapses like an old TV: scaleY to .012, then scaleX to .008, then a white dot holds 5f. The dark page sits on top, clipped by circle() growing 6 to 1260px on bezier(.2,.55,.3,1), and settles 1.035 to 1. A 3px bright ring follows the edge, a fainter one 4f later. Same layout in both themes.
- **Timing (30 fps):** 156f. Panel f12, typing f24-37 at uneven gaps, enter f46, line f48-52, dot f52-56, held to f61, ripple f61-95, dark glow f95-112, then hold with 1.2% push.
- **Use for:** Command menu changing the theme.
- **Combine with:** `type-and-filter` (more keyboard control)
- **Choose it instead of:** theme-sweep-toggle uses a straight edge.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Ripple centre, panel centre and dot must be one point (960,452). Fade the panel content in the first 3f of the squash. The largest radius must reach the far corner.

#### `type-and-filter`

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

#### `voice-waveform-live`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/interaction/voice-waveform-live.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/voice-waveform-live.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/interaction/voice-waveform-live/VoiceWaveformLive.tsx) · Calm: use as it is

- **What you see:** A cream recording capsule appears under "Describe your next shot...". Spoken words appear one by one in orange and turn dark while small bars scroll from the right and flatten in the pause. At the end the text shrinks into an orange sent bubble and the button becomes a tick.
- **How it works:** 64 bars, gap 5px. Bar i reads the signal at f-(63-i)*1.6, so history flows left. Height = talk envelope x syllable noise x sin^.8 centre weight x jitter, max 150px, floor 6px dots. Words rise .22em from 10px blur, accent colour then ink. Submit: button 1 to .82 to 1, bars collapse to .06, text scales to .72 into a bubble. Seeded noise only.
- **Timing (30 fps):** 172f. Entry 14f. Speech f15-57 and f80-124, silent between; envelope rise 5f, fall 7f. Each word 8f. Submit f126: button 9f, collapse 12f ease-in, bubble f128-150, Sent line and idle capsule from f140. Hold about 18f.
- **Use for:** Voice assistant or dictation.
- **Combine with:** `glass-pill-dictation-typing` (quiet prompt variant)
- **Choose it instead of:** glass-pill-dictation-typing has no live waveform.
- **Needs:** _fixtures Polish, Look, Brand; mic, arrow and tick are inline SVG
- **Watch out:** The wave is synthetic and word times are typed by hand: with a real voice, match both to its audio. The pause must truly fall to dots. Under 40 bars looks like an equaliser. Never use Math.random.

### Transitions (19 styles)

#### `bottom-push-stack-wipe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/bottom-push-stack-wipe.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/bottom-push-stack-wipe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/bottom-push-stack-wipe/BottomPushStackWipe.tsx) · Adapt: tone it down first

- **What you see:** A near-black title page is shoved up and out by a full-screen cobalt page rising from the bottom edge. Its headline rises line by line and a chat card plays. An orange page, then a lime page, push up the same way, each with its own headline and UI card. It ends holding on the lime page with three steps ticked.
- **How it works:** Four full-frame layers share one value: y=(1-own push)*1080 - next push*1080, so old and new move at the same speed. Ease bezier(0.12,0.9,0.2,1). The stack gets vertical blur from speed (0.1, max 22). The new top edge has a 56px contact shadow and a 2px light edge. Message pops with a spring (damping 18, stiffness 200), ticks with 14/240.
- **Timing (30 fps):** 170f. Pushes start at 22, 66, 110, each 26f but about 95% done after 12f. Headline starts 12f after the push begins; UI moments 14 to 32f after it. About 18f of rest per chapter. Last 28f hold with a 1.5% push-in.
- **Use for:** Backbone of a multi-chapter product film: one selling point and one brand colour per page.
- **Combine with:** `beat-step-list-theme-cycle` (Same colour-per-beat idea with words); `split-text-stagger` (Headline reveal inside each chapter); `logo-shrink-wordmark-lockup` (Calm brand end after the last chapter)
- **Choose it instead of:** blinds-slice and mask-wipe replace a page that stands still; here both pages physically move. barn-door-split suits one old-to-new swap. Use this for 2 to 4 repeated chapters.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Any speed difference makes the pages slide through each other: drive both from one value. Keep content animation out of the fast part of the push. Same direction all film; more than 4 pushes tires.

#### `card-flip-reveal`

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

#### `card-flock-tumble`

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

#### `circle-match-iris`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/circle-match-iris.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/circle-match-iris.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/circle-match-iris/CircleMatchIris.tsx) · Calm: use as it is

- **What you see:** A leaderboard dims except one row, whose lime avatar circle pulses twice with ripples. The avatar hollows out into a ring that grows and pushes a circular opening over the frame. Inside, the same circle has become a goal ring that sweeps to 87% while the number counts, with a headline on the right.
- **How it works:** One centre (540,540) drives avatar, ripples, clip-path circle and ring. Match: a stroke as wide as the disc thins from 65 to 44px while its radius goes 32 to 300, ease (0.16,1,0.3,1). Iris radius = ring edge + 10 + 2400px, bezier(0.62,0,0.32,1). Old page scales 1.03 to 1.22 and dims to 0.45. Sweep to 87% is strokeDasharray, bezier(0.4,0,0.12,1).
- **Timing (30 fps):** 165f. Rows 0-18, dimming 14-32, pulses at 18 and 30, squeeze to 0.9 at 40-47, disc to ring 47-75, iris fills 54-84, sweep and count 60-118, headline 76-104, hold 118-165.
- **Use for:** From a person or product icon to its own data: avatar to goal ring, app icon to usage chart.
- **Combine with:** `scan-bracket-sweep` (Pick out the row before the circle opens); `needle-sweep-selftest` (Continue with more round gauges); `hit-counter` (Hand over to a big total)
- **Choose it instead of:** mask-wipe opens a rectangular card into its detail page; this needs a circle on both sides. letterform-zoom goes through a letter. Use this when the shape itself carries the story.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Both circles must be concentric; more than 10px off is obvious, so share one set of constants. The anchor must be a true circle, not a rounded square.

#### `gradient-transition`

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

#### `line-carry-transition`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/line-carry-transition.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/line-carry-transition.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/line-carry-transition/LineCarryTransition.tsx) · Calm: use as it is

- **What you see:** A render card fills its black progress bar to 100% and gets a tick. The line runs out of the card with a terracotta dot at its tip and the camera travels sideways with it. It turns three corners, closes a rectangle, and a flat poster grows inside, beside a rising title.
- **How it works:** One SVG path (length 4944) grows by dash offset. The world is 3840px wide and moves by translateX. During the pan drawn length = 1144 + camera x, so the tip stays at screen x 1480. 8px line, square corners. World gets horizontal speed blur (0.28, max 16); line and tip stay sharp. Tick: spring damping 14 stiffness 220.
- **Timing (30 fps):** 190f. Bar 4-40 (ease-out), 6f pause, run out 46-56, pan 1920px in 56-112 (0.65,0,0.35,1), frame closes 112-136, dot fades 136-142, poster 136-166, title from 100, hold 166-190.
- **Use for:** Signature link between two scenes: progress bar to picture frame, underline to chart axis.
- **Combine with:** `draw-svg-trace` (Same line look for icons before or after); `marker-underline-title` (The underline can be the line that departs); `bezier-source-converge-merge` (Continue with lines that join up)
- **Choose it instead of:** whip-pan also moves sideways but hides the change in blur; here nothing is cut and one line leads. draw-svg-trace only draws an element.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Line growth and camera must run at the same speed or the tip leaves the frame. Start from a real element. Fill the frame only after it closes. Once per film.

#### `mosaic-reframe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/mosaic-reframe.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/mosaic-reframe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/mosaic-reframe/MosaicReframe.tsx) · Calm: use as it is

- **What you see:** Twelve warm photos rise into a neat grid. A pill switch slides from Grid to Mosaic and the photos glide into a layout with one large picture and a caption. It slides to Cascade and they fan out as tilted white-bordered prints down a diagonal, leaving room for a headline.
- **How it works:** Each tile interpolates centre, width, height and rotation separately, not one scale. Move ease bezier(0.75,0,0.15,1); size trails 2f, rotation 4f with bezier(0.45,0,0.3,1.22). In flight a sine lifts the tile: scale +3.5%, bigger shadow. Cascade rotates -15deg plus 3deg per tile. z-order flips only when nothing overlaps.
- **Timing (30 fps):** 214f. Rise 0-28, hold, switch at 52 (12f), tiles start 4f later: 26f each, 10f total stagger, to 92 (size 94). Hold to 128, second switch, 30f each with 14f stagger, to 176 (rotation 180). Headline from 158, subline done at 190, hold to 214.
- **Use for:** Shows flexible layouts: portfolio, gallery, templates, photo products. Same content, many views.
- **Combine with:** `autolayout-gap-dial` (Another layout control that drives content); `bento-light-up` (Highlight tiles once the mosaic rests); `drift-assembly` (Bring the pieces in before the grid)
- **Choose it instead of:** autolayout-gap-dial only changes spacing. page-waterfall-wall shows a wall of pages. card-stack keeps one pile. Pick this when the layout change itself is the message.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx; photos are drawn as SVG in code
- **Watch out:** Do not swap width/height for a scale: corners and pictures distort. Use object-fit cover for real photos. Change stacking order only while tiles do not overlap.

#### `barn-door-split`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/page-turn-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/barn-door-split.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/page-turn-transitions/BarnDoorSplit.tsx) · card `page-turn-transitions` · Adapt: tone it down first

- **What you see:** A cold grey page for version 3 gets a hairline of light down its middle. The crack opens, light spills through, and the page splits into two halves that slide off left and right. The new black and orange page for version 4 settles into place and its numbers roll to better values.
- **How it works:** Two 960px overflow-hidden halves hold the same old page; the right one is offset -960px. translateX: 16px gap (ease-in), then 1000px each with bezier(0.42,0,0.8,0.25) and speed blur (0.09, max 22). Inner edges carry a 10px lit strip and a 620px screen-blended glow. New page scales 1.08 to 1 with (0.16,1,0.3,1) under a fading beam.
- **Timing (30 fps):** 150f. Hairline 20-30, crack 30-40, doors leave 40-64, new page settles 42-78, light fades by 76, subtitle words from 64, stats appear from 66 (4f apart) and count 72-110. Push-in of 1.8% runs 78-150.
- **Use for:** Old gives way to new: a redesign, a version launch, before to after at chapter level.
- **Combine with:** `hit-counter` (Continue the improved number); `before-after-slider-scrub` (Then compare both versions in detail); `spotlight-hero-card` (Focus one thing on the new page)
- **Choose it instead of:** versus-slam brings two halves together; this takes them apart. blinds-slice uses 12 strips. mask-wipe enters one card. Choose this for a single ceremonial old-to-new swap.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** The halves must join invisibly while closed; watch odd widths in real screenshots. Same layout on both pages or replacement is not understood. At most twice per film.

#### `ink-bleed-reveal`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/print-texture-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/ink-bleed-reveal.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/print-texture-transitions/InkBleedReveal.tsx) · card `print-texture-transitions` · Adapt: tone it down first

- **What you see:** A cream book-like page with a serif title sits still. A small drop of dark ink lands left of centre and spreads with ragged, feathery edges, eating the page. Behind the dark rim a clean dashboard appears sharp, fills the frame and stays completely still.
- **How it works:** SVG mask circle at 800,420 passes through feTurbulence (0.02, 3 octaves, seed 7) and feDisplacementMap 60 to 160. Radius 0 to 1450, Easing.out(quad), wobbling 8%. Outer ink leads by 20-42px (opacity .42, blur 3.2), dense ink by about half that (.86, blur 1), plus a halo 110px further (.12, blur 34). Next page sits in a foreignObject, scale 1.035 to 1 from the drop point.
- **Timing (30 fps):** 130f. Still 0-14, drop lands 14-22, ink spreads 20-98, wobble fades out 78-98, mask removed at 100, fully still 100-130.
- **Use for:** Editorial, craft or heritage brands; paper to product; a slow chapter change with a handmade feel.
- **Combine with:** `paper-title-card` (Paper title page to be eaten by ink); `brand-ink-open` (Shares the ink language at the start); `document-typewriter-reveal` (Fits the same paper world)
- **Choose it instead of:** light-leak-burn is the warm film version of a material change. circle-match-iris is a clean circle with a meaning. grain-dissolve breaks up text, not a scene.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Fixtures.tsx (FakeDashboard)
- **Watch out:** Remove the mask once full: turbulence shimmers and the end never becomes still. Keep the seed fixed. Avoid faces or logos in the old scene; they break up like a fault.

#### `flash-cut`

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

#### `whip-pan`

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

#### `mask-wipe`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/shot-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/mask-wipe.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/shot-transitions/PortalWipeV2.tsx) · card `shot-transitions` · Calm: use as it is

- **What you see:** A light workspace shows six project cards. One blue card lifts while its neighbours fade slightly, then grows until it is the whole screen. Its cover becomes a deep blue world: a glass forecast panel whose curve draws itself and two floating number cards. Everything comes to rest.
- **How it works:** An overflow-hidden window mixes position, size and radius from the card to 1920x1080 with bezier(0.7,0,0.3,1). The world inside scales 0.42 to 1 on the same t. The card face fades by 1-3.6t. Two depth layers spread by 0.08 and 0.3 with Easing.out(cubic). Before that the card lifts 10px and scales 1.03; others dim to 0.82.
- **Timing (30 fps):** 140f. Hold 0-14, card lifts 14-26, window grows 26-66 (40f), chart draws 34-66, layers settle by 74, still 74-140.
- **Use for:** "Open this feature": from an overview grid into the detail page of one card.
- **Combine with:** `cursor-flyover` (Cursor selects the card first); `bento-light-up` (Overview grid that lights the card); `pull-back-isolation` (Return from detail to overview)
- **Choose it instead of:** letterform-zoom enters through a letter; circle-match-iris through a circle. panel-to-canvas turns a panel into the page. Use this when the card is a true preview of the next scene.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Window and inner scene must share one progress value. The card face must fade early, or huge stretched text shows. Only two depth layers, and a full stop at the end.

#### `glitch-displace`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/transition/tear-streak-transitions.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glitch-displace.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/transition/tear-streak-transitions/GlitchDisplace.tsx) · card `tear-streak-transitions` · Loud: only on request

- **What you see:** A dark release console climbs from 90 to 99 percent. Thin strips twitch, then the page tears into horizontal strips that jump sideways with coloured ghosts and scan lines. In the middle of it the page changes from blue to teal and reads "Shotcraft is live." The strips snap back and a bright wave runs over the row of tiles.
- **How it works:** 16 uneven strips each show the full page, shifted up to 70px by a sine hash of strip and frame (power 0.6, fixed energy per strip, some still). Ghosts are teal and blue single-colour copies at +/-12px, screen blended. Two random scan lines per frame. Cut frame: brightness 1.28 then 1.12 and a 1.6% zoom kick. All tear layers unmount at the end.
- **Timing (30 fps):** 135f. State A 0-44, warning twitch of two strips 30-31, tear 44-60: rises in 3f, page swaps at 54, fades out linearly by 60. Count 58-88, figures 64-94, green wave 60-104, then hold to 135.
- **Use for:** A sudden system change: outage, switch, going live. Only for tech or gaming tone.
- **Combine with:** `glitch-cycle` (Same fault language on type); `terminal-3d` (Console scene before the jump); `hit-counter` (Number payoff after going live)
- **Choose it instead of:** glitch-cycle glitches words, not the page. flash-cut hides a cut quietly. fracture breaks things into pieces; this keeps every strip whole.
- **Needs:** fixtures: demos/_fixtures/Polish.tsx, Look.tsx, Brand.tsx
- **Watch out:** Hide the swap inside the strongest frame. Remove every strip and filter afterwards, not just opacity 0. Use strips, not blocks. On light pages the ghosts need multiply instead of screen.

#### `invisible-cut`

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

#### `versus-slam`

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

#### `light-leak-burn`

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

#### `letterform-zoom`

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

#### `white-flash-logo-simplify-cut`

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

#### `blinds-slice`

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

### Rhythm (8 styles)

#### `paparazzi-flash`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/beat-cut-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/paparazzi-flash.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/beat-cut-moves/PaparazziFlash.tsx) · card `beat-cut-moves` · Loud: only on request

- **What you see:** An award card on a dark logo wall, seen through a camera viewfinder, while small flashes twinkle. Focus brackets close, a white flash fires and the picture cuts closer; twice more until only 'Take 1' fills the frame. It then rests, and a small SAVED mark appears.
- **How it works:** Pushing live scene (1.04 to 1.1), then hard cuts between three frozen crops using CSS zoom 1.0, 1.6, 2.8. White layer .95 to 0, 2px seeded shake while it fades, new view settles from scale 1.03 and 16px above. Stills are slightly desaturated with more contrast. Focus brackets shrink from 1.3x to the next target and turn gold 3f before the flash.
- **Timing (30 fps):** 140f. Live 30f, flashes at 30, 52, 70. White and shake 4f, settle 6f, exposure 7f. Brackets start 8-9f before each flash, close in 6f. Final hold 70f, push 1 to 1.015 from f76; SAVED label f84.
- **Use for:** Awards, a key number, a big claim.
- **Combine with:** `sheen-sweep` (quiet light after the flashes); `title-demote-to-label` (number becomes a label)
- **Choose it instead of:** flash-cut is one flash between two scenes; jump-cut-punch-in has the same three steps without flashes.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Needs shutter sounds on the cuts. Once per film. Flash fade over 6f loses the shutter feel. Flashing light can harm sensitive viewers.

#### `beat-step-list-theme-cycle`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/beat-step-list-theme-cycle.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/beat-step-list-theme-cycle.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/beat-step-list-theme-cycle/BeatStepListThemeCycle.tsx) · Adapt: tone it down first

- **What you see:** 'Make it' stands beside a pill holding a word in a vertical list. On each beat the list jumps up one row, the pill catches the next word, and pill colour, background and typeface change: modern, playful, expressive, BOLD, yours. It rests on yellow with a small tagline.
- **How it works:** The pill stays fixed and the list moves by 176px rows. One clock drives list, colours and pill width: 1-(1-t)^3.2. Pill squash 1.14, .96, 1. The pill is a clipped copy of the list, so words change colour and font at its edge. Speed blur on the jump.
- **Timing (30 fps):** 140f. Lead-in 30f, then beats at 30, 48, 66, 84 (18f each): 6f jump, 12f still. Closing line rises word by word from f90 to about f115, then about 25f still apart from a 3% push.
- **Use for:** Themes, styles, moods or audiences of one product, cut to music.
- **Combine with:** `palette-theme-ripple` (then show the theme on real UI); `blur-slide` (calm closing line)
- **Choose it instead of:** pill-slot-cycle and vertical-word-roll-blur-cycle change only the word; here the whole scene changes with it.
- **Needs:** shared _fixtures: Polish, Look, Brand; system fonts
- **Watch out:** Beat under 12f is unreadable, jump over 10f turns into scrolling. Keep backgrounds equally dark. Leave words below the last one.

#### `comic-panel-split`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/panel-grid-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/comic-panel-split.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/panel-grid-moves/ComicPanelSplit.tsx) · card `panel-grid-moves` · Loud: only on request

- **What you see:** A camera lens stands in the dark, then slanted cuts split the frame into three comic panels, each a different framing of the same lens, with small caption boxes. After a beat the last panel sweeps across the frame and becomes a poster with a two-line title.
- **How it works:** Panels are clip-path shapes over one SVG lens with three camera transforms. Slanted seams (12 degrees) are a paper core with ink edges, 18px, drawn downward in 3f. Panels pop from 1.07 to 1 with a cream flash. In the freeze the lens still works: focus ring turns 26deg, aperture closes. Panel three's left edge then sweeps to fill the frame, with speed blur.
- **Timing (30 fps):** 156f. Full view 20f, one cut every 4f (20, 24, 28), pop 5f, captions 7f later, hold f35-64, sweep f64-80 including 2f pull back, title from f82, poster hold about 50f.
- **Use for:** Several angles of one physical product, playful brands.
- **Combine with:** `exploded-view` (then look inside the product); `paper-title-card` (printed look continues)
- **Choose it instead of:** quad-split-parallel-scenes shows four different events; mosaic-reframe rearranges tiles. Here all panels show one subject.
- **Needs:** shared _fixtures: Polish, Look, Brand; vector drawing of the product
- **Watch out:** Different content in each panel reads as a layout, not a comic. Use vector or high resolution art: zoom reaches 2.45x.

#### `quad-split-parallel-scenes`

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

#### `jump-cut-punch-in`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/rhythm-interrupt-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/jump-cut-punch-in.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/rhythm-interrupt-moves/JumpCutPunchIn.tsx) · card `rhythm-interrupt-moves` · Adapt: tone it down first

- **What you see:** A dashboard is shown whole and still. The picture jumps closer to one card, then closer again, with no movement between the steps. In the last step the card gains an outline and its neighbours are greyed. It stays there.
- **How it works:** CSS zoom (not transform, so text stays sharp) switches between 1.0, 1.6 and 2.6 around one fixed origin, the card centre (1071, 817). No tween on the jumps. Inside each step a slow .8% push by transform scale. A 2f brightness dip to .92 marks each jump. The target card's ring gets stronger at the last jump; vignette .10, .14, .18.
- **Timing (30 fps):** 135f. Jumps at f35 and f70: 35f wide, 35f medium, 65f close. Push runs through each of the first two steps, but only 16f in the last, then 49f fully still.
- **Use for:** Push attention to one number without a flashy effect.
- **Combine with:** `hit-counter` (the number then counts); `marker-underline-title` (mark what was found)
- **Choose it instead of:** crash-zoom-punch moves through the zoom; paparazzi-flash adds flashes. This one is plain cuts.
- **Needs:** shared _fixtures: Fixtures, Polish
- **Watch out:** Steps under 1.5x look like a glitch. Keep one origin: left and top must be recalculated for each zoom. Freeze the grain too, or the end is not still. Needs a tick sound or it reads as lost frames.

#### `sakuga-timing-shift`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/sakuga-timing-shift.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/sakuga-timing-shift.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/sakuga-timing-shift/SakugaTimingShift.tsx) · Loud: only on request

- **What you see:** A tilting card crosses drawing paper in jerky hand-drawn steps under the label "ON 3s". For two frames the picture flips to black with white rays, the label changes to "ON 1s", and the card dashes smoothly back to the centre and settles.
- **How it works:** Time is quantised with floor(f/3)*3 for the first part, x 140 to 1180, tilt up to 5 degrees, hop and squash per step. At the switch, two impact frames invert the page to ink with radial focus lines. Then raw frames back to centre (x 660) with Easing.out(poly(4)), 40px overshoot, stretch up to 1.3 and speed lines from speed, landing squash .92/1.07.
- **Timing (30 fps):** 150f. Steps 0-48 (about 69px each), impact frames 48-49, dash 48-68, settle to 74, landing squash 72-80, label motion stops at 108, hold about 70f with a 2% push.
- **Use for:** Animation, craft or illustration brands; proof of smoothness.
- **Combine with:** `wireframe-draw-on` (sketch first, then motion); `anime-impact` (same anime language)
- **Choose it instead of:** freeze-annotate stops time; this changes the frame rate. Only one time trick per shot.
- **Needs:** shared _fixtures: Polish, Look, Brand
- **Watch out:** Steps under 30px look like dropped frames. The switch must take one frame and needs a label or sound.

#### `freeze-annotate`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/speed-ramp-freeze.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/freeze-annotate.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/speed-ramp-freeze/FreezeAnnotateReal.tsx) · card `speed-ramp-freeze` · Adapt: tone it down first

- **What you see:** White cards slide left under a LIVE timecode. A row of project cards slides past, then stops at once like a paused video. A blue marker circles one card, an arrow and a short note appear, then the row moves on and a pin stays on the card.
- **How it works:** Output frames are remapped to source frames: slope 1, then 0, then smootherstep. Rail moves 26px per source frame with speed blur. In the freeze the target lifts 16px at scale 1.03; other cards fade to .5 and lose 90% colour. Circle is an SVG superellipse drawn by dashoffset, turbulence wobble 6. Spring stiffness/damping: brackets 260/16, pin 240/13.
- **Timing (30 fps):** 158f. Flow 0-45, freeze 45-112 (67f), resume 112-134 (one card, 22f), hold to 158. White flash 4f, circle 54-64, arrow 64-73, note from 66, ink fades and pin lands from 104 (8f).
- **Use for:** Explain or review one item in a moving list.
- **Combine with:** `list-reveal` (list first, then the note); `spotlight-hero-card` (then a closer look)
- **Choose it instead of:** brake-reticle-lock and changelog-scroll-brake brake on an item; here time stops and a hand marks it.
- **Needs:** shared _fixtures: Polish, Look, Brand; _textures/live-layout.json and card images
- **Watch out:** Freeze under 45f is too short. Without a pause signal it looks like a stall. At most twice per film.

#### `trailer-bumper`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/rhythm/trailer-grammar-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/trailer-bumper.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/rhythm/trailer-grammar-moves/TrailerBumper.tsx) · card `trailer-grammar-moves` · Adapt: tone it down first

- **What you see:** Three very quick, very different shots cut one after another: a dashboard, a project list, one card close up. The screen goes fully black for a beat, then a pale page appears with a large opening title and one line below, and it rests.
- **How it works:** Frame ranges switch views with no transition. Each shot pushes 1 to 1.04 linearly; the third is a 2.2x close-up made with CSS zoom, so text stays sharp. Title: opacity ease-out quad, 44px rise out-cubic, letter spacing .05em to -.012em. Light background fades up from black in 12f. All shots share one vignette and grain.
- **Timing (30 fps):** 140f. Cuts at 0, 9, 18; black 27-33; title 33-49, label from 35, subtitle 39-57, letter spacing done at 63; still 77f.
- **Use for:** Cold open that hooks before the film starts.
- **Combine with:** `brand-ink-open` (title handled more quietly); `crane-rise-reveal` (slow shot after the hook)
- **Choose it instead of:** white-flash-logo-simplify-cut goes through white; flash-cut joins two shots. This one uses black silence.
- **Needs:** shared _fixtures: Fixtures, Polish, Brand
- **Watch out:** Black must be empty. The three shots must look clearly different, and need the small push or they read as slides.

### Light & Emphasis (23 styles)

#### `assemble-then-type-flyin`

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

#### `aurora-bloom-bg-flip`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/aurora-bloom-bg-flip.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/aurora-bloom-bg-flip.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/aurora-bloom-bg-flip/AuroraBloomBgFlip.tsx) · Calm: use as it is

- **What you see:** A light grey frame with one short sentence. A soft purple and orange glow rises from the bottom. The first sentence blurs away, the whole background drops to near black in about a third of a second, the glow dims to an afterglow, and after an empty beat a new line blurs in, violet turning white.
- **How it works:** Four blobs (violet, magenta, orange, white edge) with blur(60px) in a 480x270 design space scaled up. Group rises translateY 32% to -6%, scale 1 to 1.25, outCubic. Flip mixes background rgb(236,236,236) to (10,10,18) with inOutQuad; group opacity to .4, scale -6%, white blob to 0. Words out: blur 0 to 8px, inQuad. Words in: outQuint, violet (124,92,255) to white.
- **Timing (30 fps):** 156f. In fractions of the clip: rise .04-.56, old words out from .40 (stagger .04, .10 each), flip .57-.64 (about 11f), new words from .70 (stagger .05, .11 each), white by .90. About .6s with no text between lines.
- **Use for:** Turning point in a brand film: before and after, old way and new way.
- **Combine with:** `glow-orb-ambient` (Continue in the dark with drifting light); `spotlight-sweep` (Reveal the product name in the dark scene)
- **Choose it instead of:** gradient-transition is a full gradient scene change. theme-sweep-toggle recolours a UI. white-flash-logo-simplify-cut goes to white. Choose this when the mood itself flips.
- **Needs:** demos/_fixtures: Motion, Polish, Brand
- **Watch out:** Keep the flip near .36s; at 1s it becomes a plain fade. Leave the text gap, do not cross-fade. Fade the white blob to 0 or grey fog stays. At 1920 wide, scale the 60px blur up 4 times. Compute colour per frame.

#### `brand-frame-snap`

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

#### `reticle-lock-on`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/fui-hud-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/reticle-lock-on.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/fui-hud-moves/ReticleLockOn.tsx) · card `fui-hud-moves` · Adapt: tone it down first

- **What you see:** A dashboard, then four L-shaped corner marks rush in from off screen, close in on one card, squeeze slightly too tight and click into place. The card brightens for a moment, the rest darkens a little and a label pops above it. Holds.
- **How it works:** One rectangle drawn as 4 corners (arm 58px, stroke 5, white under-stroke). Position flies from +1100,+620px with Easing.out(cubic) and SpeedBlur. Size multiplier 2.2 to .94 (bezier .4,0,.2,1) to 1. On lock a 6px inward bite springs back; card overlay 0 to .55 to .28, the rest darkens 10%. Label scales with Easing.out(back 1.8). Camera 1 to 1.035.
- **Timing (30 fps):** 90f. Fly 14-24f, shrink 20-40f, settle to 46f (lock), bite 5f, label 48-58f, then 32f hold. The slow camera push runs through the whole clip, so the hold is not fully still.
- **Use for:** Point the viewer at one feature or number in a busy screen without freezing the video.
- **Combine with:** `basic-3d-scene` (Establish the screen, then point at it); `crash-zoom-punch` (Zoom into what was targeted)
- **Choose it instead of:** freeze-annotate stops the picture to annotate. brake-reticle-lock is for a moving data tape. scanline-annotate-focus labels many blocks in turn. Use this for one target.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Without the overshoot to .94 there is no click feeling. Card flash and lock must share the frame. More than 2 per film looks like a military template.

#### `glow-orb-ambient`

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

#### `flyline-arc`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/glow-flyline-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/flyline-arc.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/glow-flyline-moves/FlylineArc.tsx) · card `glow-flyline-moves` · Calm: use as it is

- **What you see:** A dimmed dark dashboard. A bright dot shoots from one card to another along a curve, drawing a glowing line with a fading tail. The target card's outline pulses and a ring spreads, and a second line can carry on to the next card. Then all is still.
- **How it works:** Hand-written cubic bezier sampled in 100 segments, grown with Easing.out(cubic). Each segment's opacity falls with distance from the head (1 to .3), evening out after arrival. White 3.5px core with butt ends plus 7px and 18px indigo glow layers. Head r7, halo r40, only while growing; a small node stays at the end. Card outline pulses to 1, rests at .25. Dashboard dimmed to .65.
- **Timing (30 fps):** 140f. Line 1 f10-32, line 2 f46-68, starting where line 1 ended. Card pulses at f32 and f68: 6f up, 12f down, ring 14f. Tail evens out in 10f. All motion over by f86, last 54f still.
- **Use for:** Show data moving, an integration or two metrics being linked.
- **Combine with:** `glow-orb-ambient` (Dark mood bed beneath the lines); `integration-hub-map` (Expand from one link to many apps)
- **Choose it instead of:** orb-flyline-relay adds background lights that answer each landing. diagram-cascade builds a structure. bezier-source-converge-merge pulls many into one.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Rounded segment ends create a bead chain, so use butt. White lines vanish on light backgrounds without a dark underlay. Unmount the head on arrival.

#### `orb-flyline-relay`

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

#### `attention-bounce`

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

#### `hit-counter`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/impact-feedback.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/hit-counter.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/impact-feedback/HitCounter.tsx) · card `impact-feedback` · Loud: only on request

- **What you see:** On a blue striped background three feature cards slam down one after another. At each hit everything freezes for an instant, a yellow slanted number such as -2 h floats up, and a corner combo counter jumps larger and more tilted. The saved time ends up in each card's footer.
- **How it works:** Motion reads a remapped time t = frame minus frozen frames, so background stripes freeze too. Only the white card flash and slot glow use real frames. Cards drop from y -460px over 10f, ease-in quad, squash 7%. Counter scale 1+(1.3/1.45/1.6 -1)*exp(-t/2.4), tilt -2/-4/-6deg, size 140/166/196px. Damage text scale 1.45 to 1, rising 150px, 88/104/124px.
- **Timing (30 fps):** 176f. Hits at 30, 58, 86 in animation time (28f apart), each frozen 2f, so real hits are 30, 60, 90. Numbers stay 4f then fade in 12f. Closing line from real f104, then hold.
- **Use for:** Playful feature run where each feature saves something; games, gaming tools, youthful brands.
- **Combine with:** `versus-slam` (Fight-style opening before the combo); `score-slam` (Final total as one heavy hit)
- **Choose it instead of:** score-slam is one heavy card. anime-impact is one negative-image punch. deck-deal-flyin deals cards calmly. Choose this for three counted hits.
- **Needs:** demos/_fixtures: Polish, Look, Brand.
- **Watch out:** The 2f freeze must stop every moving layer, or it looks like dropped frames; only the flash and glow continue. Make each hit bigger than the last. Do not mix with another time-remap effect.

#### `anime-impact`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/impact-feedback.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/anime-impact.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/impact-feedback/AnimeImpact.tsx) · card `impact-feedback` · Loud: only on request

- **What you see:** A light dashboard rests while one card gains an outline. The camera pulls back a touch, then rushes at that card while everything around it blurs. For three frames the picture turns into a black negative with white spikes from the edges and red and cyan fringes. Then the card is simply there, large and calm, with its neighbours greyed. It holds.
- **How it works:** Wind-up scale to .985, then ease-in cubic to 2.25 centred on the card, with up to 12 time samples for motion blur and a sharp centre copy. Impact frames: invert(1) grayscale(1) contrast(1.45), 34 wedges and 22 needles redrawn each frame, red/cyan copies +/-8px in screen blend. Shake 6*exp(-t/2.2)px.
- **Timing (30 fps):** 120f. Outline 6-20f, wind-up 22-28f, rush 28-34f, negative on frames 34, 35, 36, normal from 37f, shake dies in about 9f, dark edges ease back until 59f, then hold.
- **Use for:** The single biggest punch in a film, for games, sports or anime-styled brands.
- **Combine with:** `crash-zoom-punch` (Same rush without the negative frames); `jump-cut-punch-in` (Fast build-up before the hit)
- **Choose it instead of:** hit-counter is a series of smaller hits. misregistration-hit is the print-style version. kanada-perspective-snap is about the entrance itself.
- **Needs:** demos/_fixtures: Fixtures (FakeDashboard, Card), Polish
- **Watch out:** Keep it to 3f; at 4f viewers see the trick. Needs a hit sound on the same frame. Once per film. Full-screen inversion is a flash risk for sensitive viewers.

#### `spotlight-sweep`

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

#### `sheen-sweep`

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

#### `radial-ripple-phone-chips`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/radial-ripple-phone-chips.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/radial-ripple-phone-chips.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/radial-ripple-phone-chips/RadialRipplePhoneChips.tsx) · Calm: use as it is

- **What you see:** A warm sand background of four large nested circles that swell and shrink out of step like water. A phone rises in the centre and its feed scrolls by itself. A white label pops out on the left, then one on the right, both then hover gently. A logo rises in the corner.
- **How it works:** Circles 2240, 1760, 1280, 840px, each scale 1 + .06*sin with 1.5 cycles and 1.7 rad phase step. Phone 430x900 rises 90px. Feed translateY 0 to -560px, linear. Labels: spring damping 13, stiffness 190, scale .8 to 1, sliding 28px outward, then +/-8px sine float that fades in.
- **Timing (30 fps):** 168f. Phone 0-26f, bezier(.16,1,.3,1). Feed scrolls 8-98% of the clip. Left label 37f, right 67f, hover starts 18f after each pop over 24f. Brand line rises from f90. No exit.
- **Use for:** Mobile app hero or social ad: the app in the middle, two benefits beside it.
- **Combine with:** `attention-bounce` (App icon first, then the app itself); `logo-shrink-wordmark-lockup` (Close on the logo)
- **Choose it instead of:** radial-wave arranges elements in rings. product-card-progressive-assemble builds a card. Use this for a simple phone hero with two callouts.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Feed is JSX placeholder content.
- **Watch out:** Out-of-step phases make the ripple; same phase is just zooming. Scroll must be linear. Real screenshots must be taller than 560px plus the screen height.

#### `misregistration-hit`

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

#### `scan-bracket-sweep`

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

#### `scanline-annotate-focus`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/scanline-annotate-focus.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/scanline-annotate-focus.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/scanline-annotate-focus/ScanlineAnnotateFocus.tsx) · Calm: use as it is

- **What you see:** A finished website in a browser window on a warm background. A blue line moves down it at steady speed. As it passes each part, blue corner marks snap in around that part and a small blue label types itself: logo, nav, headline, button, image, palette. A counter reaches 6 of 6 and says Brand read. Holds.
- **How it works:** Trigger frame is computed from each box: SCAN0 + (y+h-Y0)/(Y1-Y0)*(SCAN1-SCAN0), at least 4f apart. Corners start 76px outside and close with spring damping 15, stiffness 210; arms 40 to 26px. Focus flash fill .075. Label types about 2.2 characters per frame, width growing with the text. Camera 1 to 1.035.
- **Timing (30 fps):** 150f. Line 6-80f, linear. Triggers about 19, 23, 48, 68, 72, 77f. Flash 3f up, 12f down, label 5f after its trigger. Status flips 8f after the last one, then about 60f hold.
- **Use for:** AI that reads a website, brand kit or design; audit and analysis features.
- **Combine with:** `scanline-assemble-flyin` (Build the page first, then analyse it); `assemble-then-type-flyin` (Another way to build before analysis)
- **Choose it instead of:** scan-bracket-sweep loops over one document without findings. scanline-assemble-flyin builds the page. reticle-lock-on marks a single thing.
- **Needs:** demos/_fixtures: Polish, Look, Brand. Target boxes are measured by hand.
- **Watch out:** Re-measure boxes when the page changes. Keep the line linear. Use a separate colour for the machine marks so they never mix with the page colours.

#### `scanline-assemble-flyin`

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

#### `kanada-perspective-snap`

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

#### `score-slam`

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

#### `impact-burst-kit`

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

#### `glow-wake-sleep-panel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/spotlight-sweep-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/glow-wake-sleep-panel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/spotlight-sweep-moves/GlowWakeSleepPanel.tsx) · card `spotlight-sweep-moves` · Calm: use as it is

- **What you see:** Near black. A violet light runs along the top edge of a tilted interface panel from left to right at steady speed. The part under the light becomes visible, the logo glints as it passes, and what is behind sinks back to dark. At the end only a thin glow on the right edge remains, then black.
- **How it works:** Light x is linear -260 to W+260 in panel space and moves the clear centre of a black radial overlay (640px). Edge light = 4 stacked gradients (wide blur, mid blur, bright core, pink offset). Logo glow = gaussian of distance, sigma 230. Panel: perspective 1700, rotateY -13, rotateX 9, rotateZ -17, scale 1.05, drifting 300px, with a dimmer copy behind. Envelope 0,1,1,0.
- **Timing (30 fps):** 140f. Light 4-120f, linear. Wakes 0-16f, sleeps 100-130f. Right-edge glow peaks at 116f and fades to .25 by 132f.
- **Use for:** Teaser for a dark interface: hint at the product without fully showing it.
- **Combine with:** `corner-spotlight-reveal` (Then switch the whole screen on); `slide-spotlight-pan` (Continue the light tour on a wider panel)
- **Choose it instead of:** slide-spotlight-pan moves the panel too. corner-spotlight-reveal ends fully lit. sheen-sweep is a shine on an already visible card.
- **Needs:** demos/_fixtures: Brand. Uses 3D CSS transforms.
- **Watch out:** Movement must be linear. The light has to hug the edge; a bare spotlight without the edge line was rejected by the authors. Use 3-4 glow layers.

#### `slide-spotlight-pan`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/effects/spotlight-sweep-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/slide-spotlight-pan.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/effects/spotlight-sweep-moves/SlideSpotlightPan.tsx) · card `spotlight-sweep-moves` · Calm: use as it is

- **What you see:** Black screen. A violet light climbs the left edge of a very wide interface, turns the corner and runs along the top edge while the panel slides left, like a camera panning right. The interface is visible only around the light and purple glow leaks into its top.
- **How it works:** Panel 3000x1400, radius 60. slide = linear 180 to -1100px; light head = linear -360 to 2600 in panel space (negative = climbing 620px up the left edge). Edge lights are stacked blurs: top 30, 10, 5, 1.5px, side 28, 9, 1.5px. A purple glow also spills onto the panel. Radial reveal mask follows the head, 96% dark outside.
- **Timing (30 fps):** 132f, all moves linear with no easing. Head reaches the corner at f16. Top light fades in about f11-21, side light fades out about f16-56. The move runs to the last frame, so there is no hold.
- **Use for:** Atmospheric pass over a wide dashboard or timeline in a dark brand film.
- **Combine with:** `glow-wake-sleep-panel` (Open the light tour with a single panel); `corner-spotlight-reveal` (End by lighting the full screen)
- **Choose it instead of:** glow-wake-sleep-panel is a tilted panel that wakes and sleeps. graze-face-tour is a lit camera glide. Use this for a long flat pan.
- **Needs:** demos/_fixtures: Brand
- **Watch out:** Keep both moves linear and the light glued to the edge. The clip ends while moving, so plan a cut or add your own hold.

#### `corner-spotlight-reveal`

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

### Outro (7 styles)

#### `grain-dissolve`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/grain-dissolve.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/grain-dissolve.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/grain-dissolve/GrainDissolve.tsx) · Adapt: tone it down first

- **What you see:** On a dark stage with thin corner marks sits { video-shotcraft. Now Live }. The line breaks into boiling grain inside a selection frame with pixel corners, holds as a cloud, then condenses into the larger bold wordmark video-shotcraft, first soft and glowing, then sharp.
- **How it works:** SVG feTurbulence (frequency .9 to 1.3, 2 octaves, seed changing in steps) drives displacement of the text, 0 to 52 and back, plus two-layer bloom. The old line crossfades to the short wordmark while both are noise. 150 sand dots blow out, then get sucked back (ease-in). Hatched frame opens from the centre, one light streak, wordmark scale 1.06 to 1.
- **Timing (30 fps):** 60f, all set as % of the clip length. Break-up 13-28% (outCubic), frame closes 55-64%, condense 60-71% (inOutCubic), sharpen 68-90%, glow settles 88-100%.
- **Use for:** Turning a launch line into the logo at the end of a dark film.
- **Combine with:** `pull-back-isolation` (its black field leads into this); `sheen-sweep` (one quiet light pass on the finished logo)
- **Choose it instead of:** icon-flip-bloom and input-morph-assemble change shape; this changes through noise.
- **Needs:** _fixtures Motion, Polish, Brand; SVG filters
- **Watch out:** Keep the per-instance filter ids (useId) or two copies clash. SVG displacement is slow in Safari. A longer composition stretches every phase, so add the hold outside: the clip ends as the logo gets sharp.

#### `logo-shrink-wordmark-lockup`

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

#### `neon-triple-marquee`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/outro/neon-triple-marquee.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/neon-triple-marquee.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/outro/neon-triple-marquee/NeonTripleMarquee.tsx) · Loud: only on request

- **What you see:** On a dark brick wall seen at an angle, three rows of neon outline letters flicker on: FRAME in cyan, CRAFT in pink, SHIP in amber. The rows scroll while only one at a time is lit, taking turns. Then they switch off and the wall is dark.
- **How it works:** Three repeated text rows on a wall in perspective 1700, rotateY -17 to -9 over the whole clip. Rows scroll at constant speed (9, 11, 9 px per frame), alternating direction. Each tube has a dim glass state, a coloured stroke with three drop-shadow glows and a near-white core. Light spills on the wall; the wet floor mirrors only the bottom row.
- **Timing (30 fps):** 150f. Power-on f0-18, rows 5f apart with a 6f flicker; from f18 a 42f cycle, one row starts every 14f and stays lit 16f (2f overlap); power-off f124-142, 6f apart; dim glass hold to f150.
- **Use for:** Loud recap of three words for nightlife, music or gaming.
- **Combine with:** `trailer-bumper` (same high-energy trailer tone); `logo-shrink-wordmark-lockup` (neon ring continues into the logo)
- **Choose it instead of:** neon-frame-forerun is about a neon frame, not text; word-relay-geometry shows three words calmly. Choose this only for a real neon look.
- **Needs:** _fixtures Polish, Look; condensed bold font (Avenir Next Condensed, macOS)
- **Watch out:** Word widths are measured on a canvas and cached, so load the font before the first frame or the spacing is wrong. Without a DOM the width is only a guess. Flicker can trouble sensitive viewers.

#### `outro-group-photo-launch`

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

#### `ui-strip-away-outro`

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

#### `icon-flip-bloom`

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

#### `input-morph-assemble`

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

---

# 27. APPLE UI KIT: current iPhone interface

Use this chapter to design or animate anything that should look like a current iPhone app: app screens, websites in that style, and interface scenes in videos. Chapters 3 and 6 explain *why* Apple moves things the way it does. This one gives the parts and their sizes.

## 27.1 Where this comes from, and how sure it is

Studied on 1 January 2027 from Apple's public [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines): 47 component pages read, their pictures viewed and measured, and 11 of Apple's symbol videos measured frame by frame.

| Label | Meaning |
|---|---|
| **Apple** | Written by Apple |
| **Measured** | Read from Apple's pictures or videos. Good to about 1 or 2 points. |
| **Estimate** | Measured from a drawing, or fitted by eye. Use it as a starting point. |
| **MSY** | Our own choice. Apple publishes nothing. |

- **This is not Apple's iOS 27 design kit.** That kit (Figma or Sketch) was not opened, and no page read here names iOS 27. Call it "current", not "iOS 27".
- A separate check repeated 43 of the values against Apple's text and pictures. Errors it found are corrected here. The symbol timings in 27.9 were measured once and not double-checked.
- Pages on tab bars, menus, widgets, Live Activities and app icons were updated in 2026. Glass, colour, type, toolbars and sheets date from 2025 to March 2026. Toggles, alerts, sliders, pickers, lists and notifications have older text, from 2022 to 2024. Check those against the kit if you get it.
- Sizes are in points. On the web, 1 pt = 1 CSS px. In a 1920 × 1080 video, choose a scale for the phone and multiply everything by it, hairlines included.
- Apple publishes **no durations, curves or blur values** for these parts.
- Apple's fonts, symbols and kits have their own licence terms, which were not checked here. Read them before public or client work. Apple's typography page says not to embed its system fonts in an app or game.

**Which style wins?** For interfaces people use, follow this chapter. For films, DNYX still leads (chapter 4): off-white stages, and colour mainly while something moves. Apple uses pure white and pure black, and keeps the accent on the main action at rest.

## 27.2 Colour

**Apple**, all values sRGB. First value light, second dark.

```css
:root {
  color-scheme: light dark;
  --ios-red:    light-dark(#FF383C, #FF4245); --ios-orange: light-dark(#FF8D28, #FF9230);
  --ios-yellow: light-dark(#FFCC00, #FFD600); --ios-green:  light-dark(#34C759, #30D158);
  --ios-mint:   light-dark(#00C8B3, #00DAC3); --ios-teal:   light-dark(#00C3D0, #00D2E0);
  --ios-cyan:   light-dark(#00C0E8, #3CD3FE); --ios-blue:   light-dark(#0088FF, #0091FF);
  --ios-indigo: light-dark(#6155F5, #6D7CFF); --ios-purple: light-dark(#CB30E0, #DB34F2);
  --ios-pink:   light-dark(#FF2D55, #FF375F); --ios-brown:  light-dark(#AC7F5E, #B78A66);
  --ios-gray:   light-dark(#8E8E93, #8E8E93); --ios-gray-2: light-dark(#AEAEB2, #636366);
  --ios-gray-3: light-dark(#C7C7CC, #48484A); --ios-gray-4: light-dark(#D1D1D6, #3A3A3C);
  --ios-gray-5: light-dark(#E5E5EA, #2C2C2E); --ios-gray-6: light-dark(#F2F2F7, #1C1C1E);

  /* Roles. Apple names these jobs but prints no values: measured from its pictures */
  --bg:         light-dark(#FFFFFF, #000000);
  --bg-grouped: light-dark(#F2F2F7, #000000);
  --bg-card:    light-dark(#FFFFFF, #1C1C1E);          /* also sheets in dark mode */
  --label:      light-dark(#000000, #FFFFFF);
  --label-2:    light-dark(rgb(60 60 67 / .6),  rgb(235 235 245 / .6));
  --label-3:    light-dark(rgb(60 60 67 / .3),  rgb(235 235 245 / .3));
  --separator:  light-dark(#C6C6C8, #38383A);
  --accent-text: light-dark(#1E6EF4, #0091FF);         /* MSY: the blue that is readable as small text */
}
```

- **Grey text is see-through black or white**, not a fixed grey. That is why it suits any background.
- **Dark mode has two levels:** black at the back, `#1C1C1E` for anything raised.
- **On the web, some of Apple's pairs fail the 4.5:1 rule for text.** White on light-mode blue is 3.5:1, so use `#1E6EF4` behind small white labels. Red text on a grey button is about 2.9:1, so go darker, such as `#C41226`. Switch colours are faint too, so never let colour be the only sign of state.
- One accent per screen: the main action and the selected tab. Red means destructive and nothing else.
- Some of Apple's own pictures still show an older blue, `#007AFF`. Use the table.
- For `prefers-contrast: more`, Apple publishes darker and lighter versions of every hue. Blue becomes `#1E6EF4` and `#5CB8FF`.

## 27.3 Type and layout

iPhone text styles at the default size (**Apple**).

| Style | Size / line | Weight | Tracking |
|---|---|---|---|
| Large Title | 34 / 41 | Regular, bold when stressed | +0.012em |
| Title 1 | 28 / 34 | Regular, bold | +0.014em |
| Title 2 | 22 / 28 | Regular, bold | −0.012em |
| Title 3 | 20 / 25 | Regular, semibold | −0.023em |
| Headline | 17 / 22 | Semibold | −0.026em |
| Body | 17 / 22 | Regular, semibold | −0.026em |
| Callout | 16 / 21 | Regular, semibold | −0.020em |
| Subhead | 15 / 20 | Regular, semibold | −0.016em |
| Footnote | 13 / 18 | Regular, semibold | −0.006em |
| Caption 1 / 2 | 12 / 16, 11 / 13 | Regular, semibold | 0, +0.006em |

- **This tracking belongs to SF Pro only.** It opens up again above 24 pt. For Inter, Instrument Sans and similar fonts use the table in 13.1.
- Smallest text: 11 pt. Touch target: 44 × 44 pt, never under 28 × 28 (**Apple**).
- Side margins of 16 pt (**Measured**).
- When people enlarge text, body text grows about three times and large titles less than twice. Let small text grow more than big text.
- **For full-screen video:** Apple's TV layout is drawn at 1920 × 1080. Keep 60 px clear at the top and bottom and 80 px at the sides, with no text under 23 px (**Apple**, tvOS).

## 27.4 Liquid Glass

Two kinds. **Regular** for bars, buttons and menus. **Clear** only over photos or video.

What the pictures show (**Measured**):

- **Light runs along the top and bottom edges** of regular glass. Only clear glass is lit corner to corner.
- A hair-thin darker line surrounds it, strongest at the left and right ends.
- **Small glass has no clear shadow. Large glass does:** menus, alerts and sheets cast a soft, wide one.
- Over light content, small glass is a thin pale veil with strong colour behind it. Panels that carry text are much more solid. Over dark content it is nearly solid, and a little lighter than the surface under it.
- **Tinted glass** is the exact accent in the middle with a thin lighter rim.

```css
/* Estimate, fitted to Apple's pictures, rendered in Chrome and compared by eye. Needs the .glass base and ::before mask from 14.2 */
.glass.apple {
  --veil: rgb(240 240 240 / .55); --hair: rgb(0 0 0 / .28); --glow: transparent;
  --rim: linear-gradient(180deg, rgb(255 255 255 / .5), transparent 28% 72%, rgb(255 255 255 / .8));
  background: var(--veil);
  -webkit-backdrop-filter: blur(13px) saturate(200%); backdrop-filter: blur(13px) saturate(200%);
  box-shadow: 0 0 0 .5px var(--hair), inset 0 0 6px var(--glow);
}
.glass.apple::before { background: var(--rim); }
[data-theme="dark"] .glass.apple {
  --veil: rgb(28 29 38 / .88); --hair: rgb(0 0 0 / .5); --glow: rgb(255 255 255 / .1);
  --rim: linear-gradient(180deg, rgb(255 255 255 / .44), rgb(255 255 255 / .2) 28% 72%, rgb(255 255 255 / .33));
}
/* Menus, alerts, sheets: more solid, with a shadow (MSY shadow values) */
.glass.apple.panel { --veil: rgb(240 240 240 / .86); box-shadow: 0 0 0 .5px var(--hair), 0 12px 48px rgb(0 0 0 / .18); }
[data-theme="dark"] .glass.apple.panel { --veil: rgb(28 29 38 / .92); }
.glass.apple.clear {
  --veil: rgb(255 255 255 / .05); --hair: transparent;
  --rim: linear-gradient(135deg, rgb(255 255 255 / .7), transparent 35% 65%, rgb(255 255 255 / .55));
  -webkit-backdrop-filter: blur(2px); backdrop-filter: blur(2px);
}
```

- **Apple's glass adapts to what is behind it. CSS does not.** Use the .55 veil only for small controls over content you know is light. Anything with text gets `.panel`, or the thicker recipe in 14.2.
- Keep the fallbacks for reduced transparency and contrast in 14.2, and give them a dark version.
- In a video, copy the background into the shape, blur it about 13 pt, double its saturation, add the veil, then the hairline and rim.

## 27.5 Bars and navigation

| Part | Size | Evidence |
|---|---|---|
| Top toolbar button | 44 pt, about 16 pt from the side | Measured |
| Bottom toolbar | 48 pt high | Measured |
| Tab bar | Floating capsule, about 62 pt high | Measured |
| Tab bar inset | About 27 pt from sides and bottom | Estimate |
| Tab bar icon and label | 20 to 24 pt, 10 to 11 pt. On the web use 11 or more. | Estimate |
| Shrunk tab bar | 51 pt high, 20 pt from the edges | Estimate |

- **Group by meaning:** leading, centre, trailing. Three groups at most. Text and icon buttons never share one capsule.
- Use symbols for common actions. Only the primary action gets a filled, tinted background, and it sits at the trailing end.
- The bar floats and content runs underneath. A soft blur fades the content near the bar. A harder style with a visible edge exists for dense screens.
- **When the tab bar shrinks on scroll,** the current tab becomes a circle, search becomes a second circle, and an accessory such as a mini player drops between them. Apple's page describes this only for bars with an accessory, and says it returns when a tab is tapped or the view reaches the top. An Apple talk describes it returning on scroll up (6.6). Pick one and keep it.
- **Motion (MSY):** one surface changes shape with the `morph` spring; labels fade out in 120 ms first.

## 27.6 Controls

| Part | Size | Evidence |
|---|---|---|
| Switch track | 64 × 28 pt | Measured |
| Switch knob | 39 × 24 pt capsule, 2 pt gap, 21 pt travel, no shadow at rest | Measured |
| Switch off | `#E4E4E4` light, `#2E2E30` dark | Measured |
| Alert button | 48 pt capsule, 12 pt apart | Measured |
| Segmented control in content | 28 or 32 pt high | Measured |

- **The switch in 16.2 uses these sizes now.** The old 51 × 31 switch with a round knob is the previous design.
- While held, the knob turns into clear glass and grows slightly. The size of that growth is ours (**MSY**).
- **Delete is red text on a grey capsule,** not a red button.
- **Loading button:** Apple keeps the label, adds a spinner beside it and lets the button widen. Use that when the wait needs words. Use the fixed-width version in 16.1 where nothing around it may move.
- Buttons on glass are capsules. Square corners look out of date here.

## 27.7 Sheets, alerts and menus

| Part | Size | Evidence |
|---|---|---|
| Half-height sheet | About 52% of the screen, floating 6 pt from the edges, corners 34 pt top and 56 pt bottom | Measured |
| Full sheet | About 93%, touches the edges, top corners 38 pt | Measured |
| Grabber | 38 × 5 pt | Measured |
| Dimming | 20% black in light mode, about 48% in dark | Measured |
| Alert | 300 pt wide, 34 pt corners, text left-aligned, buttons side by side | Measured |
| Menu | About 255 pt wide, corners about 32 pt, rows 44 to 45 pt | Measured |
| List | 52 to 54 pt rows, cards with 26 pt corners, 16 pt from the sides | Measured |
| Keyboard | About 340 pt high, keys about 33 × 44 pt | Estimate |

- **A sheet changes as it rises.** At half height it is a floating glass panel. At full height it meets the edges and turns solid. This is a beautiful move for a video: inset, corners and opacity change together on one spring.
- **Sheet buttons:** Cancel or Back on the leading side, Done on the trailing side and grey until ready. Never Done alone.
- **Action sheets and menus open on the button that was pressed,** covering it. The menu looks like the button grown larger, so use the container morph in 11.2. That reading comes from still pictures.
- **Menu order:** most used first, related items together, destructive last in red. Icons on the leading side for a whole group or for none. No lines between rows, only between groups. Menu items do not stagger.
- **List separators** start under the text, not under the icon.
- The return key turns blue only when it performs an action, such as Send.

## 27.8 Dynamic Island

Sizes on a 393 × 852 pt screen.

| State | Size | Evidence |
|---|---|---|
| Compact | One piece each side of the camera, 52.33 × 36.67 pt | Apple |
| Minimal | 36.67 to 45 × 36.67 pt | Apple |
| Expanded | 371 × 84 to 160 pt | Apple |
| Camera area between the two pieces | About 126 pt | Estimate |
| Gap to the top and sides | About 11 pt | Apple widths, calculated |
| Corner, compact to expanded | 18 pt to about 48 pt | Estimate |

**Rules for animating it**

1. **The camera and the top edge never move.** It grows sideways and down. Never scale it from the centre.
2. **It stays black.** Only the contents have colour.
3. Width, height and corner change together on one spring. Contents follow one or two frames later (4.5, technique 14).
4. **What exists in both states travels** to its new place. Only new items fade in.
5. Use the `morph` spring. `morph-pop` pushes the sides past the screen edge.
6. With two activities, one stays attached and a small circle separates to the side, so the shape is no longer centred.
7. Apple limits Live Activity and widget animations to 2 seconds.

```tsx
{/* MSY. Not run in the test suite. Anchored to the top, so it only grows down and out */}
<motion.div layout style={{ position: "absolute", top: 11, left: "50%", x: "-50%", background: "#000", overflow: "hidden",
  width: open ? 371 : 231, height: open ? 160 : 36.67, borderRadius: open ? 48 : 18.33 }}
  transition={{ type: "spring", stiffness: 210, damping: 21 }} />
```

**Widgets:** 16 pt margins, 11 pt minimum text, corners about 16% of the small widget's side (**Measured**). The layout stays the same in full colour, clear and tinted looks.

## 27.9 Icons and symbol animation

**App icons:** draw on a 1024 px square and let the system cut the corner. The real corner is not a circle: it spreads over roughly a quarter of the side and eases in, so a plain `border-radius` looks slightly wrong in close-up. Six looks exist: default, dark, clear and tinted, the last two in light and dark.

**Apple's symbol animations, measured.** Videos at 60 fps, accurate to about 2 frames. These are the only real Apple timings in this chapter.

| Animation | What happens | Time | Use it for |
|---|---|---|---|
| **Appear** | Scales from about 50% and fades in, no overshoot | 200 to 250 ms | Something arrives |
| **Disappear** | The reverse | 170 ms | Something leaves |
| **Bounce up** | 1 → 1.26 → 0.91 → 1, peak at 200 ms | 630 to 680 ms | An action worked |
| **Bounce down** | 1 → 0.76 → 1.12 → 1 | 630 to 670 ms | Same, pressed feeling |
| **Scale** | To 1.25, or to 0.5, and stays | 220 to 250 ms | Selected |
| **Replace** | Old grows to about 1.2 and fades; new grows from about half size. Layers leave slightly apart. | 400 to 500 ms | Play to pause |
| **Magic Replace** | The shared part stays. Only the badge shrinks to half, swaps at its smallest, and returns | Swap at about 220 ms, settled by 700 ms | On and off states |
| **Wiggle** | Side to side, along an arrow, or turning | 900 ms | Look here |
| **Pulse** | Opacity only | 1 or 2 s per cycle | Working |
| **Breathe** | Size to 1.19 while opacity falls to about 37% | 3 s per cycle | Recording, live |
| **Variable colour** | Layers light one after another | 1.3 s, then 0.35 s rest | Connecting |
| **Rotate** | One full turn, or only the moving part | 1.7 to 1.85 s | Syncing |

- **Magic Replace is the idea to steal:** keep what two icons share and animate only the difference.
- These bounces are for a small glyph after a result. The button around it still does not bounce (3.2).
- Under reduced motion, replace all of them with a 150 ms fade.

## 27.10 Checklist for an Apple-style screen

- [ ] Glass only on bars, buttons and menus. Cards and lists are solid.
- [ ] Rim light at the top and bottom, and something colourful behind the glass
- [ ] Capsule buttons, and corners that fit inside each other (inner radius = outer − gap)
- [ ] One accent, on one action
- [ ] Buttons and rows use `min-height`, so larger text still fits
- [ ] Every movement has a reduced-motion version
- [ ] Body text at 17 pt, nothing under 11 pt, targets of 44 pt
- [ ] Both light and dark checked, with raised surfaces lighter in dark mode
- [ ] Menus and action sheets open from their button
- [ ] No Apple logo, product artwork or system font used without checking its licence
