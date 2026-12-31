"""Builds chapter 26 from research/shotcraft/. Used by build_guide.py."""
import json,os,glob,re
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda n: open(os.path.join(H,n),encoding='utf8').read().strip()
GH='https://github.com/Vincentwei1021/video-shotcraft/blob/main/'; PV='https://vincentwei1021.github.io/video-shotcraft/media/'
CATS=[('opening','Opening & Brand'),('typography','Typography'),('ui-entrance','UI Entrance'),('camera','Camera'),('data','Data Visualization'),('interaction','Interaction'),('transition','Transitions'),('rhythm','Rhythm'),('effects','Light & Emphasis'),('outro','Outro')]
FIT={'calm':'Calm: use as it is','adapt':'Adapt: tone it down first','loud':'Loud: only on request'}
def load():
    S=json.loads(rd('styles.json')); E={}
    for f in sorted(glob.glob(os.path.join(H,'entries','*.json'))):
        for d in json.load(open(f,encoding='utf8')):
            E.setdefault(d['id'],d)
    ids={s['id'] for s in S}; assert len(S)==150 and len(ids)==150 and set(E)<=ids
    return S,E
def seen(d):
    v=(d or {}).get('viewed','NOT VIEWED').lower()
    return 'none' if 'not viewed' in v else 'part' if 'part' in v else 'whole'
dash=lambda t: re.sub(r'\s*[\u2014\u2013]\s*',', ',t).strip()
def entry(s,d,h='####'):
    i=s['id']; card='' if s['card']==i else f' · card `{s["card"]}`'
    recipe=f'[recipe]({GH}{s["src"]})'; prev=f'[preview]({PV}{i}.mp4)'
    L=[f'{h} `{i}`','']
    if not d:
        return '\n'.join(L+[f'*Official description only; not analysed.* {dash(s["en"])}{card}','',f'{recipe} · {prev}'])
    code=' · '.join(f'[code{" "+str(k+1) if len(d["demo"])>1 else ""}]({GH}{p})' for k,p in enumerate(d['demo'])) or 'no demo file'
    note={'whole':'','part':' · *only the opening part of the clip was viewed*','none':' · *clip not viewed; description from the recipe and code*'}[seen(d)]
    L+=[f'{recipe} · {prev} · {code}{card} · {FIT.get(d["fit"],d["fit"])}{note}','',
        f'- **What you see:** {dash(d["sees"])}',f'- **How it works:** {dash(d["how"])}',f'- **Timing (30 fps):** {dash(d["timing"])}',f'- **Use for:** {dash(d["use"])}',
        '- **Combine with:** '+'; '.join(f'`{c["id"]}` ({dash(c["why"]).rstrip(".")})' for c in d['combine']),f'- **Choose it instead of:** {dash(d["differs"])}',
        f'- **Needs:** {dash(d["deps"])}',f'- **Watch out:** {dash(d["traps"])}']
    if d.get('mismatch'): L.append(f'- **Recipe, code and clip disagree:** {dash(d["mismatch"])}')
    return '\n'.join(L)
def lookup(S,E):
    o=['## 26.4 Find a style by describing it','','Search this list for the words the user used. One line per style: ID, then what people might call it.']
    for c,n in CATS:
        o+=['',f'### {n}','']
        for s in S:
            if s['category']==c:
                d=E.get(s['id']); k=', '.join(d['keywords']) if d else dash(s['en'])
                o.append(f'- `{s["id"]}`: {k}'+(f' **({d["fit"]})**' if d else ''))
    return '\n'.join(o)
def catalogue(S,E,c,n,h='###'):
    L=[s for s in S if s['category']==c]
    return f'{h} {n} ({len(L)} styles)\n\n'+'\n\n'.join(entry(s,E.get(s['id']),h+'#') for s in L)
def coverage(S,E):
    c=Counter(seen(E.get(s['id'])) for s in S); n=len([s for s in S if s['id'] in E])
    miss=[f'`{s["id"]}`' for s in S if seen(E.get(s['id']))=='none']
    full=len([1 for d in E.values() if d.get('code')=='full']); none=[d['id'] for d in E.values() if not d['demo']]
    rest=150-full-len(none)
    t=[f'**How far each style was checked:** {n} of 150 have a full entry made from the recipe, the demo code and the preview clip. **{c["whole"]} clips were viewed from start to finish**'+(f', {c["part"]} only in part and {c["none"]} not at all' if c['part'] or c['none'] else '')+f', as evenly spaced still frames (about 20 per clip for most of them), not as live playback. Very fast moments can fall between two frames. **The demo code was read in full for {full} styles**'+(f' and for its timing and motion lines in {rest}' if rest else '')+(f'. {", ".join("`"+x+"`" for x in none)} has no demo code in the repository' if none else '')+'.']
    if miss: t+=['','<details><summary>Clips not viewed</summary>','',', '.join(miss),'','</details>']
    return '\n'.join(t)
def chapter(full=True):
    S,E=load(); ex=rd('example.md') if os.path.exists(os.path.join(H,'example.md')) else ''
    p=[rd('intro.md').replace('@@COVERAGE@@',coverage(S,E)).replace('@@EXAMPLE@@',ex).replace('@@HFPATH@@','motion-design-by-msy/shotcraft/example-hyperframes.html' if full else 'shotcraft/example-hyperframes.html'),lookup(S,E),rd('groups.md')]
    if full: p.append('## 26.7 The complete catalogue\n\n'+'\n\n'.join(catalogue(S,E,c,n) for c,n in CATS))
    else: p.append('## 26.7 The complete catalogue\n\nOne file per category, next to this file. Open only the one you need:\n\n'+'\n'.join(f'- [{n}](shotcraft/{c}.md)' for c,n in CATS))
    return '\n\n'.join(p)
def files():
    S,E=load(); return {c+'.md':f'# Video ShotCraft styles: {n}\n\nPart of the `motion-design-by-msy` skill. How to use these entries: sections 26.2 and 26.3 of SKILL.md.\n\n'+catalogue(S,E,c,n,'##')+'\n' for c,n in CATS}
if __name__=='__main__':
    S,E=load(); print('entries',len(E),Counter(seen(E.get(s['id'])) for s in S)); print('missing:',[s['id'] for s in S if s['id'] not in E]); print(len(chapter()),len(chapter(False)))
