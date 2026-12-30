"""Cover of lepakshi1: the whole pillar with the gap and its shadow visible above the title."""
from poster_d import *
im=Image.open(HERE/'pics/lepakshi1/up/hook.png').convert('RGB').resize((1080,1920),Image.LANCZOS)
c=ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(40))).enhance(.45)
s=.68; w,h=int(1080*s),int(1920*s); a=im.resize((w,h),Image.LANCZOS)
m=np.ones((h,w),np.float32); e=110; r=np.linspace(0,1,e); m[:,:e]*=r; m[:,-e:]*=r[::-1]; m[-150:]*=np.linspace(1,0,150)[:,None]
c.paste(a,((W-w)//2,0),Image.fromarray((m*255).astype(np.uint8))); c=ImageEnhance.Contrast(c).enhance(1.15); d=ImageDraw.Draw(c)
d.rounded_rectangle((50,70,330,190),28,fill=(210,20,20)); text(d,(190,125),'कहानी 1',74,'white',0)
text(d,(540,1300),'लेपाक्षी के रहस्य',112,(255,214,60),16); text(d,(540,1490),'लटकता खंभा',190,(255,60,40),18)
d.rounded_rectangle((90,1620,990,1750),30,fill=(0,0,0)); text(d,(540,1682),'ये खड़ा कैसे है?',72,(255,214,60),0)
c.save(HERE/'posters/lepakshi1.jpg',quality=92); c.resize((432,768)).save('/tmp/claude-1000/s/234052590681/scratchpad/p1.jpg')
