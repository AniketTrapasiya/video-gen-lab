# Dwarka series (Kahani Pitara), plan, 22 Dec 2026

**Why:** trending, well-known stories that bring new viewers and subscribers first. The unknown-warrior stories come after.
**When:** starts right after Pavan Khind (भाग 2 out 24 Dec 7 AM).

## Format (every episode)
- One complete video per story, **under 2 minutes** (about 90–110 s), no parts.
- Fast, detailed narration in Hindi with the free Libra "sam" voice, drawn 2D pictures with camera moves, rain and light effects, as in Konark.
- Shorts rules (docs/shorts-rules.md): the strongest picture plus a 3–6 word caption on frame 0, a question in the first two seconds, word captions throughout, a cut or move at least every 2 s, vertical 1080x1920.
- Title, caption and hashtags in Roman letters only; #newcontent #KahaniPitara #Dwarka + trending tags.
- A poster per episode (big face or dramatic figure, big title).
- Series name on screen: "द्वारका के रहस्य" (on-screen text may be Hindi; published text uses "Dwarka Ke Rahasya").
- Publish: YouTube + Facebook + Instagram, one episode per slot, 12 h apart unless the user sets times.

## Episodes
| # | Story | Hook question (first line) | Status |
|---|---|---|---|
| 2 (d1) | **Dwarka: the golden city** (pictures drawing, 23 Dec): Krishna leaves Mathura, the sea gives land, Vishwakarma builds a city of gold in one night | समुद्र ने एक रात में ज़मीन क्यों दे दी? | to do |
| 3 (d2) | **The curses of Dwarka** (script done, d2.py): Gandhari's curse after the war; the sages' curse on Samba and the iron pestle; the Yadavas destroy each other | एक माँ के श्राप ने पूरा वंश कैसे ख़त्म किया? | to do |
| 1 (d3, FIRST out, 24 Dec 4 PM) | **Underwater / lost city Dwarka, full 120 s** (script done, d3.py): the sea swallows the city when Krishna leaves; walls and anchors found under the sea near Dwarka in the 1980s | क्या समुद्र के नीचे सच में कृष्ण की नगरी है? | to do |
| 4 | **Rukmini Mandir**: why Rukmini's temple stands 2 km away from Krishna's: Durvasa's curse and the water | कृष्ण और रुक्मिणी के मंदिर अलग क्यों हैं? | to do |
| 5 | **Bet Dwarka**: Krishna's island home; Sudama's handful of rice; the Shankhodhar legend | एक मुट्ठी चावल से एक गरीब राजा कैसे बना? | to do |
| 6 | **Gopi Talav**: the gopis come to meet Krishna one last time and become the yellow clay (gopi chandan) | गोपियाँ मिट्टी क्यों बन गईं? | to do |
| 7 | **Dwarkadhish temple flag**: the 52-gaj flag changed five times a day, against the wind | ये झंडा दिन में पाँच बार क्यों बदलता है? | to do |
| 8 | **Krishna's last day (Bhalka Tirth)**: the hunter Jara's arrow, and the end of an age | भगवान को एक शिकारी के तीर ने कैसे छुआ? | to do |

Order can change. Accuracy note in each caption: legends from the Mahabharata, Harivamsha and Bhagavata Purana; the undersea finds are real but their age is still debated.

## Pipeline per episode (shots/heritage/dwarka/<id>)
script → voice (voice_*.py) → about 18–20 pictures (draw_*.py, CPU about 18 min each, so about 6 h per episode) → check sheet → build → check loudness/silence/frames at 0, 0.5, 1, 2 s → poster → schedule.
