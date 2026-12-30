# Brief, 28 Dec 2026: new unknown-warrior stories, Hindi (Kahani Pitara) + English (KathaVerse06)

Work in `shots/heritage/dwarka/`. First read `SCRIPT-BRIEF.md` (all research, picture and safety rules still apply),
then the finished models `tirot.py`, `lachit.py`, `lachit_en.py`, `cast_d.py`, `check_ep.py`, and `../../../docs/shorts-rules.md`.

Changes to SCRIPT-BRIEF.md (these win):
- **Length 130 s.** `TARGET = 130`. The voice is never slowed down, so the text itself must be long enough: Hindi **34–38 lines, 470–520 words**;
  **30–34 pictures** in P. Earlier stories written for 105 s came out only 90–98 s, which the user found too fast and too short.
- EP = 'अनसुने योद्धा' for every story here, NEXT = 'अगली कहानी के लिए फ़ॉलो करें' (no fixed next title).
- `ASK = '<story question in Hindi>|कमेंट में बताइए'`; the last spoken line asks that question.
- Hashtags/tags: no #newcontent, #viral, #trending or similar filler. Useful topic hashtags, then always `#gta #gta6` last. Keywords (name, place, year, "story in hindi") lead the title and the caption's first lines.
- **International stories** (not Indian): set STYLE to the right country and period (e.g. "1940s occupied france", "1900 asante kingdom, ghana, west africa"), give every person the right skin, hair and clothes for that place, and explain in the Hindi text why an Indian viewer should care, in one line. Respect every nation; no glorifying war, no gore, death by symbols only. Real 20th-century people: generic painted likeness, period clothes.
- Seeds: start at the first seed given below and count up, one per picture.

Write, per story `<ep>`:
1. `<ep>.py` (Hindi), format exactly like `tirot.py`, docstring with sources, hedged and dropped claims.
2. `<ep>_en.py` (English), format exactly like `lachit_en.py`: `from <ep> import LINES as _HI`, `LANG, PICS = 'en', '<ep>'`, EP='Unsung Warriors', NEXT='Follow for the next story',
   TARGET = 130, TEXT = one English sentence group per Hindi line (same count, same meaning, natural spoken English, ~360–400 words), HOOK/ASK in English (`ASK='<question>|Tell us in the comments'`).
   Check how lachit_en.py builds LINES from _HI and TEXT and copy that.
3. Run `python3 check_ep.py <ep>` and `python3 check_ep.py <ep>_en`: no ERROR, fix every WARN you can. Also `python3 -c "import <ep>, <ep>_en"`.
4. Post texts (Roman letters/English only, no Devanagari anywhere), modelled exactly on the `lachit` and `en-lachit-kv` folders in
   `~/.local/share/video-gen-lab/scheduled/`:
   - `scheduled/<ep>/` : yt-title.txt (under 100 characters INCLUDING " #shorts"), caption.txt, tags.txt
   - `scheduled/en-<ep>-kv/` : the same three, English, "Follow @kathaverse06 for more stories."; Hindi caption says "Follow @kahaniyokapitara_art for more stories". Never write "Kathaverse" on the Hindi one.
   Do not create when.txt.
5. Do NOT draw, voice, build, upload or publish; do not edit any other file (not build_d.py, not cover_v2.py); stop no process.

Report back per story, under 150 words: line/word count, check_ep summary, hedged/dropped claims, the Hindi and English ASK, a 2-line cover hook in Hindi
(form 'छोटा ऊपर|*बड़ा नीचे*') and in English, and pictures likely to come out wrong.
