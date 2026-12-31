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
