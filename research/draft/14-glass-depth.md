# 14. Glass and depth effects

## 14.1 When to use glass

**Test:** does something meaningful pass behind it? If not, use a solid surface.

| Use glass on | Never use glass on |
|---|---|
| Floating navigation | Cards in a list |
| Toolbars over content | Tables and forms |
| Controls over photos or video | Page backgrounds |
| Command palettes, popovers | Another glass surface |

One main glass surface per view. On phones, three small ones at most.

## 14.2 Recipes

| Source | Fill | Backdrop filter | Edge | Shadow |
|---|---|---|---|---|
| **apple.com navigation**, light | `rgba(250,250,252,.8)` | `saturate(180%) blur(20px)` | none | none |
| **apple.com navigation**, dark | `rgba(22,22,23,.8)` | same | none | none |
| **DNYX floating nav** | `rgb(255 255 255 / .35)` | `blur(24px) saturate(1.8)` | `1px solid rgb(207 207 207 / .8)` | `0 8px 32px rgb(14 14 14 / .08)` plus two inner highlights |

Apple's and DNYX's values were read from their production code. DNYX's version is much more transparent, which works because very little text sits on it and the page behind is nearly white.

### The MSY glass panel

This thicker panel is the safe choice for text over unknown content. For glass that looks like Apple's, use the recipe in 27.4.

```css
.glass {
  position: relative; isolation: isolate; border-radius: 20px;
  background: rgb(252 252 254 / .72);
  -webkit-backdrop-filter: saturate(180%) blur(24px);
          backdrop-filter: saturate(180%) blur(24px);
  box-shadow:
    inset 0 1px 0 rgb(255 255 255 / .8),      /* light catching the top edge */
    inset 0 -1px 0 rgb(255 255 255 / .25),    /* fainter light at the bottom */
    0 0 0 .5px rgb(0 0 0 / .06),              /* hairline definition */
    0 8px 32px rgb(14 14 14 / .08);           /* soft lift */
}
/* Light travels around the rim: bright top-left, fades, returns bottom-right */
.glass::before {
  content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1px; pointer-events: none;
  background: linear-gradient(135deg, rgb(255 255 255 / .9), rgb(255 255 255 / .16) 45%, rgb(255 255 255 / .55));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
          mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0);
}
[data-theme="dark"] .glass {
  background: rgb(28 28 30 / .72);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / .12), 0 0 0 .5px rgb(255 255 255 / .08), 0 12px 40px rgb(0 0 0 / .4);
}
/* Fallbacks: these are required, not optional */
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) { .glass { background: #f7f7f9; } }
@media (prefers-reduced-transparency: reduce) { .glass { background: #f7f7f9; -webkit-backdrop-filter: none; backdrop-filter: none; } }
@media (prefers-contrast: more) { .glass { background: #fff; border: 1px solid rgb(0 0 0 / .5); } .glass::before { display: none; } }
@media (forced-colors: active) { .glass { background: Canvas; border: 1px solid CanvasText; } }
```

### Text on glass

- Use full-strength text. Show hierarchy with size and weight, **not** grey. One repository author measured grey text over glass on photos at 2.3 to 3.9:1, below the 4.5:1 minimum.
- 16 px or larger, weight 500 or more.
- Over bright media, put a dark layer of about 35% behind clear glass.

## 14.3 Animating glass

Apple's glass does not fade in. It gathers, by changing how much it bends light. The web can approximate that:

1. Animate the surface's opacity and scale, 0.96 to 1.
2. Keep the blur radius **constant**. Animating `backdrop-filter` is expensive.
3. Bring the contents in 40 to 80 ms later.

**Expanding glass, such as a pill becoming a panel:** keep **one** surface for the whole animation, change its width, height and radius, and cross-fade the contents inside it. Do not cross-fade two glass panels. The overlap doubles the blur and flickers.

## 14.4 Real refraction (optional)

True lensing on the web uses an SVG displacement filter inside `backdrop-filter: url(#lens)`.

- **It works only in Chromium browsers.** Safari and Firefox need the plain-blur recipe above.
- Bend only a band of 8 to 20 px at the rim. The centre stays flat.
- Use it on one small element: a floating button, a slider knob, a lens.
- Turn it off on touch devices to save battery.

[jcm-developer/liquid-glass-components](https://github.com/jcm-developer/liquid-glass-components) and [xenitV1/liquid-glass-skill](https://github.com/xenitV1/liquid-glass-skill) are both MIT licensed and explain the maths well.

## 14.5 Glass bugs you will meet

| Problem | Cause | Fix |
|---|---|---|
| Glass suddenly shows nothing behind it | A parent has opacity below 1, a filter, mask or blend mode | Move the glass outside that parent |
| Fixed child scrolls with the panel | `backdrop-filter` makes the element a containing block | Render the child elsewhere |
| Crashes on iPhone | `will-change: backdrop-filter` | Remove it |
| Rounded corners leak blur | Clipping differences in Chromium | Use `mask-image` |
| Looks grey and flat | Nothing colourful behind it, or no saturation | Add `saturate(180%)`, or drop the glass |

## 14.6 Shadows

Real objects cast two shadows: a tight dark one where they touch the surface, and a wide soft one from ambient light. A single blurred shadow always looks artificial.

```css
:root {
  --shadow-rest:  0 0 0 1px rgb(0 0 0 / .05), 0 1px 2px -1px rgb(0 0 0 / .06), 0 2px 4px rgb(0 0 0 / .04);
  --shadow-float: 0 0 0 1px rgb(0 0 0 / .05), 0 2px 6px rgb(0 0 0 / .05), 0 16px 40px -12px rgb(0 0 0 / .14);
  --shadow-modal: 0 0 0 .5px rgb(0 0 0 / .1), 0 2px 8px rgb(0 0 0 / .08), 0 8px 30px rgb(0 0 0 / .14), 0 24px 60px rgb(0 0 0 / .08);
}
```

- **One light direction** for the whole page.
- **Tint** shadows toward the background's colour. Pure black only on dark themes.
- Never combine a 1 px border with a wide soft shadow on one card. Use the 1 px ring inside the shadow instead.
- **In dark mode, higher means lighter.** Raise the surface about 3% in lightness per level in dense tools. Apple takes one bigger step, from black to `#1C1C1E`.
- On marketing pages use almost none. apple.com has nearly no shadows.
- **Animate a shadow by fading a second layer that already has it.** Animating `box-shadow` repaints every frame.

```css
.card { position: relative; box-shadow: var(--shadow-rest); }
.card::after { content: ""; position: absolute; inset: 0; border-radius: inherit; box-shadow: var(--shadow-float);
  opacity: 0; transition: opacity 200ms ease-out; pointer-events: none; }
@media (hover: hover) { .card:hover::after { opacity: 1; } }
```

## 14.7 Corners

- **Inner radius = outer radius − padding.** This is Apple's own rule.
- Four sizes cover most web interfaces: 8 (controls), 12 (menus), 20 (cards and panels), 999 (pills). Current iPhone surfaces are much rounder: 26 for cards, 32 for menus, 34 and up for alerts and sheets (27.7).
- App icons: DNYX uses a radius of about 23% of the side, measured in [the shape morphing video](https://www.youtube.com/watch?v=wNBb8iGc_4E).

## 14.8 Light and gradients

- Think of a gradient as a light source, not decoration: one hue, soft and large, coming from one direction.
- Interpolate in OKLab to avoid muddy middles: `linear-gradient(in oklab, …)`.
- A lit stage behind a product: a radial gradient 50 to 60% wide, centred about 40% down, a few percent lighter than the background.
- A progressive blur under text on a photo looks better than a dark bar. DNYX teaches this for profile cards.

```css
/* Photo fades from sharp to soft and dark, with no visible edge */
.photo-scrim { position: absolute; inset: 50% 0 0; pointer-events: none;
  backdrop-filter: blur(6px); background: linear-gradient(transparent, rgb(0 0 0 / .45));
  -webkit-mask-image: linear-gradient(transparent, #000 60%); mask-image: linear-gradient(transparent, #000 60%); }
```

## 14.9 Depth with 3D transforms

| Setting | Restrained value |
|---|---|
| Perspective | 1000 to 1600 px |
| Hover tilt | 4 to 6° at most, no scale above 1.02 |
| Glare | 12% opacity at most |
| Layer separation | 20, 40 and 60 px |
| On touch | Off |

Track the pointer on a flat wrapper, not on the tilting card. Otherwise the edge moves away from the cursor and the hover flickers. Never tilt text people need to read.
