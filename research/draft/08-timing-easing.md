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
