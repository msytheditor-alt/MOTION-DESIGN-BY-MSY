# 3. Apple UI animation principles

Apple's motion feels premium for reasons that are written down. Most of this chapter comes from one talk, [Designing Fluid Interfaces (WWDC 2018)](https://developer.apple.com/videos/play/wwdc2018/803/), given by the designers of the iPhone X gesture interface, plus the [Motion page of the Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/motion).

The central idea: an interface feels fluid when it behaves like an extension of the person using it. People change their minds constantly, so the interface must be able to respond at any moment. Frame rate alone does not give you this.

## 3.1 The eight principles

| # | Principle | What Apple says | What it means on the web |
|---|---|---|---|
| 1 | **Respond instantly** | People are extremely sensitive to latency. Look for delays everywhere: taps, presses, swipes. | Show feedback on `pointerdown`, not on `click`. No debounce before visual feedback. |
| 2 | **Allow interruption and reversal** | Thought and gesture happen in parallel. Any transition can be redirected midway. | Use CSS transitions or springs for anything a user can toggle. Avoid `@keyframes` there: keyframes restart from zero. |
| 3 | **Keep space consistent** | Things leave and return along the same path. | If a panel enters from the right, it exits to the right. |
| 4 | **Hint in the direction of travel** | The in-between state should grow toward the final state. | A pressed card scales slightly toward its expanded form. Origins point at the trigger. |
| 5 | **Light input, amplified output** | A small flick should carry its momentum into a large result. | Use release velocity and momentum projection (chapter 9). |
| 6 | **Soft boundaries** | Rubberband at the edges, and hand over smoothly between one tracker and the next. | Resist dragging past a limit. Never stop dead. |
| 7 | **Smooth frames** | If an object moves too far between frames it strobes, even at 60 fps. Motion blur or stretch hides this. | Limit travel per frame. Large fast moves need blur, a fade, or a shorter distance. |
| 8 | **Behaviour, not animation** | Think of a conversation between person and object, not a prescribed curve. | Prefer springs with a target over fixed timelines for interactive elements. |

## 3.2 When bounce is allowed

This is the most misunderstood part of the Apple style. Apple's guidance is to **start with no overshoot at all** (100% damping) and add bounce only when the gesture that caused the motion had momentum.

Apple's own example is the Now Playing screen in Music:

| Trigger | Momentum? | Damping | Bounce value |
|---|---|---|---|
| Tap the mini player to open | No | 100% | 0 |
| Swipe down to dismiss | Yes | 80% | 0.2 |

**MSY rule:** a click never bounces. A flick may. One exception: a small symbol may bounce once to confirm a result, as Apple's own do (27.9). The button around it stays still.

[Animate with springs (WWDC 2023)](https://developer.apple.com/videos/play/wwdc2023/10158/) gives the scale: 0 is the recommended default, about 0.15 feels brisker without looking bouncy, about 0.3 is visibly bouncy, and anything above about 0.4 is likely too exaggerated for interface elements.

## 3.3 Rules from the Human Interface Guidelines

- **Purpose first.** Do not add motion for its own sake. Excess motion distracts and can make people physically uncomfortable.
- **Short and precise beats prominent.** A brief animation tied exactly to the action conveys more than a big one.
- **Leave frequent interactions alone.** Avoid custom motion on things people do constantly.
- **Never make people wait.** Every animation can be cancelled, especially one they will see again.
- **Motion is never the only signal.** Pair it with text, colour, icon or sound.
- **Match the gesture.** If something slid down to appear, people expect to push it up to dismiss it.
- **Always include a press state.** Without one a button feels broken ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)).
- **Avoid sustained oscillation**, particularly near 0.2 Hz (one cycle every five seconds), and keep strong motion away from the edges of the view. This is visionOS guidance, but it applies to large ambient backgrounds too.

## 3.4 Why it feels premium: the short answer

1. **Nothing jumps.** Position *and* velocity stay continuous. A spring is the only common animation type that guarantees this when it is interrupted or follows a gesture.
2. **Endings are invisible.** Apple describes a stop so gradual that you cannot tell when it happened. That long tail is what "smooth" means here.
3. **Properties do not finish together.** When an iPhone app opens, position, scale, corner radius and opacity each use their own spring and their own start and end time. Uniform timing is what makes amateur work look flat.
4. **Things come from somewhere.** Menus open from their button, sheets spring from the element that was tapped, details zoom from their thumbnail.
5. **Restraint.** The resting state is quiet. Motion appears only when it explains something.
6. **Weight matches meaning.** Photos feel light and apps feel heavy, because Apple gives larger or more important objects more mass.
7. **One family.** Every movement in a product shares the same character, so people learn it once.

## 3.5 Teaching with motion

- Clip content at the edge of a scroller to show there is more.
- Raise a draggable element onto its own plane (shadow, slight lift). A switch knob does this.
- Make the button's animation match the gesture. In Safari the close button slides the tab left, which teaches the swipe.
- Use explicit instructions only for a gesture that is used repeatedly.
