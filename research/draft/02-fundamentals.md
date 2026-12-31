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
