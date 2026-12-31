# 22. Source documentation index

Official documentation and talks. GitHub repositories are in chapter 21, videos by DNYX in chapter 23.

**How much was read**

| Label | Meaning |
|---|---|
| **Full** | Every line |
| **Mostly** | All but a stated part |
| **Motion parts** | Searched for motion topics, and only those passages were read |
| **Summary** | Read through a tool that returns a summary, not the original text |

All of it was read on 30 and 31 December 2026.

## 22.1 Apple: Human Interface Guidelines

| Page | Read | Used for |
|---|---|---|
| [Motion](https://developer.apple.com/design/human-interface-guidelines/motion) | Full | Purpose, brevity, cancelling, frequent actions |
| [Materials](https://developer.apple.com/design/human-interface-guidelines/materials) | Full | Where glass belongs, regular and clear variants |
| [Loading](https://developer.apple.com/design/human-interface-guidelines/loading) | Full | Placeholders first |
| [Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | Full | Bars and spinners |
| [Modality](https://developer.apple.com/design/human-interface-guidelines/modality) | Full | When to interrupt |
| [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback) | Full | Confirming results |
| [Launching](https://developer.apple.com/design/human-interface-guidelines/launching) | Full | Launch screens |
| [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) | Full | First use |
| [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) | Motion parts | Reduce Motion, touch target sizes |
| [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) | Motion parts | Press states |
| [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles) | Motion parts | State without colour alone |
| [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) | Motion parts | Presentation |
| [Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures) | Motion parts | Direct manipulation |
| [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Motion parts | Adapting layouts |
| [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout) | Motion parts | Depth on visionOS |
| [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) | Motion parts, plus the tracking table | Letter spacing |
| [Color](https://developer.apple.com/design/human-interface-guidelines/color) | Motion parts | Meaning of colour |
| [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) | Motion parts | Matching feedback to movement |

## 22.2 Apple: developer documentation

| Page | Read | Used for |
|---|---|---|
| [Spring](https://developer.apple.com/documentation/swiftui/spring) | Full | Conversion formulas (chapter 9) |
| [Animation](https://developer.apple.com/documentation/swiftui/animation) | Full | Default behaviour |
| [Controlling the timing and movements of your animations](https://developer.apple.com/documentation/swiftui/controlling-the-timing-and-movements-of-your-animations) | Mostly: the last third of the keyframe part was cut off | Phases and keyframes |
| [PhaseAnimator](https://developer.apple.com/documentation/swiftui/phaseanimator) and [KeyframeAnimator](https://developer.apple.com/documentation/swiftui/keyframeanimator) | Full | Multi-step animation |
| [matchedGeometryEffect](https://developer.apple.com/documentation/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:)) | Full | Shared elements |
| [NavigationTransition](https://developer.apple.com/documentation/swiftui/navigationtransition) | Full | Zoom navigation |
| [glassEffect](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:)) | Full | Glass API |
| [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views) | Full | Grouping and morphing glass |
| [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) | First half | Design rules |
| `scrollTransition` | **Not read.** The page address returned an error. | |

I also downloaded the reference pages for `UISpringTimingParameters`, `UIViewPropertyAnimator`, `CASpringAnimation` and UIKit's *Animation and haptics*. They only list settings, and no advice in this guide depends on them.

## 22.3 Apple: conference talks

I read the official transcripts. I did not watch the video pictures.

| Talk | Read | Main lesson |
|---|---|---|
| [Designing Fluid Interfaces](https://developer.apple.com/videos/play/wwdc2018/803/) (2018) | Full | Interruptible, gesture-led motion. The most important source in this list. |
| [Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/) (2023) | Full | Duration and bounce instead of stiffness and damping |
| [Explore SwiftUI animation](https://developer.apple.com/videos/play/wwdc2023/10156/) (2023) | Mostly: the first four minutes were skipped | Springs keep speed when redirected. Curves do not. |
| [Wind your way through advanced animations](https://developer.apple.com/videos/play/wwdc2023/10157/) (2023) | Full | Springs, phases or keyframes |
| [Enhance your UI animations and transitions](https://developer.apple.com/videos/play/wwdc2024/10145/) (2024) | Full | Transitions that can start at any time |
| [Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/) (2025) | Full | How the material behaves |
| [Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356/) (2025) | Full | Concentric corners, sheets |
| [Build a SwiftUI app with the new design](https://developer.apple.com/videos/play/wwdc2025/323/) (2025) | Full | Glass containers, shrinking tab bars |

## 22.4 Apple: product websites

I downloaded 14 production stylesheets from five pages and counted what they contain. The results are in section 6.1.

[Home](https://www.apple.com/), [iPhone](https://www.apple.com/iphone/), [AirPods Pro](https://www.apple.com/airpods-pro/), [Apple Vision Pro](https://www.apple.com/apple-vision-pro/), [MacBook Pro](https://www.apple.com/macbook-pro/)

This covers CSS only. Movement that Apple controls with JavaScript is not in the numbers.

## 22.5 Web platform and libraries

| Page | Read | Used for |
|---|---|---|
| Motion: [Transitions](https://motion.dev/docs/react-transitions) | Full | Spring options, velocity |
| Motion: [Layout animation](https://motion.dev/docs/react-layout-animations) | Full | Shared elements, distortion, comparison with View Transitions |
| Motion: [AnimatePresence](https://motion.dev/docs/react-animate-presence) | Mostly: the last section on `mode` was not read | Exits, `inert` |
| Motion: [Scroll animation](https://motion.dev/docs/react-scroll-animations) | Full | Scroll-linked values |
| Motion: [Accessibility](https://motion.dev/docs/react-accessibility) | Full | Reduced motion |
| Motion: [Performance](https://motion.dev/docs/performance) | Full | What runs off the main thread |
| MDN: [Using the View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using) | Mostly: the later JavaScript examples were not read | Snapshots, names, cross-page setup |
| MDN: [Scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations) | Overview page | Scroll timelines |
| MDN: [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) | Mostly | Where each system hides the setting |
| web.dev: [High-performance CSS animations](https://web.dev/articles/animations-guide) | Mostly | Cheap and expensive properties |
| [Web features explorer](https://web-platform-dx.github.io/web-features-explorer/) | Summary | Browser versions (7.13) |
| GSAP: [Standard licence](https://gsap.com/community/standard-license/) | Summary | Free for commercial use, with its conditions |

GSAP, Three.js, React Three Fiber, Lenis, Lottie and Rive were studied through their repositories and official agent skills (chapter 21), not their documentation websites.

## 22.6 Standards

The accessibility rules in chapter 18 cite [WCAG 2.2](https://www.w3.org/TR/WCAG22/) criteria by number. Those came from repositories and general knowledge. I did not read the standard itself for this project.
