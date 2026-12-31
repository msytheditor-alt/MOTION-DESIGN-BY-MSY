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
