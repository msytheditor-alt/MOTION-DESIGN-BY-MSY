---
name: motion-design-by-msy
description: "MSY's motion-design system: DNYX Studios and Apple-inspired UI animation with exact timings, easings, springs, tested code and recipes. Use every time you design, build, restyle or review anything visual or interactive: websites, landing pages, dashboards, app interfaces, product showcases, navigation, components, buttons, modals, page transitions, scroll effects, text animation, glass effects, micro-interactions, launch videos, Remotion or HyperFrames videos, any UI animation, iPhone-style screens, Liquid Glass, the Dynamic Island, or a named Video ShotCraft style such as flying-words. Use it for frontend work even when the user does not mention motion or animation."
---

# Motion design by MSY: how to use this skill

1. Follow the rules directly below on every project. They win over anything later in this file.
2. Decide the lane first: **interface** (the user is driving) or **cinematic** (the page tells a story).
3. Find the chapter for the job in section 1.1 and use its values and code. Do not invent new numbers.
4. **If the user names a Video ShotCraft style (such as `flying-words`) or describes a video effect, use chapter 26:** find the exact ID in 26.4, then open that category's file in the `shotcraft` folder beside this file. Never rename an ID. **For a whole video, read 26.6 first:** several main styles, few supporting ones, and a scene plan approved before animating. Check the plan and the finished video against 15.7.
5. **For anything that should look like an iPhone app or Apple's current style, use chapter 27:** sizes, colours, glass, the Dynamic Island and Apple's own symbol timings.
6. Always include reduced motion, keyboard use and cleanup.
7. Run the checklists in 19.6 and 25.8 before saying the work is finished.
8. In a long conversation Claude Code may keep only the first part of this file. If the chapters are gone, read `~/.claude/skills/motion-design-by-msy/SKILL.md` again, only the chapter you need.
9. Web versions of DNYX's films are translations. Never present them as DNYX's own code.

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

# The complete guide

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

**What happens.** The cursor picks an item up; it lifts and grows slightly, and its old place turns selection-blue. It travels along a **curve**, not a straight line. It lands, a loading ring turns, and a ripple of pixels spreads *under* the interface from the exact drop point. The cursor leaves by blurring away. *(Said, in [how to make this &#36;5,000 animation](https://www.youtube.com/watch?v=9PCrpJTk4Ik))*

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

HyperFrames renders an HTML page by moving a paused GSAP timeline to each frame. **Tested:** the three-shot example below was rebuilt in HyperFrames 0.10.82 and rendered at 1280 × 720, 30 fps, 240 frames, then checked as frame sheets on 31 December 2026. The full source is `shotcraft/example-hyperframes.html`.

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

**The HyperFrames version** of the same sequence is in `shotcraft/example-hyperframes.html`. To run it, create a project with `hyperframes init`, replace its `index.html` with this file, put `gsap.min.js` in a `vendor` folder beside it, then run `hyperframes render`.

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

One file per category, next to this file. Open only the one you need:

- [Opening & Brand](shotcraft/opening.md)
- [Typography](shotcraft/typography.md)
- [UI Entrance](shotcraft/ui-entrance.md)
- [Camera](shotcraft/camera.md)
- [Data Visualization](shotcraft/data.md)
- [Interaction](shotcraft/interaction.md)
- [Transitions](shotcraft/transition.md)
- [Rhythm](shotcraft/rhythm.md)
- [Light & Emphasis](shotcraft/effects.md)
- [Outro](shotcraft/outro.md)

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
