# Motion Design by MSY

A motion-design guide and a Claude Code skill for building calm, premium, Apple-inspired interface animation and product videos. It gives exact timings, easing curves, springs, working code and recipes.

## What is inside

| Path | What it is |
|---|---|
| [MOTION DESIGN BY MSY.md](../MOTION%20DESIGN%20BY%20MSY.md) | The complete guide, 26 chapters |
| [motion-design-by-msy/](../motion-design-by-msy) | The same knowledge as a Claude Code skill |
| [research/](../research) | The source text the guide and skill are built from |

## Install the skill

Copy the `motion-design-by-msy` folder into your personal skills folder:

```bash
# macOS or Linux
mkdir -p ~/.claude/skills && cp -r motion-design-by-msy ~/.claude/skills/
```

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force motion-design-by-msy "$HOME\.claude\skills\"
```

Start a new Claude Code session. Claude uses the skill for interface and animation work, or type `/motion-design-by-msy`.

Try: *"Use flying-words for the opening, crash-zoom-punch for the product reveal, and spotlight-hero-card for the final showcase."*

## What the guide covers

- Timing, easing and springs, with values to copy
- Micro-interactions, transitions, scroll, typography, glass and depth
- A study of DNYX Studios' films and of Apple's published design guidance
- All 150 styles of [Video ShotCraft](https://github.com/Vincentwei1021/video-shotcraft), searchable by describing the effect
- Performance, reduced motion and accessibility checks

Section 1.4 of the guide lists what could not be watched or tested.

## Change the guide

Edit the files in `research/`, not the finished guide or `SKILL.md`, then run:

```bash
python research/build_guide.py
```

This rebuilds the guide, the skill folder, and the copy installed in your own `~/.claude/skills`.

## Licence

[MIT](../LICENSE) for the original work. Video ShotCraft is Apache-2.0; see [third-party notices](../THIRD-PARTY-NOTICES.md).
