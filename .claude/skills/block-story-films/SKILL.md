---
name: block-story-films
description: How the block-world (toy-block look) story films in shots/roblox-* are structured, tested, rendered with Blender and joined, plus the direction notes that made films pass or fail. Use when writing, changing or rendering a film in a shots/roblox-* folder.
---

# Block-world story films (shots/roblox-*)

Original stories in a toy-block look, rendered with Blender, vertical 1080x1920. They are not affiliated
with Roblox: say so in every description and never use real avatars, logos or game assets.

## Layout

| Path                                     | Role                                                                                              |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `shots/roblox-dream/rb.py`               | shared toolkit: materials, bevelled boxes, avatars with joints and faces, light, sky, render loop |
| `shots/roblox-dream/cast.py`, `sound.py` | characters; instruments and effects                                                               |
| `shots/roblox-short/`                    | shared scripts: `sound.py`, `finish.py`, `endcard.py`, `sheet.py`, test and queue scripts         |
| `shots/roblox-<film>/story.py`           | narration: `shot(id, seconds, text, style, gap)`; `voices` and `timeline` commands                |
| `shots/roblox-<film>/<film>.py`          | the shots, run inside Blender                                                                     |
| `shots/roblox-<film>/score.py`           | `CAST`, `HOOK`, `FX`, `MUSIC` read by `roblox-short/sound.py`                                     |

`shots/roblox-swap` is a compact example of a whole film.

## Build order

1. Write `story.py`. Mark the key word of a line with `*stars*` for the captions.
2. `python3 story.py voices`, record with `shots/short-sample/speak.py`, then `python3 story.py timeline`.
   Shot lengths come from the recorded voice, never from a guess.
3. Sound: `shots/roblox-short/sound.py <folder> words|voice|fx|music|mix`.
4. Test stills: `bash test.sh "1A,1B" 0.5 <name>` renders small frames and joins them into a sheet. Look at
   every shot at least once before the real render.
5. `bash render_local.sh`: one shot at a time, finished clips are skipped, safe to stop and rerun. When all
   clips exist it joins the film with `roblox-short/finish.py`.
6. End card: `python3 shots/roblox-short/endcard.py <folder>` makes a clean 2D card that `finish.py` prefers.
   Cards rendered in Blender had glare and glow and stood still.

A Blender shot is run as
`blender -b --factory-startup -P <film>.py -- --shots 1A --out frames [--at 0/0.5/0.9]`.
`BW` sets the width and `BSAMPLES` the samples: `BW=360 BSAMPLES=8` for tests, `BW=1080 BSAMPLES=8` was
enough for bright scenes at about 3 s per frame. A three-minute film took about five hours on a laptop CPU.

## Scene coordinates

`rb.py` is Y-up and turns that into Blender's Z-up. In the films the camera sits at -Z looking +Z, so +x
is screen left and yaw 0 faces the camera. Check a test still before trusting a left/right direction.

## Direction notes

- One narrator tells the whole story. Separate character voices with short lines made the story hard to
  follow.
- Slow, clear pacing. A film was rejected as dull, unclear and full of gaps: every beat needs a line or a
  visible action, with no unexplained jumps.
- Bright scenes. Dark films were judged hard to watch on a phone.
- Open on the hook and end on a question the viewers can answer.
- Give each character one readable visual marker (for a body swap, a glowing cube on the chest in the
  character's colour) so the viewer never loses track of who is who.
- Follow `story-film-clarity` for scale and reveals, and `shorts-rules` for the opening and captions.

## Do not

- Do not start a second render while one is running, on the same machine or the shared GPU one.
- Do not delete `frames/` or `clips/` of a render in progress.
- Do not mock a real nation, religion or group. Rewrite the premise instead (rich and poor, old and young).
