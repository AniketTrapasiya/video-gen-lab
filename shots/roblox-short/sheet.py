"""Contact sheet from a folder of test pictures: python3 sheet.py <folder> <out.jpg> [columns]"""
import sys,glob
from PIL import Image,ImageDraw
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 8; key=lambda f:(int(''.join(c for c in f.split('/')[-2] if c.isdigit())),f)
fs=sorted(glob.glob(d+'/*/*.png'),key=key); w=1900//n-4; h=w*16//9; S=Image.new('RGB',(n*(w+4),((len(fs)+n-1)//n)*(h+4)))
for i,f in enumerate(fs):
    m=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(m).text((4,4),f.split('/')[-2]+' '+f[-8:-4],fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,((i%n)*(w+4),(i//n)*(h+4)))
S.save(o,quality=90); print(len(fs))
