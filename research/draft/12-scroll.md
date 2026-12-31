# 12. Scroll animation techniques

## 12.1 What Apple does now, and what it avoids

A [dated capture of apple.com product pages](https://github.com/s1gmamale1/apple-design-skills) from May 2026 found that the classic "scroll to scrub a flipbook of frames" hero is mostly the older 2020 to 2022 pattern. The current hero is usually **a video that plays once when it enters the screen**, with a still image before and after. This is second-hand: I read the write-up and did not repeat the capture. My own check of five apple.com pages found no CSS scroll timelines, so their scroll effects run in JavaScript.

The same capture lists what it did **not** find on Apple's pages:

- Forced page-by-page scroll snapping
- Changed scroll speed or direction
- 3D tilt tied to scroll
- Bounce on scroll reveals

**MSY rule:** scroll belongs to the reader. Never take over its speed or direction.

## 12.2 Choosing the technique

| You want | Use | Why |
|---|---|---|
| Something to appear once | `IntersectionObserver` or Motion `whileInView` | Simple, robust, plays at its own speed |
| A progress bar or light parallax | CSS `animation-timeline` | Runs without JavaScript; harmless if unsupported |
| One pinned scene | `position: sticky` plus one progress value | Cheaper and more reliable than JavaScript pinning |
| Several scenes, long choreography, snapping | GSAP ScrollTrigger | Precise timelines and refresh handling |
| Distinct steps | Trigger each step; do not scrub | Readers can stop anywhere and it still looks right |
| A product hero | Play-once video with stills | Lightest, and what Apple currently ships |
| The reader to control an object | Canvas image sequence, scrubbed | Exact and reversible |

## 12.3 Reveal on scroll

| Setting | Restrained default | Source |
|---|---|---|
| Distance | 16 to 24 px up | DNYX's own site uses 16 and 24 |
| Duration | 600 ms | DNYX's site: 600 ms on every section |
| Easing | ease-out | DNYX's site uses `cubic-bezier(0,0,.58,1)` |
| Stagger | 60 to 100 ms, 4 or 5 items at most | DNYX's site: 100 ms across 4 hero items |
| Trigger | When about 15 to 20% is visible | |
| Repeat | Once only | |

```css
/* Enhancement only: without support, the content is simply visible */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 10% cover 35%; }
  }
}
@keyframes rise { from { opacity: 0; translate: 0 24px; } }
```

- `animation-timeline` must come **after** the `animation` shorthand, which resets it.
- Do not reveal every block the same way. A uniform fade-up on everything is the most common sign of a template. Give the headline a distinct entrance, let body text simply be there, and animate only what matters.
- Hide content from JavaScript that is already running, never from the stylesheet. DNYX's own site gets this wrong: the hero ships at `opacity: 0`, so without JavaScript the headline is invisible.

## 12.4 Pinned scenes

**Structure.** Three independent sources agree on the split:

| Phase | Share of the scene | What happens |
|---|---|---|
| Enter | 25 to 30% | The subject arrives |
| **Hold** | 40 to 50% | Nothing moves. People read. |
| Exit | 25 to 30% | It clears or becomes the next scene |

**Length**

| Scene | Scroll length |
|---|---|
| Single idea | 200 to 300vh |
| 3 to 4 beats in one frame | 280 to 400vh |
| Longest useful pin | 300vh, or longer only if every 100vh shows something new |
| Phones, text-led | 60 to 70% of the desktop length |

**Rules**
1. One peak moment per page, at 40 to 70% of the way down. Everything around it stays quiet.
2. Never animate text while someone is reading it. Bring it in, hold it, take it out.
3. Animate the *children* of a pinned element, never the pinned element itself.
4. Show progress inside a long pin, or people think the page is stuck.
5. Never pin pricing, specifications or FAQs.
6. Use `100svh`, not `100vh`, so phone browser bars do not crop the stage.
7. Use `overflow: clip`, not `hidden`. Hidden overflow on a parent disables sticky.

```html
<section class="scene">
  <div class="stage"> <!-- content --> </div>
</section>
```
```css
.scene { height: 300vh; }
.stage { position: sticky; top: 0; height: 100svh; overflow: clip; display: grid; place-items: center; }
@media (prefers-reduced-motion: reduce) { .scene { height: auto; } .stage { position: static; height: auto; } }
```

## 12.5 Smoothing a scrubbed value

Raw scroll arrives in steps, so a scrubbed value needs a little smoothing. Too much and it feels detached.

| Subject | Catch-up time | GSAP `scrub` | Per-frame factor at 60 Hz |
|---|---|---|---|
| Progress bar, wipes | none | `true` | 1 |
| Product image sequence | 80 to 110 ms | 0.3 | 0.18 |
| Text and objects | 130 to 200 ms | 0.5 to 0.6 | 0.08 to 0.12 |
| Heavy camera | about 200 ms | 0.8 to 1 | 0.08 |

- **Smooth once.** If Lenis already smooths the page, set the scene's own smoothing to none. Doubled smoothing is the main cause of a sticky, laggy feel.
- Scrubbed animations use `ease: "none"`. The reader's hand is the easing.
- Make it frame-rate independent: `value += (target - value) * (1 - Math.exp(-9 * dt))`. A fixed `0.1` per frame runs twice as fast on a 120 Hz screen.

## 12.6 Image sequences

| Setting | Value |
|---|---|
| Frames | 48 for a simple turn, 90 to 120 for a premium section |
| Size | 1600 px wide on desktop, 900 px on phones |
| Format | WebP, quality 72 to 78, about 20 to 60 KB per frame |
| Total weight | 3 to 5 MB on desktop, under 1.5 MB on phones |
| Load order | First frame, last frame, then every 32nd, 16th, 8th… |
| Pixel ratio | Cap at 2 |

- Always draw the nearest frame that has loaded, so the canvas is never blank.
- **Decoded memory is the hidden limit.** One 1920 × 1080 frame takes 8.3 MB once decoded, whatever its file size. On weak phones keep only 12 to 15 decoded frames around the current position.
- Make the first frame a normal `<img>` with `fetchpriority="high"`, and swap to the canvas once it has decoded.

A complete implementation is in chapter 16.

## 12.7 Scrubbed video

Smaller than an image sequence, but seeking is slower and Safari is the weakest.

```bash
# desktop: a keyframe every 8 frames, so seeking is quick
ffmpeg -i in.mp4 -an -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p \
  -g 8 -keyint_min 8 -sc_threshold 0 -movflags +faststart out.mp4
# phone: 720p and a keyframe every 4 frames
ffmpeg -i in.mp4 -an -vf "scale=-2:720" -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p \
  -g 4 -keyint_min 4 -sc_threshold 0 -movflags +faststart out-m.mp4
```

- A normal export has a keyframe every 250 frames, which stutters badly when scrubbed.
- Never set `currentTime` while the video is still seeking. Keep only the newest target.
- iPhones will not paint a seeked frame until the video has played once. Play and pause it on first touch, and fall back to stills in Low Power Mode.

## 12.8 Parallax

Keep it small: 40 to 80 px of difference at most, 2 or 3 layers, in one place per page. Set the range to zero under reduced motion.

## 12.9 Smooth scrolling (Lenis)

Lenis makes sense on a cinematic marketing page where the page content and a canvas must move together. It costs a permanent frame loop and changes how every page feels.

**Use it for** launch pages, product stories and portfolios. **Skip it for** dashboards, apps, documentation and anything with nested scrolling. DNYX's own portfolio does not use it.

```js
import Lenis from "lenis";
import "lenis/dist/lenis.css";
gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis({ autoRaf: false, anchors: true });   // lerp 0.1 by default
lenis.on("scroll", ScrollTrigger.update);
const tick = (t) => lenis.raf(t * 1000);                      // GSAP gives seconds, Lenis wants ms
gsap.ticker.add(tick);
// teardown: gsap.ticker.remove(tick); lenis.destroy();
```

> Many guides add `gsap.ticker.lagSmoothing(0)` here. Current Lenis documentation advises against it.

| Symptom | Cause |
|---|---|
| Jitter | Two loops are driving Lenis |
| Barely moves | The `* 1000` is missing |
| Animations fire at the wrong place | No `ScrollTrigger.refresh()` after fonts or images loaded |
| Gets worse after each page change | Missing cleanup |
| Modal will not scroll | Add `data-lenis-prevent` to it |
