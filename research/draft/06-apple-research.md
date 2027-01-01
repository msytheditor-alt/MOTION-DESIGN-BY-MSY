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
