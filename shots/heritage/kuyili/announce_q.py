"""python3 announce_q.py: 'new video out' story (1080x1920) and feed post (1080x1350) for Kuyili part 1 -> posters/story1.jpg, post1.jpg"""
import sys; sys.argv = sys.argv[:1] + ['q1']
from poster_q import *
def make(name, h, y0):
    a = pic('q1/oath', W, h, .12); c = ImageEnhance.Contrast(a).enhance(1.12)
    sh = Image.new('L', (W, h), 0); ImageDraw.Draw(sh).rectangle((0, y0 - 90, W, h), fill=205); sh = sh.filter(ImageFilter.GaussianBlur(70)); c = Image.composite(Image.new('RGB', (W, h)), c, sh); d = ImageDraw.Draw(c)
    d.rounded_rectangle((W // 2 - 300, y0 - 60, W // 2 + 300, y0 + 60), 34, fill=(210, 20, 20)); text(d, (W // 2, y0 - 6), 'नई कहानी आ गई!', 76, 'white', 0)
    text(d, (W // 2, y0 + 200), 'कुयिली', 200, (255, 214, 60), 18)
    text(d, (W // 2, y0 + 355), 'वो लड़की जो ख़ुद मशाल बन गई', 62, 'white', 9)
    text(d, (W // 2, y0 + 450), 'भाग 1, अभी देखें', 60, (255, 214, 60), 8)
    c.save(HERE / 'posters' / name, quality=92)
make('story1.jpg', 1920, 1060); make('post1.jpg', 1350, 760)
