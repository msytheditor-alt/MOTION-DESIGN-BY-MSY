# 25. Final motion-design rules for MSY

If you read only one chapter before starting work, read this one.

## 25.1 The test before anything moves

1. **What is this motion for?** Feedback, continuity, hierarchy, explanation or character. No answer means no animation.
2. **Who is driving?** The user (interface lane) or the story (cinematic lane).
3. **How often will one person see it?** Every day means almost nothing. Once means you may be bold.
4. **Is the still version already good?** If not, fix that first.

## 25.2 The eight principles

| Principle | In practice |
|---|---|
| **Purposeful motion** | Every animation has one of the five jobs. |
| **Natural movement** | Things start from where they are, slow down as they land, and keep the speed of the hand that threw them. |
| **Consistency** | Use the tokens in chapter 8. The same action always moves the same way. |
| **Responsiveness** | Something changes within 100 ms of every touch. Any animation can be interrupted. |
| **Visual continuity** | Objects become other objects. What leaves in one direction is followed from the opposite side. |
| **Hierarchy** | One main movement at a time. The most important thing moves first or moves most. |
| **Restraint** | One peak per page. When unsure, remove it. |
| **Performance** | Animate `transform` and `opacity`. If it drops frames, make it simpler. |

## 25.3 The numbers to remember

| Situation | Value |
|---|---|
| Press | `scale(.97)`, 80 ms down, 150 ms back |
| Hover | 120 ms in, 200 ms out, colour first |
| Menu | 220 ms in, 150 ms out |
| Dialog | 250 ms in, 180 ms out, from `scale(.96)` |
| Sheet | 400 ms in, 250 ms out |
| Section reveal | 600 ms, 16 px, 60 ms apart |
| Hero | 800 ms, 24 px, 100 ms apart |
| Default easing | `cubic-bezier(.22, 1, .36, 1)` |
| Default spring | `visualDuration: .3, bounce: 0` |
| Exits | Always shorter and quieter than entrances |

## 25.4 How to use each visual property

| Property | Interface | Cinematic | Watch out for |
|---|---|---|---|
| **Opacity** | On nearly every entrance, 120 to 250 ms | Shorter than the movement it goes with | A fade alone says "loading", not "arriving" |
| **Translation** | 4 to 16 px | 16 to 60 px | Long journeys on small things look like slides |
| **Scale** | .96 to 1 | .7 to 1.3 across a cut | Never from 0. Never on text people are reading. |
| **Rotation** | Icons only, when the turn means something | Up to 10°, on a photo or card that settles flat | Spinning as decoration |
| **Blur** | 2 px, only between two states | 8 to 14 px, only on a cut | Blur at rest, or on large areas |
| **Shadow** | Grows when something lifts | Soft and wide under a hero object | Fade a second shadow; don't animate `box-shadow` |
| **Gradient** | Almost never | One soft light, moving slowly | Purple-to-blue washes look generated |
| **Glass** | Navigation and floating controls only | One surface over rich imagery | Glass on glass, glass over plain colour |
| **Depth** | Dim or shrink what is behind | Camera moves, focus blur, 8 to 20° tilt | Tilting anything people need to use |
| **Stagger** | Groups that arrive, 30 to 60 ms | Words and cards, 67 to 170 ms | Never on controls or menus |

### Combining them without excess

- **Two properties is normal, three is the limit, four needs a reason.** The usual pair is opacity with one movement.
- **Movement leads and opacity supports.** Opacity finishes first.
- **Bounce one property at most.** Never bounce opacity, colour or blur.
- **If blur and scale are both working, remove the travel.**
- **One accent colour, only while moving.**
- Squint at it. If you can name the effect, it is too strong. If you only notice that it feels good, stop.

## 25.5 Always

- Start from the element the user touched.
- Let every animation be interrupted and reversed.
- Animate size and radius when a shape changes. Never stretch it with scale.
- Hold still long enough to read: about 0.3 seconds per word, plus one second.
- Replace movement with a short fade for people who ask for reduced motion.
- Keep content visible without JavaScript.
- Watch it at one tenth of the speed before calling it finished.

## 25.6 Never

- Bounce in menus, forms or dashboards
- Anything that spins without a reason
- The same fade-up on every section
- Scroll hijacking, preloaders for ordinary pages, or custom cursors over real controls
- A cinematic curve on a click
- `transition: all`
- `ease-in` on anything the user is waiting for
- Several glowing gradients, or glass everywhere
- An effect because a library offers it

## 25.7 When DNYX and Apple disagree

They rarely do. When it happens:

1. **Is the user driving?** Follow Apple: immediate, interruptible, no bounce.
2. **Is it a story?** Follow DNYX: velocity cuts, morphs, a moving camera.
3. **Still unsure?** Look at how [DNYX's own website](https://www.dnyxstudios.com/) behaves. Even DNYX chooses the quiet option when people have work to do.

## 25.8 Before delivery

- [ ] Every animation has a job, and I can say it in one sentence.
- [ ] There is exactly one peak moment, or none.
- [ ] Every duration and curve comes from the tokens.
- [ ] Nothing I click waits for an animation.
- [ ] I interrupted every animation half way.
- [ ] I used it with only the keyboard.
- [ ] I tested reduced motion.
- [ ] I tested on a real, mid-range phone.
- [ ] I removed one thing.
