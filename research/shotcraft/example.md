### Worked example: three named styles as one sequence

Request: *"Use flying-words for the opening, crash-zoom-punch for the product reveal, and spotlight-hero-card for the final showcase."*

This is an original rebuild in MSY's calmer tone, not a copy of the demos. What was changed and why:

| Recipe | Kept | Changed |
|---|---|---|
| `flying-words` | Golden-angle placing, true perspective, fade curve over each word's life | 12 words instead of 22, no rings, dust or glow, and it leaves by blurring instead of looping |
| `crash-zoom-punch` | Small pull-back, then a 6 to 7 frame push in even (logarithmic) steps | Overshoot cut to 3%. No shake, no flash. |
| `spotlight-hero-card` | Darkened page, one lifted card, one light running round its edge, then it sits back | One lap instead of two, no gold, no camera tilt |

**What holds it together:** the last two shots share one page and one camera, so the card you crash into is the card that gets the light. Rendered with Remotion 4.0.552 at 1280 × 720 and 30 fps and checked frame by frame on 31 December 2026.

```tsx
import { AbsoluteFill, Easing, Sequence, interpolate, useCurrentFrame } from "remotion";

// Shared grammar: every value is a pure function of the frame. No CSS animation, no Date, no Math.random.
const ease = { out: Easing.bezier(0.22, 1, 0.36, 1), smooth: Easing.bezier(0.65, 0, 0.35, 1), exit: Easing.bezier(0.7, 0, 0.84, 0) };
const ramp = (f: number, start: number, dur: number, e: (t: number) => number = ease.out) =>
  interpolate(f, [start, start + dur], [0, 1], { easing: e, extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const C = { stage: "#0d0f14", ink: "#f3f5fa", soft: "#8d95a8", accent: "#6f9bff", page: "#f4f5f8" };
const W = 1280, H = 720;

// 1. flying-words: 72 frames. Words are placed by golden angle and travel in z; the title never moves.
const WORDS = ["Timeline", "Easing", "Depth", "Springs", "Layers", "Camera", "Rhythm", "Type", "Light", "Blur", "Colour", "Stagger"];
const FlyingWords: React.FC = () => {
  const f = useCurrentFrame();
  const leave = ramp(f, 58, 14, ease.exit);
  return (
    <AbsoluteFill style={{ background: C.stage, fontFamily: "Segoe UI, Inter, sans-serif" }}>
      {WORDS.map((w, i) => {
        const u = (f / 90 + i / WORDS.length) % 1;                       // 0 far away, 1 past the lens
        const s = 4400 / (4400 - mix(-7000, 3200, u));                   // same maths as CSS perspective
        const a = i * 2.39996, r = 260 + ((i * 97) % 300), spread = 0.5 + u * 1.35;
        const o = interpolate(u, [0, 0.25, 0.6, 0.85, 1], [0, 1, 0.5, 0.2, 0]);
        const blur = u < 0.2 ? (0.2 - u) * 10 : u > 0.86 ? (u - 0.86) * 40 : 0;
        const x = Math.cos(a) * r * spread * s, y = Math.sin(a) * r * 0.62 * spread * s;
        const nearTitle = (x / 460) ** 2 + (y / 110) ** 2 < 1 ? 0.12 : 1; // keep the middle readable
        return <div key={w} style={{ position: "absolute", left: W / 2 + x, top: H / 2 + y, transform: `translate(-50%,-50%) scale(${s})`,
          fontSize: 46, fontWeight: 600, letterSpacing: "-0.02em", color: i % 4 === 1 ? C.accent : C.ink, opacity: o * nearTitle * (1 - leave), filter: `blur(${blur}px)` }}>{w}</div>;
      })}
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", color: C.ink, fontSize: 76, fontWeight: 600, letterSpacing: "-0.04em",
        opacity: 1 - leave, transform: `scale(${1 + leave * 0.35})`, filter: `blur(${leave * 10}px)` }}>Motion, organised.</AbsoluteFill>
    </AbsoluteFill>
  );
};

// 2 + 3 share one page and one camera, so the card that is zoomed into is the card that gets the light.
const CARD = { w: 300, h: 190, gap: 28 }, HERO = 4;
const pos = (i: number) => ({ x: (i % 3) * (CARD.w + CARD.gap), y: Math.floor(i / 3) * (CARD.h + CARD.gap) });
const PAGE = { w: 3 * CARD.w + 2 * CARD.gap, h: 3 * CARD.h + 2 * CARD.gap };
const PUSH = 26, HIT = 33;                                               // crash-zoom-punch: wind-up, then 7 frames

const camera = (f: number) => {
  const wide = 0.86 * mix(1, 0.97, ramp(f, PUSH - 8, 8, ease.smooth));   // small pull-back first
  if (f < PUSH) return wide;
  const p = ramp(f, PUSH, HIT - PUSH, ease.exit);
  const settle = f < HIT ? 1 : 1 + 0.03 * Math.exp(-(f - HIT) / 4) * Math.cos((f - HIT) * 0.75); // 3% and gone in half a second
  const pull = mix(1, 0.86, ramp(f, 116, 26, ease.smooth));
  return Math.exp(mix(Math.log(wide), Math.log(2.1), p)) * settle * pull; // log space: even growth to the eye
};

const PageShots: React.FC = () => {
  const f = useCurrentFrame();
  const z = camera(f), p = pos(HERO);
  const speed = Math.abs(Math.log(camera(f + 0.5) / camera(f - 0.5)));
  const t = ramp(f, PUSH, HIT - PUSH, ease.exit);
  const cx = mix(PAGE.w / 2, p.x + CARD.w / 2, t), cy = mix(PAGE.h / 2, p.y + CARD.h / 2, t);
  const dark = ramp(f, 52, 18, ease.smooth), lift = ramp(f, 66, 16) * (1 - ramp(f, 116, 18, ease.smooth));
  const lap = ramp(f, 80, 24, Easing.linear);                            // light travels at constant speed
  return (
    <AbsoluteFill style={{ background: C.page, opacity: ramp(f, 0, 8), fontFamily: "Segoe UI, Inter, sans-serif" }}>
      <div style={{ position: "absolute", width: PAGE.w, height: PAGE.h, transformOrigin: "0 0", filter: speed > 0.03 ? `blur(${Math.min(5, speed * 9)}px)` : undefined,
        transform: `translate(${W / 2 - cx * z}px, ${H / 2 - cy * z}px) scale(${z})` }}>
        {Array.from({ length: 9 }, (_, i) => i).sort((a, b) => Number(a === HERO) - Number(b === HERO)).map((i) => {
          const hero = i === HERO, q = pos(i), l = hero ? lift : 0;
          return (
            <div key={i} style={{ position: "absolute", left: q.x, top: q.y, width: CARD.w, height: CARD.h, borderRadius: 18, background: "#fff", padding: 22, boxSizing: "border-box",
              opacity: ramp(f, 2 + i * 1.5, 12), transform: `translateY(${mix(24, 0, ramp(f, 2 + i * 1.5, 16)) - 8 * l}px) scale(${1 + 0.03 * l})`,
              boxShadow: hero && f > 52 ? `0 0 0 3000px rgba(9,11,16,${0.95 * dark}), 0 ${26 * l}px ${50 * l}px rgba(0,0,0,.5)` : "0 1px 2px rgba(20,22,30,.08)" }}>
              <div style={{ fontSize: 13, color: C.soft }}>{hero ? "This week" : "Report"}</div>
              <div style={{ fontSize: 40, fontWeight: 600, letterSpacing: "-0.03em", color: "#12141a", fontVariantNumeric: "tabular-nums" }}>
                {hero ? `${Math.round(mix(0, 84, ramp(f, HIT + 2, 26)))}%` : `${31 + ((i * 17) % 60)}%`}</div>
              <div style={{ marginTop: 26, height: 8, borderRadius: 4, background: "#eceef3" }}>
                <div style={{ width: `${hero ? 84 * ramp(f, HIT + 2, 26) : 31 + ((i * 17) % 60)}%`, height: 8, borderRadius: 4, background: hero ? C.accent : "#c9cedb" }} /></div>
              {hero && lap > 0 && lap < 1 && (
                <svg width={CARD.w} height={CARD.h} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
                  <rect x={1} y={1} width={CARD.w - 2} height={CARD.h - 2} rx={17} fill="none" stroke={C.accent} strokeWidth={2} pathLength={1}
                    strokeDasharray="0.16 0.84" strokeDashoffset={-lap} strokeLinecap="round" opacity={Math.min(1, lap * 8, (1 - lap) * 8)} />
                </svg>)}
            </div>);
        })}
      </div>
      <div style={{ position: "absolute", bottom: 56, width: "100%", textAlign: "center", color: C.ink, fontSize: 32, fontWeight: 600, letterSpacing: "-0.02em",
        opacity: ramp(f, 122, 14), transform: `translateY(${mix(12, 0, ramp(f, 122, 18))}px)` }}>One card. The whole story.</div>
    </AbsoluteFill>
  );
};

export const LAUNCH_DURATION = 68 + 180;
export const LaunchSequence: React.FC = () => (
  <AbsoluteFill style={{ background: C.stage }}>
    <Sequence durationInFrames={72}><FlyingWords /></Sequence>
    <Sequence from={68}><PageShots /></Sequence>
  </AbsoluteFill>
);
```

Register it with `<Composition id="LaunchSequence" component={LaunchSequence} durationInFrames={LAUNCH_DURATION} fps={30} width={1280} height={720} />`.

**The HyperFrames version** of the same sequence is in `@@HFPATH@@`. To run it, create a project with `hyperframes init`, replace its `index.html` with this file, put `gsap.min.js` in a `vendor` folder beside it, then run `hyperframes render`.
