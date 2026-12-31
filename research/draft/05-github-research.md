# 5. GitHub motion-design skill research

This chapter says which repositories are worth your time, what each one teaches, where they contradict each other and which side this guide takes. The full reading list, with file paths and what was only partly read, is in chapter 21.

Star counts and commits are from 30 December 2026. Stars measure popularity, not quality: some of the best sources here have fewer than 100.

## 5.1 Open these first

| If you are building | Open | Why this one |
|---|---|---|
| Any interface motion | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Decides *whether* to animate before it says how |
| Menus, dialogs, toasts, tabs, icon swaps | [transitions.dev](https://github.com/Jakubantalik/transitions.dev) | The most complete set of component states and values |
| React components with springs or shared elements | [motiondivision/ai-kit](https://github.com/motiondivision/ai-kit) | Written by Motion's own maintainers |
| A scroll-driven story page | [cinematic-ui](https://github.com/akseolabs-seo/cinematic-ui) and [brief2motion](https://github.com/qualixar/brief2motion) | One for pacing, one for budgets |
| A product sequence scrubbed by scroll | [open-3d-skills](https://github.com/Moh4696/open-3d-skills) | Smallest engine that does it properly |
| GSAP work | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | The maker's own rules |
| Apple-like web pages | [naplesblue/apple-design-skill](https://github.com/naplesblue/apple-design-skill) | Complete, restrained web numbers |
| Native SwiftUI or Liquid Glass | [YordiLorenzo/liquid-glass-skills](https://github.com/YordiLorenzo/liquid-glass-skills) | Labels every claim by how well it was checked |
| A DNYX-style product film in code | [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) and [apple-motion](https://github.com/IskakovDamir/apple-motion) | Shot recipes, and measurements of Apple's own films |
| 3D products in the browser | [threejs-skills](https://github.com/CloudAI-X/threejs-skills) and [drei docs](https://github.com/pmndrs/drei) | Current API, sensible lighting |
| Reviewing finished work | [design-motion-principles](https://github.com/kylezantos/design-motion-principles) and [impeccable](https://github.com/pbakaus/impeccable) | The best audit methods |

## 5.2 Interface motion

### emilkowalski/skills
- **Teaches:** when to animate, exact values, how to choreograph a group, how to audit existing motion, and Apple's fluid-interface physics for the web.
- **Techniques:** scaling from the trigger, `clip-path` reveals, `@starting-style`, springs that inherit velocity, momentum projection, rubber-banding.
- **Tools:** CSS, WAAPI, Motion, Base UI.
- **Strengths:** concrete, consistent, and explains failures such as invisible elements that still take clicks.
- **Limitations:** little on scroll storytelling or cinematic pages.
- **Reuse:** the frequency test, the audit order, the gesture maths.
- **Apple relevance:** high.

### Jakubantalik/transitions.dev
- **Teaches:** motion tokens named by purpose, a component-by-state matrix, and rules for what never animates.
- **Techniques:** opacity plus one spatial cue, 2 to 3 px blur on swaps, separate open and close timings.
- **Tools:** plain CSS with a little JavaScript; adapters for Radix, shadcn and Base UI.
- **Strengths:** the widest interface coverage found, with quiet values (4 to 16 px of travel, scale of 0.96 or above).
- **Limitations:** no scroll work. Many recipes remove all motion for reduced-motion users even though its own rules say to keep the fade. The licence forbids redistributing it as a competing kit, so this guide borrows ideas and writes its own code.
- **Reuse:** purpose-named tokens and the state matrix.
- **Apple relevance:** high.

### jakubkrehel/make-interfaces-feel-better
- **Teaches:** the small finishing details: concentric corners, icon swaps, enter and exit pairs, tabular numbers.
- **Strengths:** short and immediately usable.
- **Limitations:** interface polish only.
- **Reuse:** icon-swap recipe, radius rule.
- **Apple relevance:** high.

### mirayavandiepen/transition-principles
- **Teaches:** one idea, very clearly: derive duration, travel and scale from the element's **size**.
- **Limitations:** overlays only.
- **Reuse:** "large surfaces scale less" (0.98 for a big dialog, 0.96 for a small menu).
- **Apple relevance:** high.

### motiondivision/motion and ai-kit
- **Teaches:** the real behaviour of the library, and when plain CSS is the better choice.
- **Techniques:** springs, layout and shared-element animation, exit animation, drag with momentum.
- **Strengths:** authoritative. The source settles arguments the documentation leaves open.
- **Limitations:** the library changed several times in 2026, so older articles about it are often wrong.
- **Reuse:** the default engine for component state in React.
- **Apple relevance:** high. Its `bounce` and `visualDuration` follow SwiftUI's model.

### emilkowalski/vaul and sonner
- **Teaches by example:** the reference web bottom sheet and the reference toast stack.
- **Limitations:** vaul's README says it is unmaintained. Use its numbers, not the package.
- **Reuse:** the sheet curve `(.32,.72,0,1)`, velocity-based dismissal, background scaling, stacked toast depth.
- **Apple relevance:** high.

### rossark0/rossark-motion-skill
- **Teaches:** making things feel alive without being busy. Its own phrase is "calm by default".
- **Tools:** React Native, SwiftUI; the method carries over to the web.
- **Reuse:** amplitudes for idle movement, and "opacity only to appear or disappear".
- **Limitations:** mostly about illustrated characters.
- **Apple relevance:** high.

## 5.3 Motion principles and art direction

### LottieFiles/motion-design-skill
- **Teaches:** purpose, personality types, attention budget, three-act timing, troubleshooting by symptom.
- **Strengths:** the best vocabulary for tone.
- **Limitations:** contradicts itself on stagger totals, and "always three layers" pushes towards too much motion for your style.
- **Reuse:** one hero per moment; stillness after a move; the "Premium" personality.
- **Apple relevance:** medium.

### luthfierlmbang/Fluke-Motion
- **Teaches:** two registers, product interface and award-style site. It is one of the sources behind this guide's two lanes.
- **Tools:** GSAP, Lenis, View Transitions.
- **Strengths:** real numbers for heroes, preloaders and route changes, and a warning about delaying the largest paint.
- **Limitations:** stagger values vary between its files.
- **Apple relevance:** medium.

### iart-ai/motion-design-skills
- **Teaches:** writing a short motion specification before animating, and translating After Effects graph-editor settings into numbers.
- **Reuse:** the specification template; the After Effects influence table, which helps when copying DNYX.
- **Limitations:** aimed at video.
- **Apple relevance:** high for its "Calm + Sharp" preset.

### JarvixGaby/motion-guide-skill
- **Teaches:** a gate that can answer "use motion", "reduce motion" or "no motion", plus 114 named patterns.
- **Strengths:** strong on honesty: no fake progress, no celebration before the work is done.
- **Limitations:** most entries have no timing.
- **Apple relevance:** medium.

### kylezantos/design-motion-principles
- **Teaches:** auditing through three designers' lenses, weighted by project type.
- **Strengths:** counts repeated clichés instead of just warning about them; finds elements that appear with no exit.
- **Limitations:** second-hand interpretation of those designers.
- **Reuse:** the gap analysis in chapter 19.
- **Apple relevance:** medium to high.

## 5.4 Apple design

### dickwu/apple-design-skill
- **Teaches:** building and auditing Apple-style interfaces from local copies of Apple's guidelines.
- **Strengths:** separates Apple's words from its own numbers; the best checklist for "where is glass wrong?".
- **Limitations:** its CSS switches off all motion for reduced-motion users; few spring values.
- **Apple relevance:** very high.

### naplesblue/apple-design-skill
- **Teaches:** apple.com-like marketing, app and editorial pages.
- **Reuse:** type scales, shadow ladder, a glass sheet that materialises, gentle reduced motion.
- **Limitations:** the numbers are observations of apple.com, not Apple's published rules.
- **Apple relevance:** very high for web.

### YordiLorenzo/liquid-glass-skills and heyparsadev/liquid-glass-skill
- **Teach:** SwiftUI glass, morphing, springs and reduced motion.
- **Strengths:** the first tags each claim by how it was checked; the second labels each value "Apple" or "suggested".
- **Limitations:** native only.
- **Apple relevance:** very high.

### jcm-developer/liquid-glass-components and xenitV1/liquid-glass-skill
- **Teach:** real refraction on the web, with fallbacks.
- **Strengths:** the first has well-tuned interaction constants and a log explaining each decision; the second states plainly which numbers Apple does not publish.
- **Limitations:** refraction works only in Chromium-based browsers; defaults are more playful than your brief.
- **Apple relevance:** high for the look.

### justinwetch/HIGAgentSkills
- **Teaches:** Apple's guidelines condensed by topic, with good visionOS coverage.
- **Reuse:** spatial comfort rules and the letter-spacing tables.
- **Limitations:** no web, no spring values.

### IskakovDamir/apple-motion
- **Teaches:** Apple's own recap films measured frame by frame: 6 films, 33,187 frames.
- **Strengths:** the only calibrated measurements of Apple footage found, and it reports its own bias.
- **Limitations:** recap films only, one author, small samples in places.
- **Reuse:** text entrance timing, share of still shots.
- **Apple relevance:** very high.

## 5.5 Cinematic and scroll websites

### akseolabs-seo/cinematic-ui
- **Teaches:** film grammar for interfaces: shot lists, cuts, where the eye travels, curves chosen by job.
- **Strengths:** the best source for pacing and holds.
- **Reuse:** scroll-length table, the "money frame" for reduced motion, contact-sheet review.
- **Limitations:** very long.
- **Apple relevance:** high.

### agiwhitelist/auteur
- **Teaches:** directing a site like a film: storyboard, one keyframe first, assets, then a test gate.
- **Reuse:** exactly **one peak scene**, and at most three motion families per site.
- **Limitations:** a few internal contradictions; says SplitText and MorphSVG are paid, which is out of date.
- **Apple relevance:** high.

### qualixar/brief2motion
- **Teaches:** 27 patterns, each with "use when", "not when", a budget and a reduced-motion version.
- **Strengths:** the most disciplined budgets and the best accessibility writing of this group.
- **Apple relevance:** high. Its motto is "smooth beats bouncy".

### Moh4696/open-3d-skills
- **Teaches:** scroll films, exploded views, transparent video, exact frame capture.
- **Reuse:** keyframes with holds, coarse-to-fine frame loading.
- **Apple relevance:** high.

### juliobsz/skills (awwwards)
- **Teaches:** award-style sites: Lenis and ScrollTrigger on one clock, sticky stages.
- **Reuse:** a sticky stage instead of a GSAP pin; one progress number driving everything.
- **Limitations:** default durations are long and need restraint.

### oil-oil/oil-motion and cth9191/scroll-world
- **Teach:** turning video or frame sequences into interactive motion.
- **Reuse:** the three separate decisions (who owns the background, which media format, who controls time); video settings for smooth scrubbing on phones.
- **Limitations:** the first is in Chinese; both assume paid AI video.

### s1gmamale1/apple-design-skills
- **Teaches:** how apple.com product pages are built, from a capture in May 2026, with each claim marked observed or inferred.
- **Key finding:** Apple's main hero is now a **video that plays once**. Scroll-scrubbed image sequences are the older pattern.
- **Limitations:** I did not re-check that capture.
- **Apple relevance:** very high.

### Schmandarine/web-motion-skill
- **Teaches:** record the page, lay the frames out on one sheet, name what is wrong, fix, record again.
- **Reuse:** that loop. It is step 6 of the workflow in chapter 19.
- **Limitations:** suggests stronger overshoot than your brief allows.

## 5.6 GSAP and smooth scrolling

### greensock/gsap-skills
- **Teaches:** correct GSAP usage in eight skills.
- **Strengths:** current API and cleanup rules.
- **Limitations:** recommends GSAP by default; says little about taste; a few default values differ from GSAP's own source.
- **Apple relevance:** medium.

### darkroomengineering/lenis, satus and tempus
- **Teach:** smooth scrolling on top of native scroll, and how that studio ships its own sites.
- **Worth knowing:** their own starter project dropped GSAP and moved to CSS reveals, sticky pins and short durations.
- **Reuse:** one frame loop in a fixed order.
- **Apple relevance:** high as an example of restraint.

### johnpolacek/animaxxing-skills
- **Teaches:** the full life of an animation in Next.js: every entrance has an exit, one owner per transform, content readable without JavaScript.
- **Strengths:** the deepest engineering in this group.
- **Limitations:** some effects are loud (glitch, elastic, scramble).

## 5.7 Craft and taste

### pbakaus/impeccable
- **Teaches:** design commands over one quality floor, with a dedicated motion reviewer.
- **Strengths:** the best guidance on *checking* motion.
- **Limitations:** tied to its own command-line tool.
- **Apple relevance:** high.

### Leonxlnx/taste-skill
- **Teaches:** marketing pages, measured against real sites (93 for reveals, 236 for hovers).
- **Strengths:** reports observed medians instead of opinions.
- **Reuse:** one held "moment" per page.

### kosta4a/tactile-design
- **Teaches:** interfaces that feel physical through crisp edges and small steps of tone.
- **Reuse:** elevation ladder, dark-mode rules, sheet physics.
- **Limitations:** for dense app interfaces, not cinematic pages.
- **Apple relevance:** high.

### Nutlope/hallmark
- **Teaches:** a full page-design method with 50 complete themes.
- **Reuse:** shadow recipes; at most three motion primitives per page.

### AThevon/genjutsu
- **Teaches:** agree an interaction idea first, build, then audit.
- **Reuse:** the clearest definition of a template tell: "a default the thesis never asked for".

### anthropics/skills (frontend-design)
- **Teaches:** choices that belong to the brief instead of defaults.
- **Key rule on motion:** one orchestrated moment beats scattered effects. "Fade-and-slide-up entrances on each section and hover transitions on every card are the generic default."
- **Reuse:** that rule, and its list of generic page looks to avoid.
- **Limitations:** almost no timing values.

### vercel-labs/web-interface-guidelines
- **Teaches:** MUST, SHOULD and NEVER rules for interfaces.
- **Reuse:** loading-state timings, interruptible motion.

## 5.8 Product films in code

These matter most for reproducing DNYX's videos without After Effects.

### Vincentwei1021/video-shotcraft
*Added at MSY's request and read by its own agent: all 124 shot cards, 19 supporting documents and the demo code of nine cards.*

- **Teaches:** how to turn a real product into a finished launch film: capture the real pages, pick shots from a library of 124 cards, storyboard, animate, sync to music, add sound, review frame by frame.
- **Techniques:** words that rise out of blur, a title that shrinks into a section label, a word that changes inside a fixed sentence, an interface that steps aside for the logo, a crane pull-back, a spotlight on one card, a before-and-after handle.
- **Tools:** Remotion, React, CSS 3D, SVG masks; a beat-detection library for music.
- **Principles:** one motion idea per shot. A technique leads only once per film. Important information rests after it lands. The look grows out of the product's own type and colours.
- **Approach:** every card gives a frame-by-frame timing table, what goes wrong if you change it, and the versions its author rejected.
- **Strengths:** the most exact "too fast" and "too slow" limits of any source here, and the best pre-production method.
- **Limitations:** it makes video, not live interface, so it has no rules for keyboard, touch or reduced motion. The numbers are tuned to one person's taste. In the second half of the library, about 15 of 59 cards are off-taste for MSY (slams, shakes, neon, glitch, spins), and some cards contradict themselves.
- **Reuse:** the film checklist (section 15.6) and recipes O to W in chapter 20.
- **Apple relevance:** high for structure, holds, light and camera, once the tone is calmed. For DNYX-style films it is the closest repository found. *(My judgement)*
- **The lesson worth remembering:** the author's first polish round added shadows, grain and better easing, and was judged clean but flat. The second round changed rhythm, type size, composition and colour. **Easing alone does not make a design premium.**

### Tejashmakwana/motionmaxxing
- **Teaches:** statistics from 53 short launch clips (about 4,288 moves).
- **Limitations:** its own notes list the limits: short clips, one rater. Faster than Apple.
- **Reuse:** the calmer half of its easing set.

### pritamux/ui-perspective-shots
- **Teaches:** filming a real interface on a tilted plane with depth of field.
- **Reuse:** one angle, one distance and one direction for the whole film.
- **Apple relevance:** high.

### NiazMorshed2007/reanimate and lovisdotio/motion2code
- **Teach:** copying an existing animation by measuring it, then comparing frames.
- **Reuse:** this is the method to use when you want to match a specific DNYX clip.

### howseen-ai, charlie947, kiselas and echris6
- **[claude-motion-design](https://github.com/howseen-ai/claude-motion-design):** spring formulas and motion blur for rendered films.
- **[motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills):** clean morph recipes: the shell moves first, the contents follow after half way.
- **[every-frame-is-code](https://github.com/kiselas/every-frame-is-code):** give each element a role (lead, support, ambient or still anchor) and write an event table before animating. Only two of its roughly 80 files were read, with long lines cut.
- **[motion-video-kit](https://github.com/echris6/motion-video-kit):** notes on 28 launch films; the idea of one persistent object carrying the story.

## 5.9 Three.js and 3D

| Repository | Take from it | Watch out for |
|---|---|---|
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | Current API, lighting, performance | General purpose, no art direction |
| [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills) | Camera direction, glass optics, exposure | Advanced |
| [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max) | "Is the subject clear?" review checklist | Part of its data was not read |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) and [drei](https://github.com/pmndrs/drei) | Ready-made staging, lighting, scroll controls | One documented example runs faster on 120 Hz screens |
| [freshtechbro/claudedesignskills](https://github.com/freshtechbro/claudedesignskills) | Broad overview | Several outdated statements |

## 5.10 Where the sources disagree, and the ruling

These rulings are used everywhere in this guide. `MSY synthesis`

| Question | The split | Ruling |
|---|---|---|
| **Easing for exits** | Accelerate away, or ease out? | Ease out and shorter in interfaces. Accelerate only when something large leaves the screen in the cinematic lane. |
| **Press scale** | .80 to .99 | .97. Icon buttons .95, wide surfaces .99. |
| **Hover** | Lift, scale or colour | Colour or light first. An image may zoom to 1.03 inside its frame. |
| **Dialog duration** | 200 to 600 ms | 250 ms in, 180 ms out |
| **Stagger inside a menu** | Some do it | Don't. It looks like loading. |
| **Stagger between sections** | 30 to 100 ms | 60 ms, or 100 ms for hero elements |
| **Overshoot** | Everywhere, or never | Only after a flick, and once per scene in films |
| **Reduced motion** | Remove everything, or replace | Replace movement with a short fade |
| **Animating blur** | Banned, or encouraged | 2 to 4 px on small elements. Keep `backdrop-filter` values constant and fade the surface instead. |
| **Easing on scrubbed scroll** | `none`, or shaped | `none` for sequences and cameras |
| **Glass that grows or shrinks when pressed** | Both | Shrink solid buttons. Only floating glass controls may grow slightly. |

## 5.11 Errors found in popular repositories

Don't copy these. Each was checked against source code or worked out numerically by the reading agents.

| Claim | Reality |
|---|---|
| `cubic-bezier(.25,.1,.25,1)` is an "Apple HIG" or "couture" curve | It is the CSS keyword `ease` |
| Stiffness 300, damping 20 is "the Apple spring" | Its damping ratio is 0.58, much bouncier than Apple's defaults |
| Motion's default spring is 300/20 | Without options it is 100/10. For `x` and `y` with no transition it is 500/25. |
| "Damping 50 is critically damped at stiffness 300" | Critical damping there is 34.6 |
| SplitText and MorphSVG are paid | Every GSAP plugin is now free under GreenSock's own licence |
| `ScrollTrigger.matchMedia()` | Deprecated. Use `gsap.matchMedia()`. |
| `gsap.set(autoAlpha: 0)` followed by `gsap.from(autoAlpha: 0)` | Animates 0 to 0, so the element stays hidden |
| `var()` easing inside `@keyframes` | One repository measured Chromium ignoring it. Write the curve out there. |
| `THREE.Clock`, `RGBELoader` | Replaced by `THREE.Timer` and `HDRLoader` |
| `lerp(x, target, 0.1)` every frame | Runs faster on a 120 Hz screen. Include the elapsed time. |

## 5.12 Skills for Cursor, Codex, Windsurf, OpenClaw and Copilot

You asked for resources beyond Claude. The search covered them, and the result is thin:

- **Cursor:** the largest rule collection, [awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules), has 257 rules and none dedicated to animation. Fifteen mention it, mostly in one generic line.
- **GitHub Copilot:** [awesome-copilot](https://github.com/github/awesome-copilot) has a solid GSAP and Framer scroll skill. Its "premium frontend" skill pushes preloaders, custom cursors and grain, which goes against your brief.
- **Codex:** [pixel2motion](https://github.com/nolangz/pixel2motion) (logo reveals) and [line-art-animation](https://github.com/JDhruv14/line-art-animation) support it directly.
- **OpenClaw:** ClawHub lists motion skills, but their raw files returned 404. Only summaries were seen.
- **Windsurf:** no dedicated motion skill was found.

The good motion skills are now written in the shared `SKILL.md` format and work with any of these agents.
