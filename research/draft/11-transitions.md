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
