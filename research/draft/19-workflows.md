# 19. Recommended implementation workflows

## 19.1 The standard workflow

1. **Design the still version first.** If it is weak without motion, stop and fix it.
2. **List what moves and why.** One line each: element, trigger, job (feedback, continuity, hierarchy, explanation, character). Delete lines without a job.
3. **Assign a lane** to each line: interface or cinematic.
4. **Choose the one peak moment**, if it is a marketing page.
5. **Pick tokens** from chapter 8. Do not invent new numbers yet.
6. **Build the rough version** of everything before polishing anything. DNYX works this way: rough the whole base animation, then go back and refine.
7. **Fix the order and overlap.** Stagger comes last, once each move is right by itself.
8. **Add reduced motion, keyboard and no-JavaScript behaviour.** Do this before polishing, not after.
9. **Review in slow motion** (19.5).
10. **Remove something.** There is nearly always one effect too many.

## 19.2 By project type

| Project | Stack | Motion |
|---|---|---|
| **Dashboard** | CSS + Motion | Interface lane only. No entrance animation on data. Skeletons, menus, sheets, quiet number changes. |
| **App interface** | CSS + Motion | Springs, sheets, shared elements, gestures |
| **Marketing site** | CSS + Motion | 600 ms reveals on about half the sections, one signature moment |
| **Launch page** | CSS + Motion + GSAP, optional Lenis | One pinned showcase |
| **Portfolio** | CSS + Motion | Page transitions, hover previews, shared elements |
| **3D product page** | R3F + Motion, or image sequence | One interactive scene |
| **Launch video** | After Effects, or Remotion / HyperFrames in code | Full DNYX language, with styles picked from chapter 26 |

## 19.3 Writing the motion brief

Give this to a person or an AI agent before any code is written. Words like "smooth" are not enough.

```
Element:       Search bar → results panel
Trigger:       Click or "/" key
Lane:          Interface
Start state:   320 × 44 pill, radius 22
End state:     640 × 420 panel, radius 24
Movement:      width, height, radius together; morph spring
Contents:      old label out 120 ms; results in 200 ms after 70 ms, 4 px rise
Interruption:  Escape midway reverses from the current position
Reduced:       150 ms cross-fade, no size animation
Done when:     no text stretching, 60 fps at 4× CPU slowdown, focus lands in the input
```

## 19.4 Rebuilding a reference animation

DNYX recommends this as the fastest way to improve: take work you admire, rebuild it from scratch, then compare ([source](https://www.youtube.com/watch?v=mio5uSxh61o)).

1. Record the reference at 60 frames per second.
2. Make a sheet of frames:
   ```bash
   ffmpeg -ss 2 -t 1 -i ref.mp4 -vf "fps=30,scale=320:-1,tile=6x5" -frames:v 1 sheet.png
   ```
3. Note the first moving frame, the fastest frame and the last moving frame.
4. Read the easing from the fastest frame. Near the start means ease-out. In the middle means ease-in-out. Near the end means ease-in.
5. Correct the duration with the table in section 8.6.
6. Rebuild, record yours, and compare the two sheets side by side.

Learn the timing and structure. Never reuse someone else's logos, artwork or copy.

## 19.5 Reviewing motion

**Slow it down**
```js
document.getAnimations().forEach((a) => (a.playbackRate = 0.2));   // CSS, WAAPI and accelerated Motion animations
gsap.globalTimeline.timeScale(0.2);                                // GSAP
```

**Freeze a moment for screenshots**
```js
const t = new URLSearchParams(location.search).get("t");           // page.html?t=1.2
if (t !== null) masterTimeline.pause(Number(t));
```

**Look for these five faults**

| Fault | Sign |
|---|---|
| Start jump | First frame differs from the resting state |
| End jump | It snaps on the last frame, often the shadow or blur |
| Crossfade dip | Both layers half transparent, so the background shows through |
| Lingering element | The old item is still visible after the new one lands |
| Replay | The entrance runs again when you scroll back or return |

**Interruption test.** Click open and close five times quickly. It must never jump, queue up, or finish in the wrong state.

## 19.6 Final checklist

- [ ] Every animation has a job
- [ ] Interface feedback starts on press, not release
- [ ] Nothing bounces unless it was thrown
- [ ] Exits are shorter than entrances
- [ ] Popovers grow from their trigger
- [ ] No `transition: all`, no `scale(0)`
- [ ] Hover styles only on devices that can hover
- [ ] Interrupting works
- [ ] Reduced motion looks designed
- [ ] Works with the keyboard alone
- [ ] Text is visible without JavaScript
- [ ] No layout animation on large areas
- [ ] Listeners, timelines and loops are cleaned up
- [ ] Tested on a real phone
- [ ] One peak moment, everything else quiet
