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
