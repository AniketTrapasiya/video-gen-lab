"""python3 sheet.py <story folder> <part> <out.jpg>: labelled contact sheet of the pictures drawn so far"""
import sys, importlib
from pathlib import Path
from PIL import Image, ImageDraw
d, n, out = sys.argv[1:4]; H = Path(__file__).resolve().parent / d; sys.path.insert(0, str(H)); m = importlib.import_module(n)
ks = [k for k in m.P if (H / 'pics' / n / f'{k}.png').exists()]; W, h, c = 200, 356, 9; s = Image.new('RGB', (W * c, (h + 18) * ((len(ks) + c - 1) // c)), 'white'); dr = ImageDraw.Draw(s)
for i, k in enumerate(ks): x, y = i % c * W, i // c * (h + 18); s.paste(Image.open(H / 'pics' / n / f'{k}.png').convert('RGB').resize((W, h)), (x, y)); dr.text((x + 4, y + h + 3), k, fill='black')
s.save(out, quality=88); print(len(ks), 'of', len(m.P))
