# Shorts rules (user, 22 Dec 2026)

Apply these to every new Short or Reel before the final render and before publishing.
They come from our own analytics and from the top story Shorts of the last 30 days.

## Why

About half of the people who are shown one of our Shorts swipe away at the opening
(stayed: KathaVerse06 40%, Kahani Pitara 54%). Those who stay watch 75–85% of it.
The opening is the weak point, not the story.

## The rules

1. **First frame.** Frame 0 already shows the strongest picture of the film: a close-up face
   with a strong expression, or the impossible thing itself. No title card, logo, fade-in from
   black, empty set or wide establishing shot.
2. **Caption on frame 0.** The premise is on screen from the first frame, three to six words,
   big, in the lower-middle of the frame. It must not wait for the voice.
3. **First line.** The voice states the rule of the world or asks the question within two
   seconds. English: "Every year, a giant steals one house." Hindi: a question the viewer
   wants answered, "रोज़ रात खेत में पानी कौन डालता है?" Delete any warm-up sentence.
4. **Word captions all the way.** One to three words at a time, in step with the voice,
   with the key word highlighted. Keep them clear of the bottom 20% and the right edge
   (the Shorts buttons cover those).
5. **Nothing sits still.** No shot holds without movement for more than about two seconds:
   a cut, a camera move, a character action or an effect.
6. **Title.** The title states the rule or the question, under about 60 characters before any
   hashtags. No "Part 1 | series name" at the front, no keyword lists.
7. **Vertical only** for anything meant for the Shorts feed (1080x1920). Horizontal uploads of
   the same story get almost no views. Never upload the same film twice.
8. **One kind of story per channel.** KathaVerse06: English "in this world…" premise and
   action stories. Kahani Pitara: Hindi stories. Do not put a new kind of content on a channel
   without the user saying so.
9. **Sequels.** When a premise works (over about 1,000 views in two days), the next film may
   be its Part 2.
10. **After publishing**, check two numbers per Short after three days: how many stayed
    (engaged views ÷ views) and average percentage watched. `node tools/yt/analytics-deep.mjs`
    prints both for both channels.

## Check before the final render

- Export frames at 0.0 s, 0.5 s, 1.0 s and 2.0 s and look at them.
- Frame 0 passes if someone who sees only that picture and its caption knows what the story is about.

Reference frames from winning Shorts: `exports/shorts-winners-frames-2026-12-22.jpg`.
Scripts: `tools/yt/analytics-deep.mjs`, `tools/yt/niche-winners.mjs`.

## Additions from OpenMontage/OpenMotion research (29 Dec 2026)

- **Frame 1 moves**, text by 0.5 s, voice starts at once, a visual change every 1-3 s.
- **Safe zone**: keep faces, captions and titles inside the centre 900x1400 of 1080x1920;
  leave the bottom 300-320 px empty.
- **Captions**: at most 30 characters per line and 2 lines; change at phrase ends; within 2 frames of the voice.
- **Audio**: voice about -12 to -14 dB, music about -22 to -26 dB under it; master -14 LUFS, -1 dBTP peak.
- **Sample first**: render 10-15 s (hook + one middle scene) and check it before the full render.

## Story loop (user, 30 Dec 2026)

The rules above win the opening. These four steps keep people to the end. Every new Hindi and
English story script follows them; check them on the script, before any picture or voice is made.

1. **Stakes.** Within the first 10 seconds or so the viewer knows who to root for, what they can
   lose, and the time limit. It need not be life or death, but it must matter to the viewer.
2. **Big question.** Give just enough for one clear question ("will they reach the fort in
   time?"). Do not answer it early.
3. **Head fake.** Lead the viewer to expect A, then show B. At least one per film.
4. **Re-hook.** When a question is answered, open the next one in the same line or the next.
   No stretch of the film is without an open question until the ending.

Also useful: plant a detail early and bring it back later.

- **True stories:** the head fake must be a real turn in the history. Never invent or bend a fact
  to get one; if there is none, order the true facts so the surprise comes late.
- **No bait:** no "comment WORD to get…", and no promise the film does not keep. End with the
  usual story question.

Example, Pavan Khind. Stakes: Shivaji Maharaj must reach Vishalgad before the enemy catches him.
Question: can a few hundred men hold back an army? Head fake: the enemy catches the palanquin,
but the man inside is Shiva Kashid. Re-hook: now they know, and the chase starts again.

**Script check:** write one line each for stakes, question, head fake and every re-hook with its
time. If a line is empty, fix the script first.

Source: instagram.com/reel/Dgh0T2_KxNa (many.talks.biz).
