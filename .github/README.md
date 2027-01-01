# Motion Design by MSY

A motion-design guide and a Claude Code skill for building calm, premium, Apple-inspired interface animation and product videos. It gives exact timings, easing curves, springs, working code and recipes.

## What is inside

| Path | What it is |
|---|---|
| [MOTION DESIGN BY MSY.md](../MOTION%20DESIGN%20BY%20MSY.md) | The complete guide, 27 chapters |
| [motion-design-by-msy/](../motion-design-by-msy) | The same knowledge as a Claude Code skill |
| [research/](../research) | The source text the guide and skill are built from |

## Install the skill

New here? It takes three steps, with no commands to type.

### 1. Get Claude Code

The skill runs inside [Claude Code](https://claude.com/claude-code). Install it and open it once, so that it creates its settings folder.

### 2. Download the skill and copy it in

1. **[Download the ZIP](https://github.com/msytheditor-alt/MOTION-DESIGN-BY-MSY/archive/refs/heads/main.zip)**, or choose **Code**, then **Download ZIP** at the top of this page.
2. **Unzip it.** On Windows, right-click the file and choose **Extract All**. On a Mac, double-click it.
3. **Open the unzipped folder and copy the `motion-design-by-msy` folder.** It's the small-letter one, with `SKILL.md` directly inside.
4. **Open your Claude folder:**
   - **Windows:** open File Explorer, click the address bar, paste `%USERPROFILE%\.claude` and press Enter.
   - **Mac:** in Finder, choose **Go**, then **Go to Folder**, paste `~/.claude` and press Enter.
5. **Open the `skills` folder inside it.** If there isn't one, make a new folder and name it `skills`.
6. **Paste the `motion-design-by-msy` folder there.**

It should end up like this:

```text
.claude
└── skills
    └── motion-design-by-msy
        ├── SKILL.md
        └── shotcraft
```

If you see `MOTION-DESIGN-BY-MSY-main` inside `skills`, you copied the outer folder. Copy the `motion-design-by-msy` folder from inside it instead.

### 3. Use it

Close Claude Code if it is open, and start it again. Then type `/motion-design-by-msy` followed by what you want:

```text
/motion-design-by-msy Build a landing page hero for a coffee shop, with a calm, premium entrance animation.
```

After that, Claude also uses the skill by itself when you ask for interface, animation or video work. You can name video styles too: *"Use flying-words for the opening, crash-zoom-punch for the product reveal, and spotlight-hero-card for the final showcase."*

**To update,** download the ZIP again and replace the old folder. **To remove it,** delete the `motion-design-by-msy` folder from `.claude/skills` in your user folder.

## What the guide covers

- Timing, easing and springs, with values to copy
- Apple's current iPhone interface: colours, type, Liquid Glass, bars, sheets, menus, the Dynamic Island and measured symbol animations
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
