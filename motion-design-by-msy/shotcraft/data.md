# Video ShotCraft styles: Data Visualization

Part of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.

## Data Visualization (9 styles)

### `before-after-slider-scrub`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/before-after-slider-scrub.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/before-after-slider-scrub.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/before-after-slider-scrub/BeforeAfterSliderScrub.tsx) · Calm: use as it is

- **What you see:** A dashboard is dull and grey except a strip at left. A round handle whips right, revealing the crisp colour version with blurred speed, eases back a little, pauses, then slowly slides left and stops with After on the left and Before on the right.
- **How it works:** Two identical layouts stacked; the clean layer is clipped at the bar x. Bar goes 8% to 6.5% to 76% to 70% to 40%. The before layer has blur 1.6px, saturate 0.18, contrast 0.72. Handle stretches with speed.
- **Timing (30 fps):** 150f. Pull back f10-14, whip f14-26 ease-out, settle to f38, pause to f56, slow scrub f56-104 smooth, still 46f.
- **Use for:** Before and after for AI enhancement, redesign or cleanup.
- **Combine with:** `sheen-sweep` (polish the final version); `needle-sweep-selftest` (then show measured gains)
- **Choose it instead of:** theme-sweep-toggle changes the theme across the whole screen; this compares two states with a visible handle.
- **Needs:** Fixtures: Fixtures (FakeDashboard), Polish
- **Watch out:** Both versions need the same layout and framing. Bar and clip edge must share one value. Use a believable before, not an ugly fake.

### `oscilloscope-stream`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/oscilloscope-stream.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/OscilloscopeStreamV2.tsx) · card `chart-live-moves` · Calm: use as it is

- **What you see:** A dark blue monitor shows a glowing line streaming left from a bright "now" point while large fps numbers change. The line spikes red, the readouts flash red and a BURST 2,453 tag sticks to the peak. The stream brakes, LIVE becomes PAUSED, and the camera eases in.
- **How it works:** A pure function gives the wave; the sample window moves 8px per frame past a fixed write point at 86% width. A gaussian pulse (2.2x) makes the spike. Out-cubic brake over speed x frames / 3 px, so speed never jumps. Big number updates every 3f. Event colour #ff6b5b; a Burst tag pops at the peak and flows left.
- **Timing (30 fps):** 165f. Grid opens 0-16, stream from f0, spike written f46-68 with peak near f57, tag about f60, brake f104-118, camera push 1 to 1.025 from f114 to the end while the chart stays still.
- **Use for:** Monitoring, analytics, trading or infrastructure that is live.
- **Combine with:** `needle-sweep-selftest` (system check before live data); `scanline-annotate-focus` (explain the peak)
- **Choose it instead of:** axis-rescale-shock is about growth too big for the chart; this is about live data and one event.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Use real labels and units. Only one spike. Avoid random() so frames stay repeatable.
- **Recipe, code and clip disagree:** Card asks for true stillness after the brake, but the p99 readout keeps changing by about 2ms: the code adds a sine of the frame number that never stops.

### `unit-dot-swarm-regroup`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/unit-dot-swarm-regroup.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/UnitDotSwarmRegroupV2.tsx) · card `chart-live-moves` · Calm: use as it is

- **What you see:** Dots burst out under "Every dot is 40 renders". They gather into three coloured, labelled circles, fall into three bar columns, then stream together to spell a large blue 12,847 with a legend below. It holds.
- **How it works:** 320 dots, radius 10, keep their identity through three layouts: sunflower spiral (12.6*sqrt k), columns 8 wide, and points sampled along digit strokes in a double row. Spring damping 13, stiffness 150, mass 0.8, fitted to 24f. Fast dots stretch into capsules (speed x .45, at most 20px). All dots turn cobalt in the final number.
- **Timing (30 fps):** 192f. Dots pop in over the first 10f from the centre out. Moves start f24, f62, f100; each 24f, with stagger up to 8, 10 and 13f. Legend from f120, 4f apart. Slow push to 1.02 from f120. Hold to end.
- **Use for:** User numbers or yearly totals where each dot stands for people or items.
- **Combine with:** `hit-counter` (alternative number payoff); `axis-rescale-shock` (next growth beat)
- **Choose it instead of:** hit-counter only counts; this shows what the number is made of.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Precompute digit points so all dots are used. Too few or tiny dots cannot spell the number. Cap the stretch.
- **Recipe, code and clip disagree:** The code header says the final digits keep the three group colours; the code recolours every dot cobalt as it lands.

### `axis-rescale-shock`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/chart-live-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/axis-rescale-shock.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/chart-live-moves/AxisRescaleShockV2.tsx) · card `chart-live-moves` · Adapt: tone it down first

- **What you see:** A black line climbs across a chart titled "Monthly renders". The last value is so high that a terracotta line shoots out through the top of the chart and across the total in the corner. After a beat the axis changes to a larger scale, the old line flattens, the new point fits, a "340k" label pops beside it and the total counts from 493k to 833k. It holds.
- **How it works:** Line shoots 226px above the ceiling on bezier(.7,0,.36,1.06). The ceiling line cracks at the crossing, shards fly, the chart shakes 10px. After a hang, one range value goes 100 to 400 on (.16,1,.3,1), so the old line flattens and the peak falls into place. Old ticks slide down, new ones slide in, blur up to 3px, 2f apart.
- **Timing (30 fps):** 168f. Draw f14-56, warning colour f50-60, burst f62-76 (breaks the ceiling about f69), hang f76-94, rescale f94-108, marker f106, label f110, total counts up f108-128, then hold.
- **Use for:** Growth too big for the chart.
- **Combine with:** `hit-counter` (count the new total)
- **Choose it instead of:** oscilloscope-stream is live data; this is one record jump.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Use once only, with real labels. Keep the 18f hang, or the overflow is not read. Drive line, area and end point from the same range value.
- **Recipe, code and clip disagree:** Site says 220px, card and code say 226px.

### `needle-sweep-selftest`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/gauge-readout-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/needle-sweep-selftest.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/gauge-readout-moves/NeedleSweepSelftest.tsx) · card `gauge-readout-moves` · Calm: use as it is

- **What you see:** Three dark gauges light up and their amber needles sweep to full one after another, then fall back and settle on the real values. The numbers 70, 44 and 87 appear below and the status label turns green.
- **How it works:** Needle goes 0 to 270 degrees on cubic ease-out, then a spring (stiffness 120, damping solved per gauge for 8 degrees overshoot) brings it back to its value. An amber arc follows the needle, ticks light as it passes, and 4 ghost needles show while it moves over 4 degrees per frame.
- **Timing (30 fps):** 140f. Starts f12, 16, 20; sweep 12f. Each value pops 32f after its start (f44, 48, 52). Each needle is locked to a constant 46f after its start (f58, 62, 66). Status changes from f60, then hold.
- **Use for:** Dashboard opening or system ready.
- **Combine with:** `oscilloscope-stream` (then live data)
- **Choose it instead of:** tape-scroll-fixed-pointer moves the scale, not the needle.
- **Needs:** Fixtures: Polish, Brand
- **Watch out:** No drift after settling.
- **Recipe, code and clip disagree:** Comments say everything is still from f60 and values pop as the needle settles; the last needle locks at f66, and values pop 14f before the lock.

### `tape-scroll-fixed-pointer`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/gauge-readout-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/tape-scroll-fixed-pointer.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/gauge-readout-moves/TapeScrollFixedPointer.tsx) · card `gauge-readout-moves` · Calm: use as it is

- **What you see:** A blue readout stays still while a tall ruler scrolls behind it. It crawls from 60k to 122k and stops short of a line marked OLD LIMIT, pulls back slightly, then sprints with blur to about 430k. It swings a little and stops at 420k beside NEW LIMIT, and the word "tripled." rises under the title.
- **How it works:** Pointer window stays fixed at centre; the tape moves 5px per unit behind it, tick every 10, number every 50. One value function drives tape and readout. Vertical SpeedBlur (.12, max 12). Sprint 117 to 444 on bezier(.55,0,.25,1), then spring stiffness 140, damping about 11.7, dips to 416 and settles at 420. Old limit line splits and fades.
- **Timing (30 fps):** 150f. Crawl 60 to 122 f10-48, stop f48-56, old limit breaks f52-66, pull back f56-61, sprint f61-83, spring f83-110, then locked. Result word f98, chip f108, recap f114.
- **Use for:** One metric making a huge jump.
- **Combine with:** `hit-counter` (final number payoff)
- **Choose it instead of:** needle-sweep-selftest suits several dials; this suits one number.
- **Needs:** Fixtures: Polish, Look, Brand
- **Watch out:** Needs motion blur at speed and a still ending. Fade the tape numbers before they slide behind the window. Lock the value to a constant after the spring.
- **Recipe, code and clip disagree:** Site says 45px/f and card says peak about 100px/f; the code's sprint curve works out to about 210px/f at its peak.

### `changelog-scroll-brake`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/scroll-brake-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/changelog-scroll-brake.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/scroll-brake-moves/ChangelogScrollBrake.tsx) · card `scroll-brake-moves` · Calm: use as it is

- **What you see:** A white changelog list rests, then shoots upward into vertical blur under a fixed title. It brakes, one row lifts with an outline and a tag, and the other rows fade. It holds.
- **How it works:** 34 rows of mixed height (72, 94, 116px, gap 20) move by translateY, about 2890px, on bezier(.45,0,.06,1). Vertical blur follows speed x0.32, max 30, so it clears at the stop. Target row 28 stops at centre, then scales to 1.03 with a deeper shadow, 2px accent outline and NEW badge; others fade to 0.38. Fixed header, soft mask top and bottom.
- **Timing (30 fps):** 150f. Still f0-14, scroll f14-64 (50f), short pause, lift and dimming f68-82, then still to f150.
- **Use for:** Release history landing on today.
- **Combine with:** `timeline-travel` (alternative history shot)
- **Choose it instead of:** brake-reticle-lock adds brackets and overshoot.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Stop the target at the exact centre. Drive blur from the real speed, not hand-set keys. Mix row heights, or the fast part has no rhythm. Do not fade other rows to 0.
- **Recipe, code and clip disagree:** The card says the list moves about 2400px; the row sizes in the code give about 2890px.

### `brake-reticle-lock`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/scroll-brake-moves.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/brake-reticle-lock.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/scroll-brake-moves/BrakeReticleLock.tsx) · card `scroll-brake-moves` · Adapt: tone it down first

- **What you see:** A white changelog list waits, then scrolls faster and faster into vertical blur. It stops, corner brackets close round one row, a black "Just shipped" label pops out on the right and the other rows fade.
- **How it works:** List speeds up with sin-in, then out-cubic brakes 30px past the stop and returns. Vertical SpeedBlur = speed x .15, max 32. On the brake frame four L brackets (46px, 6px thick) fly in from +-620, +-320px with Easing.back(2.4) and stop 10px outside the row. Row gets accent outline and deeper shadow; others fade to .38. Label scales .6 to 1, back(2.6).
- **Timing (30 fps):** 150f. Still to f12, speed up f12-50, brake f50-59, return f59-63. Brackets f59-68, highlight f59-65, other rows dim f61-73, label f63-71, then still for about 77f.
- **Use for:** Stronger highlight of one entry.
- **Combine with:** `reticle-lock-on` (same bracket language)
- **Choose it instead of:** changelog-scroll-brake is calmer.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Brackets must start on the brake frame. Place them from the moving row position, so they follow the 4f return.

### `timeline-travel`

[recipe](https://github.com/Vincentwei1021/video-shotcraft/blob/main/references/shots/data/timeline-travel.md) · [preview](https://vincentwei1021.github.io/video-shotcraft/media/timeline-travel.mp4) · [code](https://github.com/Vincentwei1021/video-shotcraft/blob/main/demos/data/timeline-travel/TimelineTravel.tsx) · Calm: use as it is

- **What you see:** Under the fixed title "Shipping every month", a card stands up on a thin timeline, with a faint giant month name behind it. The view speeds sideways with blur past more release cards while the month changes from Jul to Oct. It brakes on a larger last card marked "Today" and rests.
- **How it works:** Only the world layer moves: translateX over 4200px, 1400px between stops, with sideways speed blur .16, max 9. Cards stand up from the axis by scaleY, origin bottom, spring damping 11, stiffness 160, mass .9. Large month words behind move at .35 speed and cross-fade. The end zooms to 1.28 around the last stop, ease-out cubic.
- **Timing (30 fps):** 160f. Travel f12-104 in three ease-in-out parts (slow to 26, fast to 93, last push to 104). Cards start 6f before the camera reaches each stop: f6, 48, 63, 98, 26f each. Zoom 104-114. Still from f124.
- **Use for:** Company or version history.
- **Combine with:** `changelog-scroll-brake` (vertical alternative)
- **Choose it instead of:** changelog-scroll-brake is a vertical list.
- **Needs:** Fixtures: Fixtures, Polish, Brand
- **Watch out:** Keep the minor ticks (4 between stops), or speed cannot be felt. Hold at least 30f at the end. Easing applies to each part separately, so the camera nearly stops at f26 and f93.
- **Recipe, code and clip disagree:** Code comment says fully still from f114; the last card's spring starts f98 and runs to f124.
