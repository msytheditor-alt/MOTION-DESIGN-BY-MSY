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
