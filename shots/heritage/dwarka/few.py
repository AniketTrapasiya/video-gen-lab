"""python3 few.py <ep> <a,b,c> <out.jpg>: a few pictures of an episode side by side, plus its poster."""
import sys
from pathlib import Path
from PIL import Image
H=Path(__file__).resolve().parent; ep,L,o=sys.argv[1:4]; L=L.split(','); F=[H/'pics'/ep/f'{k}.png' for k in L]+[H/'posters'/f'{ep}.jpg']
c=Image.new('RGB',(min(len(F),9)*224,((len(F)-1)//9+1)*394))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((220,391)),(i%9*224,i//9*394))
c.save(o,quality=90)
