# How the guide is built

`MOTION DESIGN BY MSY.md` and `motion-design-by-msy/` are generated. Edit the files here, then run this from the main folder:

```bash
python research/build_guide.py
```

It needs only Python 3. It also updates the skill installed in your own `~/.claude/skills` folder.

| Path | Contents |
|---|---|
| `draft/01` to `draft/25` | Chapters 1 to 25, one file each |
| `shotcraft/intro.md`, `groups.md`, `example.md` | The written parts of chapter 26 |
| `apple-ui/chapter.md` | Chapter 27, the Apple interface |
| `shotcraft/entries/` | One record for each of the 150 Video ShotCraft styles |
| `shotcraft/styles.json` | Official IDs, categories and file paths from the ShotCraft repository |
| `shotcraft/example-hyperframes.html` | The worked example, tested in HyperFrames |
| `build_guide.py`, `shotcraft/build_shotcraft.py` | The build scripts |

**Rules for editing**

- Never rename a ShotCraft ID.
- Describe only what was seen in the clip or read in the code. Say so when something was not checked.
- In an entry, `viewed` says how much of the clip was seen and `code` says whether the demo code was read in `full` or in `part`.
