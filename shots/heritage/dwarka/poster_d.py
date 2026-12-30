"""python3 poster_d.py: click covers (1080x1920) for both parts -> posters/d1.jpg ..."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
HERE = Path(__file__).resolve().parent; W, H = 1080, 1920
F = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'
def pic(p, w, h, focus=.35):
    im = Image.open(HERE / 'pics' / p.split('/')[0] / 'up' / f"{p.split('/')[1]}.png").convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); y = int((im.height - h) * focus); x = (im.width - w) // 2
    return im.crop((x, y, x + w, y + h))
def text(d, xy, t, size, fill, stroke=14, anchor='mm', sc='black'):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    d.text(xy, t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)
def poster(name, top, bottom, badge, line1, line2, t1, t2, s2=210, focus=.2):
    a = pic(top, W, 1250, focus); b = pic(bottom, W, 1100, .4)
    c = Image.new('RGB', (W, H)); c.paste(b, (0, H - 1100))
    m = np.zeros((1250, W), np.float32); m[:] = 1; m[900:] = np.linspace(1, 0, 350)[:, None]
    c.paste(a, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    c = ImageEnhance.Contrast(c).enhance(1.15)
    sh = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(sh); dd.rectangle((0, 920, W, 1420), fill=170); sh = sh.filter(ImageFilter.GaussianBlur(60))
    c = Image.composite(Image.new('RGB', (W, H)), c, sh)
    d = ImageDraw.Draw(c)
    w = 280 if len(badge) < 7 else 420; d.rounded_rectangle((50, 70, 50 + w, 190), 28, fill=(210, 20, 20)); text(d, (50 + w // 2, 125), badge, 74 if w == 280 else 70, 'white', 0)
    text(d, (W // 2, 1015), t1, 120, (255, 214, 60), 16)
    text(d, (W // 2, 1250), t2, s2, (255, 60, 40), 18)
    text(d, (W // 2, 1440), line1, 78, 'white', 10)
    d.rounded_rectangle((90, 1530, W - 90, 1660), 30, fill=(0, 0, 0)); text(d, (W // 2, 1592), line2, 66, (255, 214, 60), 0)
    (HERE / 'posters').mkdir(exist_ok=True); c.save(HERE / 'posters' / f'{name}.jpg', quality=92)
import sys
P = dict(lachit=lambda: poster('lachit', 'lachit/hook', 'lachit/swarm', 'पूरी कहानी', 'तेज़ बुखार, सिर्फ़ सात नावें', 'फिर क्या हुआ?', 'अनसुने योद्धा', 'लाचित बरफुकन', s2=152, focus=.2),
         d4=lambda: poster('d4', 'd4/hook', 'd4/temple', 'कहानी 3', 'पानी का एक घूँट, और श्राप', 'कृष्ण से दूर क्यों?', 'द्वारका के रहस्य', 'रुक्मिणी का श्राप', s2=150, focus=.2),
         lepakshi2=lambda: poster('lepakshi2', 'lepakshi2/hook', 'lepakshi2/mandapa', 'कहानी 2', 'दीवार पर दो लाल निशान', 'किसकी आँखें?', 'लेपाक्षी के रहस्य', 'आँखों के निशान', s2=152, focus=.2),
         adalaj=lambda: poster('adalaj', 'adalaj/hook', 'adalaj/built', 'पूरी कहानी', 'पाँच मंज़िलें, ज़मीन के नीचे', 'सुल्तान ने, या रानी ने?', 'गुजरात का रहस्य', 'अडालज की वाव', s2=148, focus=.2),
         lepakshi1=lambda: __import__('poster_lep1'),
         abbakka=lambda: poster('abbakka', 'abbakka/hook', 'abbakka/sea', 'पूरी कहानी', '200 सैनिक और एक रानी', 'पुर्तगाल को कैसे हराया?', 'अनसुने योद्धा', 'रानी अब्बक्का', s2=170, focus=.2),
         d3=lambda: poster('d3', 'd3/hook', 'd3/walls', 'कहानी 1', 'समुद्र के नीचे मिली नगरी', 'क्या ये कृष्ण की द्वारका है?', 'द्वारका के रहस्य', 'खोई हुई द्वारका', s2=150, focus=.3),
         d1=lambda: poster('d1', 'd1/hook', 'd1/city', 'कहानी 2', 'एक रात में बनी नगरी', 'समुद्र ने ज़मीन क्यों दी?', 'द्वारका के रहस्य', 'सोने की नगरी', s2=170, focus=.3),
         d2=lambda: poster('d2', 'd2/hook', 'd2/fight', 'कहानी 4', 'कृष्ण को श्राप क्यों दिया?', 'क्या वो सच हुआ?', 'द्वारका के रहस्य', 'एक माँ का श्राप', s2=160),
         d5=lambda: poster('d5', 'd5/hook', 'd5/palace', 'कहानी 5', 'एक मुट्ठी चावल', 'क़िस्मत कैसे बदली?', 'द्वारका के रहस्य', 'सुदामा के चावल', s2=160),
         d6=lambda: poster('d6', 'd6/hook', 'd6/raas', 'कहानी 6', 'गोपियाँ और पीली मिट्टी', 'गोपियाँ मिट्टी क्यों बनीं?', 'द्वारका के रहस्य', 'गोपी तालाब', s2=200),
         d7=lambda: poster('d7', 'd7/hook', 'd7/temple', 'कहानी 7', 'बावन गज का झंडा', 'इतनी ऊँचाई पर चढ़ता कौन है?', 'द्वारका के रहस्य', 'द्वारका का झंडा', s2=160),
         d8=lambda: poster('d8', 'd8/hook', 'd8/sky', 'कहानी 8', 'एक शिकारी, एक तीर', 'तीर में कौन सा राज़ था?', 'द्वारका के रहस्य', 'कृष्ण का आख़िरी दिन', s2=125),
         kailasa=lambda: poster('kailasa', 'kailasa/hook', 'kailasa/trench', 'पूरी कहानी', 'एक चट्टान से पूरा मंदिर', 'बिना पत्थर जोड़े कैसे बना?', 'एलोरा का रहस्य', 'कैलाश मंदिर', s2=190),
         hampi=lambda: poster('hampi', 'hampi/hook', 'hampi/ruins', 'पूरी कहानी', 'रोम जैसा शहर', 'अचानक खाली क्यों हुआ?', 'विजयनगर का रहस्य', 'हम्पी', s2=250),
         gaidinliu=lambda: poster('gaidinliu', 'gaidinliu/hook', 'gaidinliu/hills', 'पूरी कहानी', 'सोलह साल, और उम्रक़ैद', 'अंग्रेज़ क्यों डरे?', 'अनसुने योद्धा', 'रानी गाइदिन्ल्यू', s2=160),
         jhalkari=lambda: poster('jhalkari', 'jhalkari/hook', 'jhalkari/fort', 'पूरी कहानी', 'रानी के वेश में कौन थी?', 'सच क्या है?', 'अनसुने योद्धा', 'झलकारी बाई', s2=190),
         matangini=lambda: poster('matangini', 'matangini/hook', 'matangini/march', 'पूरी कहानी', 'सामने बंदूकें, हाथ में झंडा', 'झंडा क्यों नहीं छोड़ा?', 'अनसुने योद्धा', 'मातंगिनी हाज़रा', s2=155),
         tirot=lambda: poster('tirot', 'tirot/hook', 'tirot/hills', 'पूरी कहानी', 'तलवार पर नमक की क़सम', 'क्या वादा निभाया गया?', 'अनसुने योद्धा', 'तिरोत सिंह', s2=190))
if __name__ == '__main__':
    for k in sys.argv[1:] or P: P[k]()
