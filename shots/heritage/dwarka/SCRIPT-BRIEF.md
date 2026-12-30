# How to write one Kahani Pitara story module (brief for script writers)

Work in `shots/heritage/dwarka/`. Read first: `adalaj.py` and `lachit.py` (finished models of format, docstring, tone), `cast_d.py`,
`check_ep.py`, `../../../docs/shorts-rules.md`, and `../../../AGENTS.md` rule 10. Audience: ordinary Hindi viewers on phones, including children.

1. **Research first** with web search and page reads. At least two independent sources for every date, number and name. Legend or scripture is told as such
   ("कहते हैं", "कथा के अनुसार", "भागवत पुराण में"); disputed or unverifiable things are left out and listed in the docstring, as in adalaj.py. No invented quotes. Respectful to every religion and community.
2. **Module `<ep>.py`** with EP, TITLE, NEXT, HOOK, CARDS, CTA, TARGET = 105, STYLE, P (24–27 pictures), LINES (28–30 lines, 370–400 words).
   Line 0 asks the question within 9 words. Plain spoken Hindi, short sentences, numbers in words, no English letters. The story must be clear to someone who knows nothing: who, where, when, why it matters. Do not give the answer away early. Last line asks the viewers a question.
3. **Lessons (25 Dec):** no tall white pointed caps (looks like a hate-group hood; use a wrapped turban); two named people in one picture swap skin colour and clothes (Rukmini came out blue), so draw them alone; pillared halls come out Greek unless you write "south indian granite pillars carved with gods, no arches"; goddesses: "fully clothed, full blouse, four arms".
3. **Pictures** are drawn by an anime image model (Anima) that follows SHORT concrete English prompts: one subject, one action, place, light, camera. It is bad at: text, counting, two people interacting in complex ways, unusual objects. So: one or two people at most, or crowds; say adult and give gender, skin, moustache, clothes for every person (it drifts to European, Japanese or female otherwise); repeat the same short character text for the same person; add "no humans" for places. The hook is a close-up strong face or the impossible thing, high in the frame, no black bar: write "full frame picture, soft shadow at the bottom", never "plain dark area below". No blood, gore, or anything sexual; no violence on or suffering shown of children; deaths are shown by symbols (lamp, flag, empty shore). Real people of the 20th century: generic painted likeness in period clothes, no invented scenes that defame anyone.
4. **Two or three camera angles per line** (`name`, `name+`, `name@x,y`, `name@x,y+`) so no picture stays over about 2 s. Where a picture says something specific, it must match the line spoken over it.
5. Run `python3 check_ep.py <ep>`: no ERROR, and fix every WARN you can.
6. **Post texts** in `~/.local/share/video-gen-lab/scheduled/<folder>/`: `caption.txt` and `yt-title.txt`, modelled on the `adalaj` folder there. Roman letters and English only, no Devanagari; title states the question, under 60 characters before hashtags; at most 15 hashtags including #newcontent #KahaniPitara; the caption says what is legend and what is documented. Never write "Kathaverse". Do not create `when.txt`.
7. Do not draw, voice, build, upload or publish anything; do not touch other files or stop any process.

Report back per story, under 120 words: check_ep summary line, the claims you hedged or dropped, and pictures likely to come out wrong.

| ep | folder | EP | TITLE | NEXT | first seed |
|---|---|---|---|---|---|
| d2 | dwarka-d2 | कहानी 4 | द्वारका के रहस्य | अगली कहानी: झलकारी बाई | 5201 |
| jhalkari | jhalkari | पूरी कहानी | झलकारी बाई | अगली कहानी: कैलाश मंदिर | 6501 |
| kailasa | kailasa | पूरी कहानी | कैलाश मंदिर, एलोरा | अगली कहानी: सुदामा के चावल | 6601 |
| d5 | dwarka-d5 | कहानी 5 | द्वारका के रहस्य | अगली कहानी: मातंगिनी हाज़रा | 5501 |
| matangini | matangini | पूरी कहानी | मातंगिनी हाज़रा | अगली कहानी: हम्पी | 6701 |
| hampi | hampi | पूरी कहानी | हम्पी | अगली कहानी: गोपी तालाब | 6801 |
| d6 | dwarka-d6 | कहानी 6 | द्वारका के रहस्य | अगली कहानी: तिरोत सिंह | 5601 |
| tirot | tirot | पूरी कहानी | तिरोत सिंह | अगली कहानी: द्वारकाधीश का झंडा | 6901 |
| d7 | dwarka-d7 | कहानी 7 | द्वारका के रहस्य | अगली कहानी: रानी गाइदिन्ल्यू | 5701 |
| gaidinliu | gaidinliu | पूरी कहानी | रानी गाइदिन्ल्यू | अगली कहानी: कृष्ण का आख़िरी दिन | 7001 |
| d8 | dwarka-d8 | कहानी 8 | द्वारका के रहस्य | अगली कहानी: नई कहानियाँ | 5801 |

Story ideas: `../DWARKA.md` table. `d2.py` exists as an older, shorter draft: rewrite it (keep the old one as `d2_old.py`). d2 ends with the piece of iron in the fish as a mystery that d8 answers; d3 (already published) told the sinking and the undersea finds, so d2 and d8 only touch it.

Picture lessons, 25 Dec (from the finished stories):
- Indian flag: write "flag of india, tricolor flag with an orange top stripe, a white middle stripe and a green bottom stripe". "Saffron white and green horizontal striped" gives green-white-green. Look at EVERY flag.
- Temples: never "stepped pyramid" (gives an Egyptian or Mexican pyramid); write "richly carved tiers of small shrines and hindu statues, small rounded dome with a pointed finial".
- Poor or old men: write "very thin frail, narrow bony shoulders", or they come out muscular and angry.
- Statue of a woman: write "long-sleeved blouse and saree fully wrapped over both shoulders".
- Opening close-up: hook@.5,.36+ when the face is high in the picture; the caption sits just below the middle, so keep the face above it.
- Flags on temples: never write "crescent moon" on a flag (comes out like the Turkish flag); write "plain saffron orange flag", or one plain golden sun.
