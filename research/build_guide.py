"""Rebuild the guide and the skill from research/draft/. Run: python research/build_guide.py"""
import re, glob, os, sys, shutil
R=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(R)
txt=lambda p: open(p,encoding='utf8').read().strip()
ch=[txt(p) for p in sorted(glob.glob(os.path.join(R,'draft','[0-9][0-9]-*.md')))]
assert len(ch)==25,len(ch)
sys.path.insert(0,os.path.join(R,'shotcraft'))
import build_shotcraft as sc
ch.append(sc.chapter()); apple=txt(os.path.join(R,'apple-ui','chapter.md')); ch.append(apple); ch_skill=ch[:25]+[sc.chapter(full=False),apple]
slug=lambda h: re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-')
heads=[c.splitlines()[0][2:] for c in ch]
toc='\n'.join(f'- [{h}](#{slug(h)})' for h in heads)
body='\n\n---\n\n'.join(ch)
guide=f'# MOTION DESIGN BY MSY\n\nA motion-design knowledge base. Researched on 30 and 31 December 2026, with the Apple UI chapter added on 1 January 2027.\n\n## Contents\n\n{toc}\n\n---\n\n{body}\n'
body_skill='\n\n---\n\n'.join(ch_skill)
rules=ch[24].split('\n',1)[1].strip()
desc=("MSY's motion-design system: DNYX Studios and Apple-inspired UI animation with exact timings, easings, springs, tested code and recipes. "
"Use every time you design, build, restyle or review anything visual or interactive: websites, landing pages, dashboards, app interfaces, product showcases, navigation, "
"components, buttons, modals, page transitions, scroll effects, text animation, glass effects, micro-interactions, launch videos, Remotion or HyperFrames videos, any UI animation, iPhone-style screens, Liquid Glass, the Dynamic Island, or a named Video ShotCraft style such as flying-words. "
"Use it for frontend work even when the user does not mention motion or animation.")
skill=f'''---
name: motion-design-by-msy
description: "{desc}"
---

# Motion design by MSY: how to use this skill

1. Follow the rules directly below on every project. They win over anything later in this file.
2. Decide the lane first: **interface** (the user is driving) or **cinematic** (the page tells a story).
3. Find the chapter for the job in section 1.1 and use its values and code. Do not invent new numbers.
4. **If the user names a Video ShotCraft style (such as `flying-words`) or describes a video effect, use chapter 26:** find the exact ID in 26.4, then open that category's file in the `shotcraft` folder beside this file. Never rename an ID. **For a whole video, read 26.6 first:** several main styles, few supporting ones, and a scene plan approved before animating. Check the plan and the finished video against 15.7.
5. **For anything that should look like an iPhone app or Apple's current style, use chapter 27:** sizes, colours, glass, the Dynamic Island and Apple's own symbol timings.
6. Always include reduced motion, keyboard use and cleanup.
7. Run the checklists in 19.6 and 25.8 before saying the work is finished.
8. In a long conversation Claude Code may keep only the first part of this file. If the chapters are gone, read `~/.claude/skills/motion-design-by-msy/SKILL.md` again, only the chapter you need.
9. Web versions of DNYX's films are translations. Never present them as DNYX's own code.

{rules}

---

# The complete guide

{toc}

---

{body_skill}
'''
skill=re.sub(r'\$(?=\d)','&#36;',skill)
assert '!`' not in skill and '$ARGUMENTS' not in skill and '${CLAUDE' not in skill
out=[os.path.join(ROOT,'MOTION DESIGN BY MSY.md'),os.path.join(ROOT,'motion-design-by-msy','SKILL.md'),os.path.join(os.path.expanduser('~'),'.claude','skills','motion-design-by-msy','SKILL.md')]
for p,t in zip(out,[guide,skill,skill]):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8',newline='\n').write(t); print(len(t.splitlines()),'lines',len(t.encode()),'bytes',p)
for base in (os.path.dirname(out[1]),os.path.dirname(out[2])):
    os.makedirs(os.path.join(base,'shotcraft'),exist_ok=True)
    for n,t in sc.files().items(): open(os.path.join(base,'shotcraft',n),'w',encoding='utf8',newline='\n').write(re.sub(r'\$(?=\d)','&#36;',t))
    shutil.copyfile(os.path.join(R,'shotcraft','example-hyperframes.html'),os.path.join(base,'shotcraft','example-hyperframes.html'))
print('description',len(desc)); print('\n'.join(heads))
