# 15. Product showcase animation techniques

This is where the cinematic lane belongs. Two kinds of product need two approaches.

| Product | Show it by | Main reference |
|---|---|---|
| **Software** | Rebuilding its interface large and animating one task | DNYX Studios |
| **Physical object** | Light, camera, and opening or turning it | Apple product pages |

## 15.1 Plan it like a film

Fill this in before writing code.

| Field | Example |
|---|---|
| One sentence the viewer should believe | "It writes the brief for me." |
| Beats (3 to 5) | Problem, action, result, name |
| The one peak moment | The brief assembling itself |
| What carries over between beats | The input bar becomes the document |
| Motion family | Morph and slow push. Nothing else. |
| Still version | The finished document |

- **Exactly one peak.** If everything is special, nothing is.
- DNYX's stated aim for the [Nectar launch video](https://www.dnyxstudios.com/works/nectar-mcp-launch-video/) was flow: each sequence carries into the next without a visible seam. For the [Base44 explainer](https://www.dnyxstudios.com/works/base44-explainer/) it was a story rather than a list of features.

## 15.2 Showing software: the DNYX method

1. **Rebuild the interface; do not record the screen.** Draw it cleanly and remove everything not needed for this one task.
2. **Enlarge what matters.** One card or one input can fill the frame.
3. **Follow one task from start to finish.** Type, click, result.
4. **Let the action move the camera.** The camera follows the cursor or the active element.
5. **Morph between steps** instead of cutting.
6. **Keep the frame slightly alive.** A slow 1 to 2.5% push during holds.

### Camera over an interface

Put the whole interface in one group and move the group. Use one wrapper for each camera job, so the movements never compete. DNYX calls these nulls: *"Every null does one job and has overlapping key frames. That's pretty much the whole system."*

```html
<div class="stage">          <!-- perspective: 1400px; overflow: clip -->
  <div class="cam-enter">    <!-- arrives:        --cine-enter, 900ms -->
    <div class="cam-zoom">   <!-- pushes in:      --cine-drift, 1200ms -->
      <div class="cam-drift"><!-- slow 1–2% creep, linear, for the whole hold -->
        <div class="ui"> … </div>
      </div>
    </div>
  </div>
</div>
```

```js
// Frame any point (x, y) of the interface at a given zoom, centred on (cx, cy)
const look = (x, y, s, cx, cy) => `translate(${cx - x * s}px, ${cy - y * s}px) scale(${s})`;
```

| Camera move | Value |
|---|---|
| Push in | 1.3 to 1.5×, 600 to 900 ms on the web |
| Pull back | 1.3×, similar time |
| Hold | At least 1.2 s after any change people must read |
| Drift during a hold | 1 to 2.5% in total |
| Tilted plane | 8 to 20°, perspective 1200 to 1600 px |

Never pan and zoom hard at the same time.

### Clicks and cursors in demos

- The cursor leads, and the camera follows about 70 ms later.
- The camera stops **before** the click.
- The cursor shrinks to about 0.85 on press and springs back.
- The result appears 100 to 170 ms after the press. With no gap, viewers miss the cause. With too long a gap, it looks broken.
- Fake cursors belong in videos and demos, never over a real, usable interface.

### Typing

- 60 to 120 ms per character with small irregularities and a pause between words.
- The caret stays solid while typing and blinks only when idle.
- If the box grows with the text, the caret and icons move with it.

## 15.3 Showing a physical product

### Which medium?

| Need | Use |
|---|---|
| One impressive moment | A video that plays once, with stills before and after |
| The reader scrubs through it | An image sequence on canvas |
| The visitor turns or configures it | Real-time 3D |
| It just needs to be present | One excellent still with a transparent background |

### Play-once hero video

```js
const v = document.querySelector(".hero video");    // muted playsinline preload="none" data-src poster
const still = matchMedia("(prefers-reduced-motion: reduce)").matches || navigator.connection?.saveData;
if (!still) {
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); v.src = v.dataset.src; v.load(); } },
    { rootMargin: "100% 0px" }).observe(v);          // start loading about one screen early
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); v.play().catch(() => {}); } },
    { threshold: 0.4 }).observe(v);                  // if play is refused, the poster stays
}
```

### Light and lens

| Setting | Value |
|---|---|
| Lens (field of view) | 20 to 38°. Wide lenses make products look like toys. |
| Main light | 25 to 55° up, 30 to 60° to the side |
| Fill light | 15 to 35% of the main light |
| Rim light | Behind, 120 to 160° round, just enough to separate the edge |
| Resting pose | Three-quarter view, not dead centre |
| Tone mapping | Neutral when brand colour matters, AgX for dark cinematic shots |
| Bloom | 0.12 to 0.22 at most |

**Use light as the reveal.** A slow highlight travelling across a dark product is more premium than spinning it. The product should *do* something: open, fill, unfold. Rotating on its own is not a story.

### Four-state scroll showcase

| State | Scroll | What happens |
|---|---|---|
| 1. Closed | 0 to 15% | Product at rest, headline |
| 2. Turned | 15 to 45% | Moves, then holds for the caption |
| 3. Open | 45 to 75% | The peak, then holds |
| 4. Detail | 75 to 100% | Moves closer, leads into the next section |

Use 400 to 500vh on desktop and 300 to 350vh on phones. Captions are real HTML and stay still while they are read. The complete code is in chapter 16.

## 15.4 A launch page that works

| Section | Lane | Motion |
|---|---|---|
| Navigation | Interface | Morphs to a floating pill after 16 px |
| Hero | Cinematic | Words rise 80 to 100 ms apart, then the product arrives |
| One proof line | Interface | A number counts up once |
| Showcase | **Cinematic: the peak** | One pinned scene |
| Features | Interface | Simple 600 ms reveals |
| Quotes, prices, questions | None | They simply appear |
| Final call to action | Interface | Button press and hover only |

Text should be readable within 1.2 s of loading, and the main button usable straight away.

## 15.5 Mistakes that make a showcase look cheap

- Coloured glow behind the product or window
- Constant spinning or floating
- A device mock-up with tiny, unreadable interface
- Every feature getting its own pinned scene
- Motion that continues while people are reading
- Hard zooms and shakes. They can make viewers feel sick.
- A loading screen before anything is visible

## 15.6 Checklist for a product film

For a launch video in the DNYX style, made in After Effects or in code. The structure comes from [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft); the notes on MSY's taste are `MSY synthesis`.

**Before any motion**

- [ ] Collect the product's real fonts, colours, spacing and page states.
- [ ] Show the direction as **2 or 3 still frames**, not as a rendered video.
- [ ] Give each feature one shot. A technique leads only once in the whole film. Section 26.6 says how many styles suit each length.
- [ ] Choose one motion voice from the table below and keep it throughout.

| Brand character | Main duration | Arriving curve | Overshoot |
|---|---|---|---|
| **Refined, high-end** (MSY hero moments) | 1600 ms | `(.4, 0, .6, 1)` | 2% at most |
| **Professional, trusted** (MSY interface shots) | 700 ms | `(0, 0, .2, 1)` | None |
| Calm, caring | 1400 ms | Symmetric ease-in-out | None |
| Friendly small business | 870 ms | `(.25, .46, .45, .94)` | 4% |

The source also lists energetic and playful voices with 8 to 12% overshoot. They don't suit MSY.

**Pacing for a 30 to 60 second film**

| Part | Share of the film | Energy |
|---|---|---|
| Opening | 8 to 12% | Low |
| One hero object, one full action of 3 s or more | 12 to 15% | Slowest and most beautiful |
| Features | 55 to 65% | Climbing; busy and steady shots alternate |
| Close | 13 to 16% | The peak |

- [ ] After every one or two feature shots, add a **breathing card** of about 1.8 s: a few words on an empty stage.
- [ ] Set the rests first and the movement second: the logo stays at least 1 s, a group of arriving items 0.5 s, key information 0.7 to 1 s.
- [ ] Something is visible within the first three frames of every shot.
- [ ] The last frame would work as a poster.
- [ ] When unsure, go slower. The author reports that every pacing comment they received asked for slower, never faster.

**Inside the frame (1920 × 1080)**

- [ ] Titles 120 px or larger. Anything that must be read, 32 px or larger.
- [ ] The interface fills 50 to 75% of the width, with at least 96 px of margin.
- [ ] Neutrals plus one accent. Dark stages are tinted, not `#000`.
- [ ] Everything that flies in lands in its real place in the layout.

**Music and sound**

- [ ] Pick the music before the storyboard, and mark its beats.
- [ ] At most three hits that move the whole frame. Other beats move one element.
- [ ] Add sound effects only when the picture is finished. Keep each within 1 to 3 frames of its movement.

**How far to trust it.** These are one author's working values for video. They were not tested on live pages.

## 15.7 Checklist for showreels and edits with real footage

Seventeen corrections from reviewing a finished MSY showreel. Each one was a real mistake. Check them while planning, and again on the finished video.

**Using the footage**

- [ ] **1. Never show the same cut twice.** A video may come back in another scene, but only with a different section of it.
  - Keep a clip list while planning: project, first second, last second, scene. Two lines of the same project never overlap, with at least 1 second between them.
  - Count every second that is visible, including small tiles, video walls, glass and footage inside letters.
  - The new section must also look different. Two parts of one slow shot still look like a repeat.
- [ ] **2. Show as many different projects as possible.** Each scene leads with a different one.
- [ ] **3. Choose the exact moment, not just the clip:** one readable word, a finished graphic or a clear face. No half-changed text, and no caption cut by a crop.
- [ ] **4. Keep the work recognisable.** Dim only the area behind the text, and make shapes that hold footage large.
- [ ] **5. Show each project whole and inside the frame.** No lines, glass or other text across faces and captions.
- [ ] **6. The main picture plays at normal speed.** It never looks frozen.

**Layout and type**

- [ ] **7. Keep margins of at least 96 px** at 1920 × 1080. Centre big words unless there is a reason not to.
- [ ] **8. Text stays readable on a phone,** including taglines and the smaller half of a sentence.
- [ ] **9. Nothing crosses the logo or a headline** while it is being read.
- [ ] **10. Choose clips whose colours suit the film,** or keep a clashing colour to one moment.

**Motion and rhythm**

- [ ] **11. With music, put every cut, landing and key word on a beat.**
- [ ] **12. No empty frame at a cut or on a beat.** The next word or picture is already there.
- [ ] **13. Clear one picture** before the next idea lands on it.
- [ ] **14. Use two or three different text entrances in one film.** The same one every time gets predictable.
- [ ] **15. Interface details must be true to an editor's eye,** such as a waveform on the audio track.

**Story**

- [ ] **16. Show real work within the first second.**
- [ ] **17. End with the name, a readable tagline and a way to get in touch.**
