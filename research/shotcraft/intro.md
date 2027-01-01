# 26. VIDEO SHOTCRAFT — MASTER MOTION REFERENCE

A searchable catalogue of every style in [Video ShotCraft](https://vincentwei1021.github.io/video-shotcraft/) ([source code](https://github.com/Vincentwei1021/video-shotcraft), Apache-2.0, version 7c8f06b). Describe an effect in ordinary words, find its official ID here, then rebuild it in Remotion or HyperFrames.

**The IDs are official names. Never rename, translate or "improve" them.**

## 26.1 What is in it

| | Count |
|---|---|
| Recipe cards (one instruction file each) | **124** |
| Styles, each with its own ID and preview clip | **150** |
| Categories | 10 |

The two numbers differ because 105 cards hold one style, 12 hold two and 7 hold three (105 + 24 + 21 = 150). For a multi-style card the style ID is not the file name: `flash-cut` lives in the card `shot-transitions`. The links below already go to the right file.

@@COVERAGE@@

## 26.2 From a request to a finished shot

For a whole video, start with 26.6: how many styles to use, and the scene plan to get approved. Then do this for each style:

1. **Find the ID.** If the user names one, use exactly that. If they describe an effect, search 26.4, then 26.5 when several fit. Say which ID you chose and why in one line. If nothing fits well, say so and name the nearest.
2. **Read its entry** in the catalogue, then open the original recipe and the demo code through the links. Recipes are written mostly in Chinese. When recipe and code disagree, **the code has the true values**.
3. **Check what it needs** ("Needs" in each entry): a screenshot, SVG paths, a font, `@remotion/motion-blur`, a shared helper file. Get those before writing code.
4. **Look at the project.** Its size, frame rate, fonts, colours and existing components decide the details. Convert frames: `new = recipe frames × project fps ÷ 30`.
5. **Rebuild the idea, not the file.** Keep the mechanism, the order and the ratios. Replace demo content, colours, glow and brand marks.
6. **Tone it.** Calm styles can be used as they are. "Adapt" means lower the overshoot and glow first. "Loud" styles are only for when the user asks for them (chapter 25 still applies).
7. **Render and look.** Make stills at the start, the fastest frame, the landing and the last frame. Fix, then render the whole shot.

**Licence.** Apache-2.0 allows reuse of the code, with its licence notice kept. The ShotCraft logo, name and sample copy belong to the project: replace them.

## 26.3 Rebuilding in Remotion and HyperFrames

### The rule behind every recipe

Every value is a **pure function of the frame**. No CSS transitions, no `Date`, no `Math.random()`, no timers. Otherwise frames render differently each time.

### The parts the demos share

| Helper file in the repository | What it gives you | Do you need it? |
|---|---|---|
| `demos/_fixtures/Polish.tsx` | Eases, `ramp`, `mix`, `velocity`, speed-based blur, two-layer shadow, grain, vignette | Used by nearly every demo. The ten lines below replace most of it. |
| `demos/_fixtures/Look.tsx` | Eight colour looks, type scale, stage, text reveal, sheen | Use your own brand instead |
| `demos/_fixtures/Brand.tsx` | ShotCraft's logo and slogans | **Always replace** |
| `demos/_fixtures/Fixtures.tsx` | A made-up dashboard | Replace with the real product |
| `demos/_fixtures/Motion.tsx` | Older demos drawn at 480 × 270 | Multiply its pixel values by 4 for 1920 × 1080 |
| `demos/_fixtures/PageCam2D.tsx` | A camera over a flat page | Useful for screenshots of long pages |

Only four demos use an extra package, `@remotion/motion-blur`. Everything else is React, Remotion, CSS 3D and SVG.

```tsx
const ramp = (f: number, start: number, dur: number, easing = Easing.bezier(0.22, 1, 0.36, 1)) =>
  interpolate(f, [start, start + dur], [0, 1], { easing, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const speed = (fn: (f: number) => number, f: number) => fn(f + 0.5) - fn(f - 0.5);   // feeds blur
const zoom = (a: number, b: number, t: number) => Math.exp(mix(Math.log(a), Math.log(b), t)); // even zoom to the eye
```

### Shared mechanisms

| Mechanism | How it is built | Example IDs |
|---|---|---|
| Camera over a page | One parent holds the page; move and scale the parent. Interpolate the *target's screen position*, not the camera centre. | `crash-zoom-punch`, `crane-rise-reveal`, `spotlight-hero-card` |
| Depth without a 3D library | `s = P / (P - z)` for each item, or CSS `perspective` with `translateZ` | `flying-words`, `carousel-3d`, `multiplane` |
| Mask opening | `clip-path`, `mask-image` or an SVG mask whose size follows one progress value | `text-as-mask`, `mask-wipe`, `circle-match-iris` |
| Drawing a line | `pathLength={1}` with `strokeDasharray` and `strokeDashoffset` | `draw-svg-trace`, `letterspace-materialize` |
| Hidden cut | Swap scenes on the frame that is covered or fastest | `invisible-cut`, `whip-pan`, `flash-cut` |
| Speed blur | Blur from the measured speed of the move, so it is zero at rest | `blur-slide`, `whip-pan` |
| Travelling light | Position moves **linearly**; never ease a light | `sheen-sweep`, `corner-spotlight-reveal` |
| Overshoot and settle | A damped spring, or `1 + a·e^(−t/τ)·cos(ωt)` after the landing frame | `crash-zoom-punch`, `card-stack` |

### The same recipe in HyperFrames

HyperFrames renders an HTML page by moving a paused GSAP timeline to each frame. **Tested:** the three-shot example below was rebuilt in HyperFrames 0.10.82 and rendered at 1280 × 720, 30 fps, 240 frames, then checked as frame sheets on 31 December 2026. The full source is `@@HFPATH@@`.

| Remotion | HyperFrames |
|---|---|
| `useCurrentFrame()` | The time HyperFrames seeks to. Seconds = recipe frames ÷ 30. |
| `ramp(f, 12, 22, ease)` | `tl.fromTo(el, from, { ...to, duration: 22/30, ease }, 12/30)` |
| `<Sequence from={68}>` | A position on the timeline: `68/30` |
| `Easing.bezier(a, b, c, d)` | GSAP `CustomEase`, or a plain function passed as `ease` (see `bezier()` in the example), which needs no plugin |
| Per-frame maths, such as a word tunnel or a crash-zoom camera | A `draw(time)` function called from the `hf-seek` event with `event.detail.time` |

```js
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });          // never let it play by itself
tl.fromTo(".word", { y: "0.38em", opacity: 0, filter: "blur(.1em)" },
  { y: 0, opacity: 1, filter: "blur(0px)", duration: 22 / 30, stagger: 4 / 30, ease: "power4.out" }, 0);
window.__timelines["main"] = tl;                     // same name as data-composition-id
window.addEventListener("hf-seek", (e) => draw(Number(e.detail?.time) || 0)); // per-frame maths
```

**Four things that went wrong in the test, and the fix for each**

| Problem | Cause | Fix |
|---|---|---|
| A line drawn with `strokeDashoffset` jumps or never moves | GSAP rounds pixel values to whole numbers, so 0 to -1 has no steps in between | Use `pathLength="1000"` and dash values to match (`160 840`, offset 0 to -1000), or set `autoRound: false`. In Remotion, `pathLength={1}` is fine. |
| The render stalled ("capture_streaming stalled") | A 7000 × 7000 px darkening layer that the camera also scaled up, on a busy laptop | Make the layer only as large as the camera can see (1956 × 1426 here). The next render finished. |
| Segoe UI came out as Roboto | HyperFrames replaces some system fonts with its own (its code maps `segoe ui` to `roboto`) | Ship the font file with the project and load it with `@font-face` |
| Two moves on one element fight each other | The timeline and `draw()` both write `transform` | Give each element one owner. In the example the timeline moves the cards and `draw()` moves the page that holds them. |

Choose **Remotion** when the shot depends on per-item maths, data or reusable React components. Choose **HyperFrames** when it is mostly HTML, GSAP or Three.js.

### In MSY's own toolkit

On MSY's PC, the `CLAUDE SKILLS` folder holds a Remotion project (`projects/remotion-starter`) and HyperFrames (`toolkit.cmd` makes its command available). They are not part of the GitHub repository; anywhere else, use your own Remotion project. Add each shot as a component in `src`, register it in `Root.tsx`, then:

```powershell
cd projects\remotion-starter
npx.cmd remotion still MyShot "..\..\outputs\check.png" --frame=33           # look at one moment first
npx.cmd remotion render MyShot "..\..\outputs\draft.mp4" --scale=0.5          # fast draft
```

@@EXAMPLE@@
