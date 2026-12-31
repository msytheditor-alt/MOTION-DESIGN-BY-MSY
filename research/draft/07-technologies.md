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
