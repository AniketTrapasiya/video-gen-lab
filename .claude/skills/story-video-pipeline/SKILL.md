---
name: story-video-pipeline
description: How the daily Hindi and English narrated story videos in shots/heritage are written and built (story module format, check, voice, pictures, score, build, poster) and the picture-prompt lessons learned. Use when adding, changing or rebuilding a story in shots/heritage.
---

# Story video pipeline (shots/heritage)

A story video is a vertical 1080x1920 film made from drawn stills with camera moves and effects, one
narrator, word captions and a score. Each series folder (`dwarka/`, `zeher/`, `konark/`...) has the same
set of scripts with a letter suffix (`_d`, `_z`, `_k`).

## One story is one Python module

`shots/heritage/zeher/oxy.py` and `shots/heritage/dwarka/lachit.py` are finished models. A module has:

| Name                  | What it holds                                                    |
| --------------------- | ---------------------------------------------------------------- |
| docstring             | the researched facts and what was hedged or left out             |
| `LANG`, `STYLE`       | `'hi'` or `'en'`; the shared picture style prompt                |
| `EP`, `TITLE`, `NEXT` | series and episode text for the cards                            |
| `HOOK`                | the three-to-six-word caption on frame 0                         |
| `ASK`                 | closing question, as `'question                                  | Tell us in the comments'` |
| `TARGET`              | length in seconds (130 for current stories)                      |
| `MUSIC`               | optional palette number, so neighbouring stories sound different |
| `P`                   | pictures: `name: (prompt, seed)`                                 |
| `LINES`               | narration: `(text, [(picture, effect), ...], mood, hit)`         |

A picture reference can be `name`, `name+` (closer), or `name@x,y` (crop centre), so one drawn picture
gives two or three angles. Moods and effects are listed in `dwarka/check_ep.py` (`MOODS`, `FX`).
English and Hindi versions of one story are separate modules (`lachit.py`, `lachit_en.py`).

## Build order

```bash
cd shots/heritage/dwarka && python3 check_ep.py <ep>     # must print no ERROR
cd ../zeher && bash story.sh <name>                      # the whole chain for one story
```

By hand, from the series folder:

1. `voice_*.py <name>` (run from the repository root with `PYTHONPATH=voicegen/deps:.pydeps`): records
   each line, checks it with speech recognition, writes word timings to `<name>.json`.
2. `draw_*.py <name> [pictures]`: draws missing pictures at 432x768 and upscales them 4x. `win_*.py` and
   `draw_win.py` do the same on a second computer with a GPU.
3. `music_*.py <name>`: a score whose sections follow the story's moods (`../score.py`).
4. `build_*.py <name>`: the video, into `exports/`.
5. `poster_*.py`: the cover.

Every step skips finished work and is safe to rerun. `../sheet.py <folder> <name> out.jpg` makes a
contact sheet of the pictures drawn so far.

The builders import the still-picture renderer from `shots/anime/nameless/build.py` and `engine.py`.

## Writing rules

- Research first. At least two independent sources for every date, number and name. Legend is told as
  legend. Disputed or unverifiable things are left out and listed in the docstring. No invented quotes.
  Respectful to every religion and community.
- Line 0 asks the question within nine words. Plain spoken language, short sentences, numbers in words.
- The story must be clear to someone who knows nothing: who, where, when, why it matters. Do not give the
  answer away early.
- Two or three camera angles per line, so no picture stays over about two seconds. Where a picture says
  something specific, it must match the line spoken over it.
- More lines need more pictures. Check that a sped-up voice is still understandable.
- The full brief is `shots/heritage/dwarka/SCRIPT-BRIEF.md`.

## Picture lessons (the image model follows short, concrete English prompts)

- One subject, one action, place, light, camera. It is bad at text, counting, two people interacting and
  unusual objects.
- Write `solo` and one subject. Two named people in one prompt swap skin colour, clothes or roles: draw
  them alone.
- Say adult, gender, skin, facial hair and clothes for every person, and repeat the same short character
  text for the same person in every picture, or the face drifts.
- Add `no humans` for places and `no text, no letters, no writing` to the style. Look for stray letters.
- Buildings come out European or Greek unless the prompt names the local style and what to avoid.
- Flags and religious or national symbols: describe the exact stripes or shapes, and look at every one.
- Poor or old people come out muscular unless the prompt says thin and frail.
- Hook picture: a close-up face high in the frame, because the caption sits just below the middle.
- Look at every picture on a contact sheet before building. Redraw wrong ones with a new seed.

## Do not

- Do not run two GPU jobs at once. The drawing scripts share a lock file; leave it alone.
- Do not delete a half-built story's `work/` or `exports/` files unless the build crashed mid-clip.
- Do not publish or write a schedule time. Building and publishing are separate jobs.
