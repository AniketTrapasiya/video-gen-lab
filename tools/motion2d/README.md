# motion2d: mocap figures, kinetic captions, shot check (29 Dec 2026)

Built from ideas in OpenMontage (ink-theater mocap puppets, slideshow-risk gate) and OpenMotion
(caption / title timing). Re-implemented here; no code copied. Mocap: free CMU set (shots/mocap/cmu).

## 1. Mocap moves for 2D figures
- `moves.py`: named moves (take + time range). `python3 bvh2d.py --sheet` rebuilds `moves/*.json`
  and pose sheets in `moves/sheets/` to check by eye. Walk and run are cut to clean loops.
  Moves: walk, run, sword, jump, sitdown, sitting, standup, grief, pickup, stand, stumble, kick, guard.
  Add one: find a take in shots/mocap/cmu/cmu-mocap-index-text.txt, download it from
  raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/<3-digit subject>/<take>.bvh,
  add a probe entry with sheet=16, pick the range from the sheet. Never start at 0 s (T-pose).
- `puppet.py`: `Actor(x, ground, height, face, props=['sword'|'spear'|'shield'], turban=True, style=...)`,
  `.do('run', t0, dur, travel=True, speed=1)`, `draw_actor(img, actor, t)`, `shadow(...)`.
  Styles: silhouette (default; tunic or dhoti costume), `halo=(r,g,b)` backlight for dark scenes.
  Blends between moves are automatic; travelling moves move the figure at the performer's real speed.

Where it works: silhouettes against light (lit gate, sky, ridge, open valley); groups crossing a
wide shot; sword fights on a ridge. Where it does not: on top of busy painted crowds or detailed
characters (reads as black blobs). It does not animate the painted characters themselves.

## 2. Kinetic captions (ASS, burned with ffmpeg -vf ass=)
`captions.py`: `Subs().words(at, words, style='pop'|'marker', keys={...})`, `.punch(text, a, b)`,
`.slide(text, a, b)`, `.write(path)`. Pop = 2-3 word chunks changed at phrase ends, spoken word
yellow and pops 80->108->100% in 180 ms. Marker = orange box wipes behind key words in 200 ms.
Punch = 108->100% in 250 ms then white->red, with a 70 ms flash. Slide = in from the side in 220 ms
with motion blur, snaps still. Box positions are measured with the font libass actually uses.

## 3. Shot check before rendering
`shotcheck.py plan.json`: every shot needs an intent and a size; fails on a still first frame,
no first-frame caption, stills over ~2 s; warns on repeats and on films where no figures move.
Example plans: `plans/pavan-test-now.json` and `plans/pavan-test-new.json`.

## Test
`demo_pavan.py` rebuilds two stretches (24 s) of the published Hindi Pavankhind part 1 with the
same voice, music and pictures -> exports/motion2d-test-pavankhind-new.mp4 and -compare.mp4
(left: current film, right: new). `REDO=2,3 python3 demo_pavan.py` re-renders only those shots.
