"""python3 sheet.py <ep> <out.jpg>: all pictures of an episode with their names."""
import sys, importlib
from pathlib import Path
from PIL import Image, ImageDraw
H=Path(__file__).resolve().parent; ep=sys.argv[1]; P=importlib.import_module(ep).P
n=[k for k in P if (H/'pics'/ep/f'{k}.png').exists()]; c=Image.new('RGB',(10*204,3*372)); d=ImageDraw.Draw(c)
for i,k in enumerate(n): x,y=i%10*204,i//10*372; c.paste(Image.open(H/'pics'/ep/f'{k}.png').convert('RGB').resize((200,356)),(x,y+14)); d.text((x+4,y),k,fill='yellow')
c.save(sys.argv[2],quality=90); print(ep,len(n),'of',len(P))
