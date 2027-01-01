# 13. Typography animation techniques

## 13.1 First, get the still frame right

Animation cannot rescue weak type. If the page looks worse with motion turned off, fix the layout first.

**Not for SF Pro or `system-ui` on Apple devices.** That font has its own tracking, which opens up at large sizes: see 27.3.

| Size | Letter spacing | Line height |
|---|---|---|
| 12 px uppercase labels | +0.03 to +0.04em | 1.0 to 1.2 |
| Up to 20 px | 0 | 1.45 to 1.6 |
| 28 to 40 px | −0.02em | 1.05 to 1.15 |
| 56 to 72 px | −0.03em | 0.95 to 1.05 |
| 88 px and up | −0.04em (never tighter) | 0.9 to 1.0 |

These match DNYX's own website, which uses −0.02em at 28 px, −0.03em at 72 px and −0.04em at 88 px, all in one weight of Instrument Sans.

```css
h1, h2 { text-wrap: balance; font-synthesis: none; }
p      { text-wrap: pretty; }
.num   { font-variant-numeric: tabular-nums; }   /* any number that changes */
```

Do not use `text-wrap: balance` on text you will split into lines. The two fight over where lines break.

## 13.2 Choosing a text animation

| Text | Animate by | Technique |
|---|---|---|
| Hero headline, up to 8 words | Word | Rise and fade, or blur to sharp |
| Large headline, 2 to 4 lines | Line | Masked rise |
| Logo or a single short word | Letter | Hard-step type-on |
| Paragraph | Whole block | Simple fade, or nothing |
| A value that changed | Whole value | Swap with 2 px blur |
| A list of alternatives | Whole word | Roll up |

**Use one style of heading animation per page.** Masked line reveals on every section are now one of the most recognisable signs of generated pages.

## 13.3 Recipes

### Word rise (DNYX's default)
Each word starts lower, smaller and transparent, then settles. In the [title sequence of this video](https://www.youtube.com/watch?v=2_ZEy6Xkx1A) words follow each other by 2 frames (67 ms), rise about 8 to 10 px, and fade over about 200 ms. They also start **blue** and turn black as they land.

```tsx
const words = text.split(" ");
<h1 aria-label={text}>
  {words.map((w, i) => (
    <motion.span key={i} aria-hidden style={{ display: "inline-block", whiteSpace: "pre" }}
      initial={{ opacity: 0, y: 12, color: "var(--accent)" }}
      animate={{ opacity: 1, y: 0, color: "var(--ink)" }}
      transition={{ delay: i * 0.067, y: { type: "spring", visualDuration: 0.4, bounce: 0.1 },
                    opacity: { duration: 0.2 }, color: { duration: 0.35 } }}>
      {w + (i < words.length - 1 ? " " : "")}
    </motion.span>
  ))}
</h1>
```

### Blur to sharp
Used on DNYX's booking page. Opacity 0 to 1 and blur 8 px to 0, 450 ms, 70 ms per word, ease-out. Best for short lines that change in response to a choice.

For a large headline in a film or hero, use the slower blur-slide (recipe O in chapter 20). Keep the blur below about 12% of the letter height, or the words turn into colour blobs.

### Masked line rise
Lines slide up from behind an invisible edge.

```js
gsap.registerPlugin(SplitText);                       // GSAP 3.13 or later
gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", () => {
  SplitText.create(".headline", {
    type: "lines", mask: "lines", autoSplit: true,    // re-splits after fonts load or resize
    onSplit: (self) => gsap.from(self.lines, { yPercent: 110, duration: 0.8, ease: "power4.out", stagger: 0.08 }),
  });
});
```

Tight line heights cut off the bottoms of g, y and p. Add `padding-bottom: .15em; margin-bottom: -.15em` to the mask.

### Accent-letter type-on
From [how to animate text without making it look cheap](https://www.youtube.com/watch?v=f5E_lr2bRcM). Letters appear one at a time with **hard steps**, no fade. The newest letter is in the accent colour and turns black when the next one arrives. About 130 ms per letter, and the word stays centred at every step. Use it once, for a logo or one word.

### Text swap in place
Old text accelerates out, new text decelerates in, same direction, with blur strongest at the swap. Code is in chapter 11.

### Soft wipe
The word is revealed through a mask with a **blurred** edge. It looks far more expensive than a hard-edged wipe.

```css
.wipe { -webkit-mask-image: linear-gradient(90deg, #000 40%, transparent 60%); mask-image: linear-gradient(90deg, #000 40%, transparent 60%);
  -webkit-mask-size: 250% 100%; mask-size: 250% 100%;
  -webkit-mask-position: 100% 0; mask-position: 100% 0; animation: wipe 900ms cubic-bezier(.6,0,.4,1) forwards; }
@keyframes wipe { to { -webkit-mask-position: 0% 0; mask-position: 0% 0; } }
```

### Changing numbers
- Always use tabular figures, so digits do not jitter.
- Small change: 150 to 200 ms swap with 4 px of travel. Up if rising, down if falling.
- Big reveal: count up once over 1.2 to 1.8 s with a strong ease-out, starting when visible.
- Announce only the final value to screen readers.

## 13.4 Colour as a sign of motion

This is one of DNYX's most distinctive habits. The accent colour appears on text **only while it is moving**, and the text lands in neutral black. Colour marks change, not importance. On the web, animate `color` over 300 to 400 ms as the word settles.

## 13.5 Layout and reflow

- When text changes a button's width, animate the width (240 ms) and cross-fade the label.
- Use `layout="position"` so text moves without stretching.
- Do not animate `font-size`. Cross-fade between two sizes, or scale a wrapper briefly.
- Do not animate `letter-spacing` on long text. It re-lays the text out every frame.
- Changing `font-weight` smoothly needs a variable font, and it shifts neighbours. Reserve the bold width first.

## 13.6 Accessibility for animated text

1. The full sentence must exist once for screen readers. Put `aria-label` on the heading and `aria-hidden="true"` on the pieces.
2. `aria-label` is reliable on headings and links. On a plain `div`, add a visually hidden copy instead.
3. GSAP SplitText does this for you by default.
4. Wait for `document.fonts.ready` before splitting by line.
5. Split with `Intl.Segmenter` for languages without spaces, and for emoji.
6. Under reduced motion show the final text at once.
7. Never leave text at `opacity: 0` if JavaScript fails.
