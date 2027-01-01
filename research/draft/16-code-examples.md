# 16. Practical code examples

Ten complete examples. The code below is copied straight from files that were built and run in Chrome on Windows.

**What was tested:** each example was opened, used and measured by an automated script. It checked values such as scale and position, interrupting an animation half way, Escape and focus, reduced motion, and that nothing was logged as an error. The React files also pass TypeScript's strict check.

**What was not tested:** Safari, Firefox, real phones and screen readers. Test those yourself before shipping.

**Versions used:** React 19.3.1, Motion 15.0.4.

## 16.0 Setup

Every example needs these three blocks from other chapters:

1. The **motion tokens** in section 8.1.
2. `--spring` from section 9.5.
3. The **shadows** and `.glass` recipe from chapter 14.

And this base:

```css
*, ::before, ::after { box-sizing: border-box; }
button, input { font: inherit; color: inherit; }
```

Without `border-box`, the panels and dialogs below would overflow on small phones.

For React, save the springs once and import them everywhere:

```ts
export const spring = {
  press:   { type: "spring", visualDuration: 0.2,   bounce: 0 },
  ui:      { type: "spring", visualDuration: 0.3,   bounce: 0 },
  surface: { type: "spring", visualDuration: 0.4,   bounce: 0 },
  sheet:   { type: "spring", visualDuration: 0.42,  bounce: 0.1 },
  flick:   { type: "spring", visualDuration: 0.375, bounce: 0.2 },
  morph:   { type: "spring", stiffness: 210, damping: 21 },
} as const;
```

Wrap the app once, so every Motion component respects the visitor's reduced-motion setting:

```tsx
import { MotionConfig } from "motion/react";
<MotionConfig reducedMotion="user">{children}</MotionConfig>
```

## 16.1 Premium animated button

Press feedback in 80 ms, a calm release, and a loading state that never changes the button's width.

```html
<button class="btn" type="button">
  <span class="btn__label">Get started</span>
  <span class="btn__spin" aria-hidden="true"></span>
</button>
```

```css
.btn {
  position: relative; display: inline-grid; place-items: center;
  min-height: 44px; padding: 0 22px; border: 0; border-radius: 999px;
  font: 500 16px/1 system-ui, sans-serif; letter-spacing: -.01em;
  color: #fff; background: #111; cursor: pointer; user-select: none;
  -webkit-tap-highlight-color: transparent; touch-action: manipulation;
  transition: scale var(--t-release) var(--ease-out), background-color var(--t-hover-out) var(--ease-fade);
}
@media (hover: hover) and (pointer: fine) {
  .btn:hover { background: #2b2b2e; transition-duration: var(--t-release), var(--t-hover-in); }
}
.btn:active:not([aria-busy="true"]) { scale: var(--scale-press); transition-duration: var(--t-press); }
.btn:focus-visible { outline: 2px solid #1f66ff; outline-offset: 3px; }   /* instant, never animated */

/* Loading: the label stays in place, invisible, so the width never changes */
.btn__label, .btn__spin { grid-area: 1 / 1; transition: opacity var(--t-swap) var(--ease-swap), scale var(--t-swap) var(--ease-swap); }
.btn__spin {
  width: 16px; height: 16px; border-radius: 50%; opacity: 0; scale: .6;
  border: 2px solid rgb(255 255 255 / .3); border-top-color: #fff;
}
.btn[aria-busy="true"] { cursor: progress; }
.btn[aria-busy="true"] .btn__label { opacity: 0; scale: .96; }
.btn[aria-busy="true"] .btn__spin { opacity: 1; scale: 1; animation: spin 700ms linear infinite; }
@keyframes spin { to { rotate: 1turn; } }
```

```js
// Shows a spinner only if the work takes longer than 300 ms, then keeps it at least 500 ms
export async function runWithSpinner(button, task, { delay = 300, min = 500 } = {}) {
  if (button.dataset.running) return;              // ignore repeat clicks
  button.dataset.running = "1";
  let shownAt = 0;
  const timer = setTimeout(() => { button.setAttribute("aria-busy", "true"); shownAt = performance.now(); }, delay);
  try {
    return await task();
  } finally {
    clearTimeout(timer);
    if (shownAt) await new Promise((r) => setTimeout(r, Math.max(0, min - (performance.now() - shownAt))));
    button.removeAttribute("aria-busy");
    delete button.dataset.running;
  }
}
```

- Use it like this: `await runWithSpinner(button, () => save())`.
- A task shorter than 300 ms never shows the spinner. Once shown, it stays at least 500 ms, so it never flickers.
- Repeated clicks are ignored while it runs.

## 16.2 Apple-inspired toggle

No JavaScript. The knob stretches towards its destination while held, then slides on a spring with no bounce.

```html
<label class="switch">
  <input type="checkbox" role="switch">
  <span class="switch__track" aria-hidden="true"><span class="switch__knob"></span></span>
  <span>Notifications</span>
</label>
```

```css
.switch { position: relative; display: inline-flex; align-items: center; gap: 12px; min-height: 44px; cursor: pointer; }
.switch input { position: absolute; inset: 0; margin: 0; opacity: 0; cursor: inherit; }   /* still focusable */
.switch__track {
  --w: 39px; width: 64px; height: 28px; padding: 2px; box-sizing: border-box; border-radius: 999px; background: #e4e4e4;
  transition: background-color var(--t-swap) var(--ease-swap);
}
.switch__knob {
  display: block; width: var(--w); height: 24px; border-radius: 999px; background: #fff;
  transition: translate 426ms var(--spring), width var(--t-swap) var(--ease-out);
}
.switch input:checked + .switch__track { background: #34c759; }
.switch input:checked + .switch__track .switch__knob { translate: calc(60px - var(--w)) 0; }
.switch:active .switch__track { --w: 44px; }         /* the knob stretches toward its destination while held */
.switch input:focus-visible + .switch__track { outline: 2px solid #1f66ff; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  .switch__knob { transition: none; }
  .switch:active .switch__track { --w: 39px; }
}
[data-theme="dark"] .switch input:not(:checked) + .switch__track { background: #2e2e30; }
```

- Sizes match the current iPhone switch, measured from Apple's pictures on 1 January 2027 (27.6).
- It is a real checkbox, so keyboard and screen readers work.
- Tapping twice quickly reverses it smoothly, because it uses a transition and not keyframes.

## 16.3 Smooth modal transition

The native `<dialog>` element, with an entrance and an exit in pure CSS.

```html
<button type="button" id="open">Share</button>

<dialog class="modal" id="share" aria-labelledby="share-title">
  <h2 id="share-title">Share this project</h2>
  <p>Anyone with the link can view it.</p>
  <form method="dialog"><button class="btn">Done</button></form>
</dialog>
```

```css
.modal {
  width: min(420px, calc(100vw - 32px)); padding: 24px; border: 0; border-radius: 20px;
  background: #fff; box-shadow: var(--shadow-modal);
  /* the closed state: also where the exit animation ends */
  opacity: 0; scale: .98;
  transition: opacity var(--t-dialog-out) var(--ease-fade), scale var(--t-dialog-out) var(--ease-out),
              display var(--t-dialog-out) allow-discrete, overlay var(--t-dialog-out) allow-discrete;
}
.modal[open] { opacity: 1; scale: 1; transition-duration: var(--t-dialog-in); }
@starting-style { .modal[open] { opacity: 0; scale: .96; } }      /* where the entrance begins */

.modal::backdrop {
  background: rgb(0 0 0 / 0);
  transition: background-color var(--t-dialog-out) linear,
              display var(--t-dialog-out) allow-discrete, overlay var(--t-dialog-out) allow-discrete;
}
.modal[open]::backdrop { background: rgb(0 0 0 / .32); transition-duration: var(--t-dialog-in); }
@starting-style { .modal[open]::backdrop { background: rgb(0 0 0 / 0); } }

/* Reduced motion: the fade stays, the scale goes */
@media (prefers-reduced-motion: reduce) {
  .modal { scale: 1; }
  @starting-style { .modal[open] { opacity: 0; scale: 1; } }
}
```

```js
const modal = document.querySelector("#share");
document.querySelector("#open").addEventListener("click", () => modal.showModal());   // traps focus, Escape closes
modal.addEventListener("click", (e) => {                                              // click on the backdrop closes
  if (e.target !== modal) return;
  const r = modal.getBoundingClientRect();
  const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
  if (!inside) modal.close();
});
```

- The browser traps focus, closes on Escape and returns focus to the button.
- It closes faster than it opens: 180 ms against 250 ms.
- Browsers without `allow-discrete` for `display` skip the exit animation. The dialog still closes.

## 16.4 Expanding navigation menu

One glass surface grows from a bar into a menu, the way DNYX's own site turns its header into a pill.

```tsx
"use client";
import { useEffect, useId, useRef, useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { spring } from "./motion-tokens";

const links = ["Work", "Studio", "Services", "Journal", "Contact"];

export function ExpandingNav() {
  const [open, setOpen] = useState(false);
  const listId = useId();
  const button = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setOpen(false);
      button.current?.focus();
    };
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, [open]);

  return (
    // One surface for both states. Radius is set in style so Motion can correct it while resizing.
    <motion.nav layout aria-label="Main" className="nav glass" data-open={open}
      style={{ borderRadius: 24 }} transition={spring.morph}>
      <motion.div layout="position" className="nav__bar" transition={spring.morph}>
        <a href="#home">MSY</a>
        <button ref={button} type="button" aria-expanded={open} aria-controls={listId} onClick={() => setOpen(!open)}>
          {open ? "Close" : "Menu"}
        </button>
      </motion.div>
      <AnimatePresence initial={false} mode="popLayout">
        {open && (
          <motion.ul id={listId} key="links" layout="position" className="nav__list"
            exit={{ opacity: 0, transition: { duration: 0.12 } }}>
            {links.map((name, i) => (
              <motion.li key={name}
                initial={{ opacity: 0, y: -6 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.06 + i * 0.025, y: spring.ui, opacity: { delay: 0.06 + i * 0.025, duration: 0.18 } }}>
                <a href={`#${name.toLowerCase()}`} onClick={() => setOpen(false)}>{name}</a>
              </motion.li>
            ))}
          </motion.ul>
        )}
      </AnimatePresence>
    </motion.nav>
  );
}
```

```css
.nav { position: fixed; top: 16px; left: 50%; translate: -50% 0; width: 260px; overflow: clip; z-index: 10; }
.nav[data-open="true"] { width: min(360px, calc(100vw - 32px)); }
.nav__bar { display: flex; justify-content: space-between; align-items: center; height: 48px; padding: 0 8px 0 18px; }
.nav__bar button { min-height: 36px; padding: 0 14px; border: 0; border-radius: 999px; background: rgb(0 0 0 / .06); cursor: pointer; }
.nav__list { list-style: none; margin: 0; padding: 4px 10px 12px; }
.nav__list a { display: block; padding: 12px 8px; font-size: 22px; letter-spacing: -.02em; }
```

- The links arrive 25 ms apart. This is a full navigation, like the one on apple.com. Do not stagger ordinary dropdown menus.
- The old state never fades to a new one. The same element changes size, so opening and closing can be reversed at any point.
- If the page behind should not be used while it is open, add a scrim.

## 16.5 Shared-element transition

A card in a grid grows into its detail view. The image and title travel with it.

```tsx
"use client";
import { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "motion/react";
import { spring } from "./motion-tokens";

type Item = { id: string; title: string; src: string; text: string };

export function Gallery({ items }: { items: Item[] }) {
  const [openId, setOpenId] = useState<string | null>(null);
  const opener = useRef<HTMLElement | null>(null);
  const item = items.find((i) => i.id === openId);

  // Once closed, the grid is no longer inert, so focus can go back to the card that opened it
  useEffect(() => { if (!openId) opener.current?.focus({ preventScroll: true }); }, [openId]);

  return (
    <>
      <div className="grid" inert={!!item}>
        {items.map((i) => (
          <motion.button key={i.id} type="button" layoutId={`card-${i.id}`} className="tile"
            style={{ borderRadius: 20 }} transition={spring.surface}
            onClick={(e) => { opener.current = e.currentTarget; setOpenId(i.id); }}>
            <motion.img layoutId={`img-${i.id}`} src={i.src} alt="" style={{ borderRadius: 12 }} transition={spring.surface} />
            <motion.span layoutId={`title-${i.id}`} layout="position" transition={spring.surface}>{i.title}</motion.span>
          </motion.button>
        ))}
      </div>
      <AnimatePresence>
        {item && <Detail key={item.id} item={item} onClose={() => setOpenId(null)} />}
      </AnimatePresence>
    </>
  );
}

function Detail({ item, onClose }: { item: Item; onClose: () => void }) {
  const closeButton = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    closeButton.current?.focus({ preventScroll: true });
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    addEventListener("keydown", onKey);
    return () => removeEventListener("keydown", onKey);
  }, []);

  return (
    <div className="detail" role="dialog" aria-modal="true" aria-label={item.title}>
      <motion.div className="detail__scrim" onClick={onClose}
        initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: 0.2 }} />
      <motion.article layoutId={`card-${item.id}`} className="detail__card" style={{ borderRadius: 28 }} transition={spring.surface}>
        <motion.img layoutId={`img-${item.id}`} src={item.src} alt="" style={{ borderRadius: 16 }} transition={spring.surface} />
        <motion.h2 layoutId={`title-${item.id}`} layout="position" transition={spring.surface}>{item.title}</motion.h2>
        {/* everything that did not exist before fades in once the shape is about halfway */}
        <motion.p initial={{ opacity: 0, y: 8 }} exit={{ opacity: 0, transition: { duration: 0.1 } }}
          animate={{ opacity: 1, y: 0, transition: { delay: 0.18, duration: 0.25, ease: [0.22, 1, 0.36, 1] } }}>
          {item.text}
        </motion.p>
        <button ref={closeButton} type="button" className="detail__close" onClick={onClose}>Close</button>
      </motion.article>
    </div>
  );
}
```

```css
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 16px; }
.tile { padding: 8px; border: 0; background: #fff; text-align: left; font: 500 16px/1.4 system-ui, sans-serif; cursor: pointer; }
.tile img, .detail__card img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; }
.tile span { display: inline-block; padding: 10px 8px 4px; }
.detail { position: fixed; inset: 0; display: grid; place-items: center; padding: 16px; z-index: 20; }
.detail__scrim { position: absolute; inset: 0; background: rgb(0 0 0 / .32); }
.detail__card { position: relative; width: min(560px, 100%); padding: 12px; background: #fff; }
.detail__card h2 { display: inline-block; margin: 16px 12px 4px; font: 600 24px/1.2 system-ui, sans-serif; letter-spacing: -.02em; }
.detail__card p { margin: 0 12px 16px; }
.detail__close { position: absolute; top: 20px; right: 20px; min-height: 36px; padding: 0 14px; border: 0; border-radius: 999px; }
```

- `layoutId` links the two states. Radius is set in `style`, so Motion can keep the corners round.
- Text that did not exist before waits until the shape is about half way.
- The grid is `inert` while the detail is open, and focus returns to the card you came from.

## 16.6 Animated product card

The card stays still on hover. The light changes: a deeper shadow fades in and the image moves closer inside its frame.

```html
<a class="product" href="#buds">
  <span class="product__media"><img src="buds.svg" alt="" width="640" height="480"></span>
  <span class="product__body">
    <strong>Studio Buds</strong>
    <span class="product__more">Learn more <span class="product__arrow" aria-hidden="true">→</span></span>
  </span>
</a>
```

```css
.product {
  position: relative; display: block; width: 320px; padding: 8px; border-radius: 24px;   /* 24 − 8 = 16 inside */
  color: #111; background: #fff; text-decoration: none; box-shadow: var(--shadow-rest);
  transition: scale 200ms var(--ease-out);
}
.product::after {                                        /* the lifted shadow, faded in instead of animated */
  content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
  box-shadow: var(--shadow-float); opacity: 0; transition: opacity 250ms var(--ease-fade);
}
.product__media { display: block; overflow: clip; border-radius: 16px; background: #f2f2f5; }
.product__media img { display: block; width: 100%; height: auto; transition: scale 600ms var(--ease-out); }
.product__body { display: flex; justify-content: space-between; align-items: baseline; padding: 14px 8px 8px; }
.product__more { font-size: 14px; color: #6b6b6b; }
.product__arrow { display: inline-block; transition: translate 200ms var(--ease-out); }

@media (hover: hover) and (pointer: fine) {
  .product:hover::after { opacity: 1; transition-duration: 200ms; }
  .product:hover img { scale: 1.03; }
  .product:hover .product__arrow { translate: 3px 0; }
}
.product:active { scale: .99; transition-duration: 100ms; }     /* large surface, so a smaller press */
.product:focus-visible { outline: 2px solid #1f66ff; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { .product:hover img, .product:active { scale: 1; } .product:hover .product__arrow { translate: 0; } }
```

- The large shadow sits on a pseudo-element and only its opacity changes. Animating `box-shadow` itself repaints every frame.
- Hover applies only to devices that really hover, so nothing gets stuck on phones.

## 16.7 Scroll-triggered product showcase

Scroll moves through an image sequence, holding still where there is something to read. No library needed.

```html
<section class="film" id="film">
  <div class="film__stage">
    <img class="film__still" src="frames/000.webp" width="1600" height="900" alt="The product, closed, seen from the front" fetchpriority="high">
    <canvas class="film__canvas" aria-hidden="true"></canvas>
    <p class="film__cap" data-in=".18" data-out=".32">Machined from one block.</p>
    <p class="film__cap" data-in=".60" data-out=".74">Opens with one finger.</p>
  </div>
</section>
```

```css
/* Without JavaScript, or with reduced motion: a still image followed by its captions */
.film__still { display: block; width: 100%; height: auto; }
.film__canvas { display: none; }

/* The pinned layout exists only once the script is running */
.film.is-live { height: 450vh; }
.film.is-live .film__stage { position: sticky; top: 0; height: 100svh; overflow: clip; }
.film.is-live :is(.film__still, .film__canvas) { display: block; position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.film.is-live .film__canvas { opacity: 0; }
.film.is-live.is-ready .film__canvas { opacity: 1; }
.film.is-live .film__cap { position: absolute; inset-inline: 0; bottom: 12svh; margin: 0; text-align: center; opacity: 0; }
@media (max-width: 760px) { .film.is-live { height: 320vh; } }
```

```js
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

export function scrollFilm(section, { count, src, keys, tau = 0.09, inFlight = 5 }) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return () => {};
  section.classList.add("is-live");

  const canvas = section.querySelector("canvas");
  const ctx = canvas.getContext("2d");
  const captions = [...section.querySelectorAll("[data-in]")];
  const frames = new Array(count);
  let frame = 0, drawn = -1, last = 0, visible = true, alive = true, raf = 0;

  // Load coarse to fine: first, last, then every 32nd, 16th, 8th …
  const order = [...new Set([0, count - 1])];
  for (let step = 32; step >= 1; step >>= 1)
    for (let i = 0; i < count; i += step) if (!order.includes(i)) order.push(i);
  let next = 0;
  const load = async () => {
    while (alive && next < order.length) {
      const i = order[next++];
      const img = new Image();
      img.src = src(i);
      try { await img.decode(); frames[i] = img; drawn = -1; } catch { /* a neighbour covers a missing frame */ }
      if (i === 0 && frames[0]) requestAnimationFrame(() => section.classList.add("is-ready"));
    }
  };
  for (let k = 0; k < inFlight; k++) load();

  const nearest = (i) => { for (let d = 0; d < count; d++) { const f = frames[i - d] || frames[i + d]; if (f) return f; } };

  // Scroll progress → frame. Two keys with the same frame make a hold.
  const frameAt = (p) => {
    for (let i = 1; i < keys.length; i++) {
      const [p0, f0] = keys[i - 1], [p1, f1] = keys[i];
      if (p <= p1) return f0 + (f1 - f0) * (p1 > p0 ? clamp((p - p0) / (p1 - p0)) : 1);
    }
    return keys[keys.length - 1][1];
  };

  const sizes = new ResizeObserver(() => {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(canvas.clientWidth * dpr);
    canvas.height = Math.round(canvas.clientHeight * dpr);
    drawn = -1;
  });
  sizes.observe(canvas);
  const seen = new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { rootMargin: "50% 0px" });
  seen.observe(section);

  const tick = (now) => {
    raf = requestAnimationFrame(tick);
    const dt = last ? Math.min(0.1, (now - last) / 1000) : 1 / 60;
    last = now;
    if (!visible) return;

    const box = section.getBoundingClientRect();
    const p = clamp(-box.top / (box.height - innerHeight));
    const want = frameAt(p);
    frame += (want - frame) * (tau ? 1 - Math.exp(-dt / tau) : 1);    // tau: catch-up time in seconds
    if (Math.abs(want - frame) < 0.02) frame = want;

    const i = Math.round(frame);
    const img = i !== drawn && nearest(i);
    if (img) {
      const s = Math.max(canvas.width / img.naturalWidth, canvas.height / img.naturalHeight);
      const w = img.naturalWidth * s, h = img.naturalHeight * s;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
      if (frames[i]) drawn = i;
    }
    for (const c of captions) {
      const a = +c.dataset.in, b = +c.dataset.out;                    // fades over 4% of the scene on each side
      c.style.opacity = Math.min(clamp((p - a + 0.04) / 0.04), clamp((b + 0.04 - p) / 0.04)).toFixed(3);
    }
  };
  raf = requestAnimationFrame(tick);

  return () => { alive = false; cancelAnimationFrame(raf); sizes.disconnect(); seen.disconnect(); section.classList.remove("is-live", "is-ready"); };
}
```

```js
scrollFilm(document.querySelector("#film"), {
  count: 120,
  src: (i) => `frames/${String(i).padStart(3, "0")}.webp`,
  keys: [[0, 0], [0.18, 30], [0.32, 30], [0.6, 85], [0.74, 85], [1, 119]],   // move, hold, move, hold, move
});
```

- `keys` maps scroll to frames. Two keys with the same frame make a **hold**.
- Frames load coarse to fine, so fast scrolling always finds something close to show.
- With reduced motion or no JavaScript, the visitor sees a still image followed by the captions.
- It returns a function that removes everything. Call it when the component unmounts.
- Keep 120 frames under about 6 MB in total, and use smaller files on phones.

## 16.8 Smooth page transition

Two versions: one for ordinary multi-page sites with no JavaScript, and one for single-page apps.

```css
/* In the stylesheet of every page on the same site */
@view-transition { navigation: auto; }

::view-transition-old(root) { animation: page-out 120ms cubic-bezier(.4, 0, .6, 1) both; }
::view-transition-new(root) { animation: page-in 280ms cubic-bezier(.22, 1, .36, 1) 60ms both; }
@keyframes page-out { to { opacity: 0; } }
@keyframes page-in { from { opacity: 0; translate: 0 8px; } }

/* Keep the header still, and let one image travel between pages */
.site-header { view-transition-name: header; }
::view-transition-group(hero) { animation-duration: 400ms; animation-timing-function: cubic-bezier(.22, 1, .36, 1); }

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*) { animation: none; }
  ::view-transition-new(root) { animation: page-fade 150ms linear both; }
}
@keyframes page-fade { from { opacity: 0; } }
```

```js
// Single-page apps: name the clicked image, swap the page, let the browser animate between them
export async function navigate(thumb, render) {
  if (!document.startViewTransition) return render();
  thumb.style.viewTransitionName = "hero";
  const transition = document.startViewTransition(async () => {
    thumb.style.viewTransitionName = "";
    await render();                               // must place an element with view-transition-name: hero
  });
  await transition.finished;
  document.querySelector("main h1")?.focus({ preventScroll: true });   // needs tabindex="-1"
}
```

- Give the matching image on the other page `view-transition-name: hero` and it travels between pages.
- A name must be unique on the page at that moment, or the transition is skipped.
- Browsers without support simply change page. Nothing breaks.

## 16.9 Premium loading indicator

A quiet activity indicator and a progress bar.

```html
<div class="loader" role="status"><span class="visually-hidden">Loading</span></div>

<div class="bar" role="progressbar" aria-label="Uploading" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">
  <span class="bar__fill"></span>
</div>
```

```css
/* Eight soft spokes that fade in turn, in the spirit of the system activity indicator */
.loader {
  width: 28px; aspect-ratio: 1; border-radius: 50%; color: #6b6b6b;
  background: conic-gradient(from 0deg, transparent 8%, currentColor);
  -webkit-mask: repeating-conic-gradient(#000 0 14deg, transparent 18deg 41deg, #000 45deg), radial-gradient(closest-side, transparent 52%, #000 54% 96%, transparent);
          mask: repeating-conic-gradient(#000 0 14deg, transparent 18deg 41deg, #000 45deg), radial-gradient(closest-side, transparent 52%, #000 54% 96%, transparent);
  -webkit-mask-composite: source-in; mask-composite: intersect;
  animation: spokes 800ms steps(8) infinite;               /* steps, so it ticks rather than slides */
}
@keyframes spokes { to { rotate: 1turn; } }

.bar { height: 4px; border-radius: 999px; background: #e6e6ea; overflow: clip; }
.bar__fill { display: block; height: 100%; border-radius: inherit; background: #111; scale: var(--p, 0) 1; transform-origin: 0 50%;
  transition: scale 400ms var(--ease-out); }

.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```

```js
export function setProgress(bar, value) {                    // 0 to 100
  bar.style.setProperty("--p", value / 100);
  bar.setAttribute("aria-valuenow", Math.round(value));
}
```

- Show the indicator only after about 300 ms.
- Use the bar whenever you know the real progress. Never fake it.
- The spokes tick in steps. A smooth rotation looks like a generic spinner.

## 16.10 Glass floating panel

A panel you can throw. It lands in the corner the throw was heading for and keeps the speed of your hand.

```tsx
"use client";
import { useRef } from "react";
import type { KeyboardEvent, ReactNode } from "react";
import { animate, motion, useDragControls, useMotionValue, useReducedMotion } from "motion/react";
import { spring } from "./motion-tokens";

const project = (v: number, d = 0.99) => ((v / 1000) * d) / (1 - d);        // how far a throw would coast
const nearest = (p: number, stops: number[]) => stops.reduce((a, b) => (Math.abs(b - p) < Math.abs(a - p) ? b : a));

export function FloatingPanel({ children }: { children: ReactNode }) {
  const area = useRef<HTMLDivElement>(null);
  const panel = useRef<HTMLDivElement>(null);
  const x = useMotionValue(0);
  const y = useMotionValue(0);
  const controls = useDragControls();
  const reduce = useReducedMotion();
  const dragged = useRef(false);

  const limits = () => {
    const a = area.current!, b = panel.current!;
    return { right: a.clientWidth - b.offsetWidth, bottom: a.clientHeight - b.offsetHeight };
  };
  const moveTo = (tx: number, ty: number, vx = 0, vy = 0) => {
    if (reduce) { x.set(tx); y.set(ty); return; }
    animate(x, tx, { ...spring.flick, velocity: vx });                       // hand the finger's speed to the spring
    animate(y, ty, { ...spring.flick, velocity: vy });
  };
  const release = (vx: number, vy: number) => {
    const { right, bottom } = limits();
    moveTo(nearest(x.get() + project(vx), [0, right]), nearest(y.get() + project(vy), [0, bottom]), vx, vy);
  };
  // The same result without dragging: click the handle to change side, or use the arrow keys
  const onClick = () => {
    if (dragged.current) { dragged.current = false; return; }
    const { right } = limits();
    moveTo(x.get() > right / 2 ? 0 : right, y.get());
  };
  const onKeyDown = (e: KeyboardEvent) => {
    const { right, bottom } = limits();
    const to = { ArrowLeft: [0, y.get()], ArrowRight: [right, y.get()], ArrowUp: [x.get(), 0], ArrowDown: [x.get(), bottom] }[e.key];
    if (to) { e.preventDefault(); moveTo(to[0], to[1]); }
  };

  return (
    <div ref={area} className="dock-area">
      <motion.div ref={panel} className="glass panel" style={{ x, y }}
        drag dragListener={false} dragControls={controls} dragMomentum={false}
        dragConstraints={area} dragElastic={0.18}
        onDragStart={() => { dragged.current = true; }}
        onDragEnd={(_, info) => release(info.velocity.x, info.velocity.y)}
        initial={{ opacity: 0, scale: 0.96 }} animate={{ opacity: 1, scale: 1 }}
        transition={{ scale: spring.surface, opacity: { duration: 0.2 } }}>
        <button type="button" className="panel__grip" aria-label="Move panel" onClick={onClick} onKeyDown={onKeyDown}
          onPointerDown={(e) => { dragged.current = false; controls.start(e); }} />
        {children}
      </motion.div>
    </div>
  );
}
```

```css
.dock-area { position: fixed; inset: 16px; pointer-events: none; z-index: 30; }
.panel { width: 280px; padding: 20px 16px 16px; pointer-events: auto; font-weight: 500; }
.panel__grip { position: absolute; inset: 0 0 auto; width: 100%; height: 28px; border: 0; padding: 0; background: none; cursor: grab; touch-action: none; }
.panel__grip::after { content: ""; position: absolute; top: 8px; left: 50%; width: 36px; height: 5px; border-radius: 99px; background: rgb(0 0 0 / .2); translate: -50% 0; }
.panel__grip:active { cursor: grabbing; }
```

- The landing corner is chosen from where the throw *would* have ended, not from where you let go. This is Apple's method from *Designing Fluid Interfaces*.
- It also moves without dragging: click the handle to change side, or use the arrow keys.
- Use at most one or two real glass surfaces on screen.

## 16.11 The test results

| Example | Checks | What was confirmed |
|---|---|---|
| Button | 6 | Press at .97, 44 px tall, no spinner for short tasks, constant width |
| Toggle | 6 | No overshoot, no jump on a double tap, works with Space. Resized on 1 January 2027: only its geometry and colours were checked again. |
| Modal | 7 | Entrance and exit play, focus returns, can be interrupted |
| Navigation | 7 | Stays centred, reverses half way, Escape works, exact size on return |
| Shared element | 6 | Starts from the card's own position, recovers when closed half way |
| Card | 1 | Shadow and image change, card stays still |
| Showcase | 4 | Correct frame at eight scroll positions, captions only during holds, full cleanup |
| Pages | 2 | The browser ran a real cross-page transition; the image morphed in the single-page version |
| Loader | 1 | Bar width and announced value match |
| Panel | 6 | Docks in the right corner, small drags spring back, click and arrow keys work |

Snippets in the *other* chapters are shorter illustrations. They were not run one by one.
