"""python3 upload_text_v2.py <folder> : write yt-title.txt, tags.txt, caption.txt for a scheduled folder from
covers_v2_text/<folder>.txt (sections split by lines '=== title', '=== tags', '=== caption').
Old files kept once as *-v1.txt. Caption is written LAST (the uploader treats cover-v1 + caption-v1 as ready).
Checks: Roman only, title <= 100, tags <= 430, no filler tags, gta + gta6 present."""
import re, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; SCHED = Path.home() / '.local/share/video-gen-lab/scheduled'
BAD = ['newcontent', 'new content', 'viral', 'trending', 'explorepage', 'latestreels', 'newreels', 'latest shorts', 'fyp', 'reelsviral', 'viralreels']
def load(folder):
    t = (HERE / 'covers_v2_text' / f'{folder}.txt').read_text()
    parts = dict((m.group(1), m.group(2).strip()) for m in re.finditer(r'^=== (\w+)\n(.*?)(?=^=== |\Z)', t, re.S | re.M))
    return parts['title'], parts['tags'], parts['caption']
def check(title, tags, cap):
    allt = title + tags + cap
    assert not re.search('[\u0900-\u097F]', allt), 'Devanagari'
    assert len(title) <= 100, f'title {len(title)}'
    assert len(tags) <= 430, f'tags {len(tags)}'
    low = (tags + ' ' + cap).lower()
    for b in BAD: assert b not in low, f'filler {b}'
    tl = [x.strip().lower() for x in tags.split(',')]
    assert 'gta' in tl and 'gta6' in tl, 'gta tags'
    hs = re.findall(r'#\w+', cap.splitlines()[-1]); assert '#gta' in [h.lower() for h in hs] and '#gta6' in [h.lower() for h in hs] and len(hs) <= 15, hs
def write(folder, only=None):
    title, tags, cap = load(folder); check(title, tags, cap); d = SCHED / folder
    for name, txt in (('yt-title', title), ('tags', tags), ('caption', cap)):
        if only and name not in only: continue
        f = d / f'{name}.txt'; b = d / f"{name}-{'v1' if folder.startswith(('en-', 'poison-')) else 'v2'}.txt"
        if f.exists() and not b.exists(): shutil.copy2(f, b)
        f.write_text(txt + '\n')
    print(folder, len(title), len(tags), 'ok')
if __name__ == '__main__':
    for a in sys.argv[1:]: write(a)
