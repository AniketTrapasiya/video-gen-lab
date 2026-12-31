---
name: shorts-rules
description: Rules every vertical Short or Reel follows before the final render and before publishing (first frame, captions, pacing, safe zones, audio levels, length, ending). Use when writing, building or reviewing any short video.
---

# Shorts rules

The full rules, with the numbers behind them, are in `docs/shorts-rules.md`. Read it before a new Short.
This is the working checklist.

## Why these rules exist

About half the people shown a Short swipe away at the opening; those who stay watch 75-85% of it. The
opening is the weak point, not the story. The second drop comes at 10-20% of the runtime, in a slow setup
right after the hook, and a long end card loses the viewers who would have looped.

## Before writing

- One kind of story per channel. Do not put a new kind of content on a channel without the owner saying so.
- The title states the rule of the world or the question, under about 60 characters before hashtags.
- Length: about 130 s for narrated story videos. 90 s was judged too fast to follow. Write about 150 s of
  narration and set the story's `TARGET`; the voice step works out the speed.
- The last line is a real question about the story, followed by "Tell us in the comments". No bait such as
  "comment MILK".

## Story loop: check on the script, before pictures or voice

Write one line for each, with its time. If a line is empty, fix the script first.

1. Stakes: who to root for, what they can lose, and the time limit, within about the first 10 seconds.
2. Big question: one clear question, not answered early.
3. Head fake: the viewer expects A, then sees B. At least one per film.
4. Re-hook: when a question is answered, open the next one at once, until the ending.

In true stories the head fake must be a real turn in the history. Never invent or bend a fact to get one.

## Frame 0 to 2 seconds

- Frame 0 shows the strongest picture of the film: a close-up face with a strong expression, or the
  impossible thing itself. No title card, logo, fade from black or wide establishing shot.
- A caption of three to six words is on screen from frame 0. It does not wait for the voice.
- The voice states the rule or asks the question within two seconds. Delete any warm-up sentence.
- Frame 1 already moves.

## All the way through

- Word captions, one to three words at a time, in step with the voice, key word highlighted. At most 30
  characters per line and two lines. Change chunks at phrase ends.
- Nothing sits still for more than about two seconds: a cut, a camera move, an action or an effect.
- Safe zone: faces, captions and titles stay inside the centre 900x1400 of 1080x1920. Leave the bottom
  300-320 px empty, and keep clear of the right edge.
- Audio: voice at about -12 to -14 dB, music 10-12 dB under it, master -14 LUFS with -1 dBTP peak.
- Vertical only (1080x1920). Never upload the same film twice.
- End card: sharp, dark text panel, solid outlined letters, no glow, about 1.5 s.

## Check before the final render

1. Render a 10-15 s sample (the hook plus one middle scene) and look at it before the full render.
2. Export frames at 0.0, 0.5, 1.0 and 2.0 s. Frame 0 passes if someone who sees only that picture and its
   caption knows what the story is about.
3. For a shot plan, run `python3 tools/motion2d/shotcheck.py plan.json`: it fails a still first frame, a
   missing first-frame caption and stills over about two seconds.

## After publishing

After three days check two numbers per Short: how many stayed (engaged views divided by views) and the
average percentage watched. A premise that works (over about 1,000 views in two days) may get a Part 2.
