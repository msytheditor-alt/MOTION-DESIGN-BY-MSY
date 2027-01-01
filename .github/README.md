# Motion Design by MSY

A motion-design guide and a Claude Code skill for building calm, premium, Apple-inspired interface animation and product videos. It gives exact timings, easing curves, springs, working code and recipes.

## What is inside

| Path | What it is |
|---|---|
| [MOTION DESIGN BY MSY.md](../MOTION%20DESIGN%20BY%20MSY.md) | The complete guide, 27 chapters |
| [motion-design-by-msy/](../motion-design-by-msy) | The same knowledge as a Claude Code skill |
| [research/](../research) | The source text the guide and skill are built from |

## Install the skill

New here? It takes three steps, and you don't need Git.

### 1. Get Claude Code

The skill runs inside [Claude Code](https://claude.com/claude-code). Install that first if you don't have it.

### 2. Install the skill

Copy the whole block for your computer, paste it and press Enter. It works from any folder and downloads everything it needs, which can take a minute on a slow connection.

**Windows:** open **PowerShell** from the Start menu.

```powershell
$url = "https://github.com/msytheditor-alt/MOTION-DESIGN-BY-MSY/archive/refs/heads/main.zip"
$tmp = "$env:TEMP\msy-skill"
$skills = "$HOME\.claude\skills"
New-Item -ItemType Directory -Force $tmp, $skills | Out-Null
Invoke-WebRequest -UseBasicParsing $url -OutFile "$tmp\main.zip"
Expand-Archive -Force "$tmp\main.zip" $tmp
Copy-Item -Recurse -Force "$tmp\MOTION-DESIGN-BY-MSY-main\motion-design-by-msy" $skills
if (Test-Path "$skills\motion-design-by-msy\SKILL.md") { "Installed" } else { "Not installed" }
```

**macOS or Linux:** open **Terminal**.

```bash
mkdir -p ~/.claude/skills
curl -fsSL https://github.com/msytheditor-alt/MOTION-DESIGN-BY-MSY/archive/refs/heads/main.tar.gz | tar -xz -C ~/.claude/skills --strip-components=1 MOTION-DESIGN-BY-MSY-main/motion-design-by-msy
ls ~/.claude/skills/motion-design-by-msy/SKILL.md && echo "Installed"
```

When it says `Installed`, it worked.

**By hand:** choose **Code**, then **Download ZIP** at the top of this page, and unzip it. Copy the `motion-design-by-msy` folder from inside it (the one with `SKILL.md` directly inside) into `.claude\skills` in your user folder.

### 3. Use it

Close Claude Code if it is open, and start it again. Then type `/motion-design-by-msy` followed by what you want:

```text
/motion-design-by-msy Build a landing page hero for a coffee shop, with a calm, premium entrance animation.
```

After that, Claude also uses the skill by itself when you ask for interface, animation or video work. You can name video styles too: *"Use flying-words for the opening, crash-zoom-punch for the product reveal, and spotlight-hero-card for the final showcase."*

**To update,** run the block from step 2 again. **To remove it,** delete the `motion-design-by-msy` folder from `.claude/skills` in your user folder.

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
