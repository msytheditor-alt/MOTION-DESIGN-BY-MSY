# 27. APPLE UI KIT: current iPhone interface

Use this chapter to design or animate anything that should look like a current iPhone app: app screens, websites in that style, and interface scenes in videos. Chapters 3 and 6 explain *why* Apple moves things the way it does. This one gives the parts and their sizes.

## 27.1 Where this comes from, and how sure it is

Studied on 1 January 2027 from Apple's public [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines): 47 component pages read, their pictures viewed and measured, and 11 of Apple's symbol videos measured frame by frame.

| Label | Meaning |
|---|---|
| **Apple** | Written by Apple |
| **Measured** | Read from Apple's pictures or videos. Good to about 1 or 2 points. |
| **Estimate** | Measured from a drawing, or fitted by eye. Use it as a starting point. |
| **MSY** | Our own choice. Apple publishes nothing. |

- **This is not Apple's iOS 27 design kit.** That kit (Figma or Sketch) was not opened, and no page read here names iOS 27. Call it "current", not "iOS 27".
- A separate check repeated 43 of the values against Apple's text and pictures. Errors it found are corrected here. The symbol timings in 27.9 were measured once and not double-checked.
- Pages on tab bars, menus, widgets, Live Activities and app icons were updated in 2026. Glass, colour, type, toolbars and sheets date from 2025 to March 2026. Toggles, alerts, sliders, pickers, lists and notifications have older text, from 2022 to 2024. Check those against the kit if you get it.
- Sizes are in points. On the web, 1 pt = 1 CSS px. In a 1920 × 1080 video, choose a scale for the phone and multiply everything by it, hairlines included.
- Apple publishes **no durations, curves or blur values** for these parts.
- Apple's fonts, symbols and kits have their own licence terms, which were not checked here. Read them before public or client work. Apple's typography page says not to embed its system fonts in an app or game.

**Which style wins?** For interfaces people use, follow this chapter. For films, DNYX still leads (chapter 4): off-white stages, and colour mainly while something moves. Apple uses pure white and pure black, and keeps the accent on the main action at rest.

## 27.2 Colour

**Apple**, all values sRGB. First value light, second dark.

```css
:root {
  color-scheme: light dark;
  --ios-red:    light-dark(#FF383C, #FF4245); --ios-orange: light-dark(#FF8D28, #FF9230);
  --ios-yellow: light-dark(#FFCC00, #FFD600); --ios-green:  light-dark(#34C759, #30D158);
  --ios-mint:   light-dark(#00C8B3, #00DAC3); --ios-teal:   light-dark(#00C3D0, #00D2E0);
  --ios-cyan:   light-dark(#00C0E8, #3CD3FE); --ios-blue:   light-dark(#0088FF, #0091FF);
  --ios-indigo: light-dark(#6155F5, #6D7CFF); --ios-purple: light-dark(#CB30E0, #DB34F2);
  --ios-pink:   light-dark(#FF2D55, #FF375F); --ios-brown:  light-dark(#AC7F5E, #B78A66);
  --ios-gray:   light-dark(#8E8E93, #8E8E93); --ios-gray-2: light-dark(#AEAEB2, #636366);
  --ios-gray-3: light-dark(#C7C7CC, #48484A); --ios-gray-4: light-dark(#D1D1D6, #3A3A3C);
  --ios-gray-5: light-dark(#E5E5EA, #2C2C2E); --ios-gray-6: light-dark(#F2F2F7, #1C1C1E);

  /* Roles. Apple names these jobs but prints no values: measured from its pictures */
  --bg:         light-dark(#FFFFFF, #000000);
  --bg-grouped: light-dark(#F2F2F7, #000000);
  --bg-card:    light-dark(#FFFFFF, #1C1C1E);          /* also sheets in dark mode */
  --label:      light-dark(#000000, #FFFFFF);
  --label-2:    light-dark(rgb(60 60 67 / .6),  rgb(235 235 245 / .6));
  --label-3:    light-dark(rgb(60 60 67 / .3),  rgb(235 235 245 / .3));
  --separator:  light-dark(#C6C6C8, #38383A);
  --accent-text: light-dark(#1E6EF4, #0091FF);         /* MSY: the blue that is readable as small text */
}
```

- **Grey text is see-through black or white**, not a fixed grey. That is why it suits any background.
- **Dark mode has two levels:** black at the back, `#1C1C1E` for anything raised.
- **On the web, some of Apple's pairs fail the 4.5:1 rule for text.** White on light-mode blue is 3.5:1, so use `#1E6EF4` behind small white labels. Red text on a grey button is about 2.9:1, so go darker, such as `#C41226`. Switch colours are faint too, so never let colour be the only sign of state.
- One accent per screen: the main action and the selected tab. Red means destructive and nothing else.
- Some of Apple's own pictures still show an older blue, `#007AFF`. Use the table.
- For `prefers-contrast: more`, Apple publishes darker and lighter versions of every hue. Blue becomes `#1E6EF4` and `#5CB8FF`.

## 27.3 Type and layout

iPhone text styles at the default size (**Apple**).

| Style | Size / line | Weight | Tracking |
|---|---|---|---|
| Large Title | 34 / 41 | Regular, bold when stressed | +0.012em |
| Title 1 | 28 / 34 | Regular, bold | +0.014em |
| Title 2 | 22 / 28 | Regular, bold | −0.012em |
| Title 3 | 20 / 25 | Regular, semibold | −0.023em |
| Headline | 17 / 22 | Semibold | −0.026em |
| Body | 17 / 22 | Regular, semibold | −0.026em |
| Callout | 16 / 21 | Regular, semibold | −0.020em |
| Subhead | 15 / 20 | Regular, semibold | −0.016em |
| Footnote | 13 / 18 | Regular, semibold | −0.006em |
| Caption 1 / 2 | 12 / 16, 11 / 13 | Regular, semibold | 0, +0.006em |

- **This tracking belongs to SF Pro only.** It opens up again above 24 pt. For Inter, Instrument Sans and similar fonts use the table in 13.1.
- Smallest text: 11 pt. Touch target: 44 × 44 pt, never under 28 × 28 (**Apple**).
- Side margins of 16 pt (**Measured**).
- When people enlarge text, body text grows about three times and large titles less than twice. Let small text grow more than big text.
- **For full-screen video:** Apple's TV layout is drawn at 1920 × 1080. Keep 60 px clear at the top and bottom and 80 px at the sides, with no text under 23 px (**Apple**, tvOS).

## 27.4 Liquid Glass

Two kinds. **Regular** for bars, buttons and menus. **Clear** only over photos or video.

What the pictures show (**Measured**):

- **Light runs along the top and bottom edges** of regular glass. Only clear glass is lit corner to corner.
- A hair-thin darker line surrounds it, strongest at the left and right ends.
- **Small glass has no clear shadow. Large glass does:** menus, alerts and sheets cast a soft, wide one.
- Over light content, small glass is a thin pale veil with strong colour behind it. Panels that carry text are much more solid. Over dark content it is nearly solid, and a little lighter than the surface under it.
- **Tinted glass** is the exact accent in the middle with a thin lighter rim.

```css
/* Estimate, fitted to Apple's pictures, rendered in Chrome and compared by eye. Needs the .glass base and ::before mask from 14.2 */
.glass.apple {
  --veil: rgb(240 240 240 / .55); --hair: rgb(0 0 0 / .28); --glow: transparent;
  --rim: linear-gradient(180deg, rgb(255 255 255 / .5), transparent 28% 72%, rgb(255 255 255 / .8));
  background: var(--veil);
  -webkit-backdrop-filter: blur(13px) saturate(200%); backdrop-filter: blur(13px) saturate(200%);
  box-shadow: 0 0 0 .5px var(--hair), inset 0 0 6px var(--glow);
}
.glass.apple::before { background: var(--rim); }
[data-theme="dark"] .glass.apple {
  --veil: rgb(28 29 38 / .88); --hair: rgb(0 0 0 / .5); --glow: rgb(255 255 255 / .1);
  --rim: linear-gradient(180deg, rgb(255 255 255 / .44), rgb(255 255 255 / .2) 28% 72%, rgb(255 255 255 / .33));
}
/* Menus, alerts, sheets: more solid, with a shadow (MSY shadow values) */
.glass.apple.panel { --veil: rgb(240 240 240 / .86); box-shadow: 0 0 0 .5px var(--hair), 0 12px 48px rgb(0 0 0 / .18); }
[data-theme="dark"] .glass.apple.panel { --veil: rgb(28 29 38 / .92); }
.glass.apple.clear {
  --veil: rgb(255 255 255 / .05); --hair: transparent;
  --rim: linear-gradient(135deg, rgb(255 255 255 / .7), transparent 35% 65%, rgb(255 255 255 / .55));
  -webkit-backdrop-filter: blur(2px); backdrop-filter: blur(2px);
}
```

- **Apple's glass adapts to what is behind it. CSS does not.** Use the .55 veil only for small controls over content you know is light. Anything with text gets `.panel`, or the thicker recipe in 14.2.
- Keep the fallbacks for reduced transparency and contrast in 14.2, and give them a dark version.
- In a video, copy the background into the shape, blur it about 13 pt, double its saturation, add the veil, then the hairline and rim.

## 27.5 Bars and navigation

| Part | Size | Evidence |
|---|---|---|
| Top toolbar button | 44 pt, about 16 pt from the side | Measured |
| Bottom toolbar | 48 pt high | Measured |
| Tab bar | Floating capsule, about 62 pt high | Measured |
| Tab bar inset | About 27 pt from sides and bottom | Estimate |
| Tab bar icon and label | 20 to 24 pt, 10 to 11 pt. On the web use 11 or more. | Estimate |
| Shrunk tab bar | 51 pt high, 20 pt from the edges | Estimate |

- **Group by meaning:** leading, centre, trailing. Three groups at most. Text and icon buttons never share one capsule.
- Use symbols for common actions. Only the primary action gets a filled, tinted background, and it sits at the trailing end.
- The bar floats and content runs underneath. A soft blur fades the content near the bar. A harder style with a visible edge exists for dense screens.
- **When the tab bar shrinks on scroll,** the current tab becomes a circle, search becomes a second circle, and an accessory such as a mini player drops between them. Apple's page describes this only for bars with an accessory, and says it returns when a tab is tapped or the view reaches the top. An Apple talk describes it returning on scroll up (6.6). Pick one and keep it.
- **Motion (MSY):** one surface changes shape with the `morph` spring; labels fade out in 120 ms first.

## 27.6 Controls

| Part | Size | Evidence |
|---|---|---|
| Switch track | 64 × 28 pt | Measured |
| Switch knob | 39 × 24 pt capsule, 2 pt gap, 21 pt travel, no shadow at rest | Measured |
| Switch off | `#E4E4E4` light, `#2E2E30` dark | Measured |
| Alert button | 48 pt capsule, 12 pt apart | Measured |
| Segmented control in content | 28 or 32 pt high | Measured |

- **The switch in 16.2 uses these sizes now.** The old 51 × 31 switch with a round knob is the previous design.
- While held, the knob turns into clear glass and grows slightly. The size of that growth is ours (**MSY**).
- **Delete is red text on a grey capsule,** not a red button.
- **Loading button:** Apple keeps the label, adds a spinner beside it and lets the button widen. Use that when the wait needs words. Use the fixed-width version in 16.1 where nothing around it may move.
- Buttons on glass are capsules. Square corners look out of date here.

## 27.7 Sheets, alerts and menus

| Part | Size | Evidence |
|---|---|---|
| Half-height sheet | About 52% of the screen, floating 6 pt from the edges, corners 34 pt top and 56 pt bottom | Measured |
| Full sheet | About 93%, touches the edges, top corners 38 pt | Measured |
| Grabber | 38 × 5 pt | Measured |
| Dimming | 20% black in light mode, about 48% in dark | Measured |
| Alert | 300 pt wide, 34 pt corners, text left-aligned, buttons side by side | Measured |
| Menu | About 255 pt wide, corners about 32 pt, rows 44 to 45 pt | Measured |
| List | 52 to 54 pt rows, cards with 26 pt corners, 16 pt from the sides | Measured |
| Keyboard | About 340 pt high, keys about 33 × 44 pt | Estimate |

- **A sheet changes as it rises.** At half height it is a floating glass panel. At full height it meets the edges and turns solid. This is a beautiful move for a video: inset, corners and opacity change together on one spring.
- **Sheet buttons:** Cancel or Back on the leading side, Done on the trailing side and grey until ready. Never Done alone.
- **Action sheets and menus open on the button that was pressed,** covering it. The menu looks like the button grown larger, so use the container morph in 11.2. That reading comes from still pictures.
- **Menu order:** most used first, related items together, destructive last in red. Icons on the leading side for a whole group or for none. No lines between rows, only between groups. Menu items do not stagger.
- **List separators** start under the text, not under the icon.
- The return key turns blue only when it performs an action, such as Send.

## 27.8 Dynamic Island

Sizes on a 393 × 852 pt screen.

| State | Size | Evidence |
|---|---|---|
| Compact | One piece each side of the camera, 52.33 × 36.67 pt | Apple |
| Minimal | 36.67 to 45 × 36.67 pt | Apple |
| Expanded | 371 × 84 to 160 pt | Apple |
| Camera area between the two pieces | About 126 pt | Estimate |
| Gap to the top and sides | About 11 pt | Apple widths, calculated |
| Corner, compact to expanded | 18 pt to about 48 pt | Estimate |

**Rules for animating it**

1. **The camera and the top edge never move.** It grows sideways and down. Never scale it from the centre.
2. **It stays black.** Only the contents have colour.
3. Width, height and corner change together on one spring. Contents follow one or two frames later (4.5, technique 14).
4. **What exists in both states travels** to its new place. Only new items fade in.
5. Use the `morph` spring. `morph-pop` pushes the sides past the screen edge.
6. With two activities, one stays attached and a small circle separates to the side, so the shape is no longer centred.
7. Apple limits Live Activity and widget animations to 2 seconds.

```tsx
{/* MSY. Not run in the test suite. Anchored to the top, so it only grows down and out */}
<motion.div layout style={{ position: "absolute", top: 11, left: "50%", x: "-50%", background: "#000", overflow: "hidden",
  width: open ? 371 : 231, height: open ? 160 : 36.67, borderRadius: open ? 48 : 18.33 }}
  transition={{ type: "spring", stiffness: 210, damping: 21 }} />
```

**Widgets:** 16 pt margins, 11 pt minimum text, corners about 16% of the small widget's side (**Measured**). The layout stays the same in full colour, clear and tinted looks.

## 27.9 Icons and symbol animation

**App icons:** draw on a 1024 px square and let the system cut the corner. The real corner is not a circle: it spreads over roughly a quarter of the side and eases in, so a plain `border-radius` looks slightly wrong in close-up. Six looks exist: default, dark, clear and tinted, the last two in light and dark.

**Apple's symbol animations, measured.** Videos at 60 fps, accurate to about 2 frames. These are the only real Apple timings in this chapter.

| Animation | What happens | Time | Use it for |
|---|---|---|---|
| **Appear** | Scales from about 50% and fades in, no overshoot | 200 to 250 ms | Something arrives |
| **Disappear** | The reverse | 170 ms | Something leaves |
| **Bounce up** | 1 → 1.26 → 0.91 → 1, peak at 200 ms | 630 to 680 ms | An action worked |
| **Bounce down** | 1 → 0.76 → 1.12 → 1 | 630 to 670 ms | Same, pressed feeling |
| **Scale** | To 1.25, or to 0.5, and stays | 220 to 250 ms | Selected |
| **Replace** | Old grows to about 1.2 and fades; new grows from about half size. Layers leave slightly apart. | 400 to 500 ms | Play to pause |
| **Magic Replace** | The shared part stays. Only the badge shrinks to half, swaps at its smallest, and returns | Swap at about 220 ms, settled by 700 ms | On and off states |
| **Wiggle** | Side to side, along an arrow, or turning | 900 ms | Look here |
| **Pulse** | Opacity only | 1 or 2 s per cycle | Working |
| **Breathe** | Size to 1.19 while opacity falls to about 37% | 3 s per cycle | Recording, live |
| **Variable colour** | Layers light one after another | 1.3 s, then 0.35 s rest | Connecting |
| **Rotate** | One full turn, or only the moving part | 1.7 to 1.85 s | Syncing |

- **Magic Replace is the idea to steal:** keep what two icons share and animate only the difference.
- These bounces are for a small glyph after a result. The button around it still does not bounce (3.2).
- Under reduced motion, replace all of them with a 150 ms fade.

## 27.10 Checklist for an Apple-style screen

- [ ] Glass only on bars, buttons and menus. Cards and lists are solid.
- [ ] Rim light at the top and bottom, and something colourful behind the glass
- [ ] Capsule buttons, and corners that fit inside each other (inner radius = outer − gap)
- [ ] One accent, on one action
- [ ] Buttons and rows use `min-height`, so larger text still fits
- [ ] Every movement has a reduced-motion version
- [ ] Body text at 17 pt, nothing under 11 pt, targets of 44 pt
- [ ] Both light and dark checked, with raised surfaces lighter in dark mode
- [ ] Menus and action sheets open from their button
- [ ] No Apple logo, product artwork or system font used without checking its licence
