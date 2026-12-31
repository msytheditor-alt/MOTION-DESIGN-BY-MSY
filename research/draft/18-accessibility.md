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
