# Video Gen Lab

Experiments in generating video step by step, from simple to hard.

## Idea

A camera doesn't create anything. Light is already there, and the sensor just samples it 30 times a second.
A generator has to invent every pixel of every frame **and** keep frames consistent with each other.
A 5 s 1080p clip is 150 frames × ~2M pixels, and diffusion models refine that whole block 30–50 times. That's why AI video is slow.

This repo takes the other route: **video as a program**. Each scene is a pure function `render(ctx, t)`.
Claude writes the function and the browser evaluates it per frame in well under 1 ms. You get perfect consistency for free,
because the "world" (skeleton, spine, face parameters) persists between frames and only the clock changes.

## Run

You need [Node.js](https://nodejs.org) 22 or newer and Google Chrome.

```bash
npm install
npm start
# open http://localhost:8765
# single frozen frame: http://localhost:8765/?scene=walk&t=1.2
```

The built-in scenes, the film and MP4 export work with only that. Optional extras:

```bash
# neural voices and offline dictation (Python 3; voice models download on first use)
python3 -m pip install --target .pydeps piper-tts vosk
```

On Windows use `python` in place of `python3` and set `PIPER_PYTHON=python` before `npm start`.

Level 8 uses your logged-in Claude Code CLI (`claude -p`, tools disabled), so no API key is needed.
If `ANTHROPIC_API_KEY` is set, it calls the Claude API directly instead. `SCENE_EFFORT` / `SCENE_MODEL` tune the CLI call.

The Publish and Channel pages work with your own YouTube and Instagram accounts; sign-in tokens are kept in
`~/.config/video-gen-lab/`, outside this folder. Instagram needs `ffmpeg`. The Video Library still carries the
original author's film names in `src/library/catalog.js`: change them to yours.

`.env.example` lists every setting. If port 8765 is taken, run `PORT=9000 npm start`.

## Export

**Export MP4** renders the chosen scene frame by frame at exactly 30 fps (no dropped frames) with WebCodecs H.264
and audio, muxed by [mp4-muxer](https://github.com/Vanilagy/mp4-muxer) (vendored in `src/vendor/`, MIT).
**Export all → one MP4** joins every scene with title cards. The ⬇ button beside a scene exports and downloads it.
Files are also saved to `exports/`. Audio is AAC where the browser can encode it, otherwise Opus.
**Record WebM** does a real-time capture instead.

Sizes: 720p, 1080p and 4K. Scenes are vector drawings on a 1280×720 stage, so larger sizes are sharper, not upscaled.

Because a scene is a pure function of time, frames can be rendered in any order. The export splits the timeline into
2-second chunks (each starts with a keyframe), renders them on a pool of workers (one per physical core, CPU-backed
canvases) and stitches the encoded chunks in order. If workers cannot be used it falls back to the main thread.

Measured on a 4-core/8-thread laptop (i5-1135G7, Iris Xe), Chrome with GPU, 720p:

| Scene                                  | Main thread | Worker pool | Speed-up |
| -------------------------------------- | ----------- | ----------- | -------- |
| Birds (light)                          | 122 fps     | 297 fps     | 2.4×     |
| Walking (light)                        | 125 fps     | 341 fps     | 2.7×     |
| Generated cat-and-mouse scene (medium) | 92 fps      | 181 fps     | 2.0×     |
| Ramayana (heavy: many large glows)     | 66 fps      | 91 fps      | 1.4×     |

Real time is 30 fps. The pool helps less on heavy scenes because rasterizing them is the cost either way.

Encoding is software H.264 (no VAAPI driver on this machine); installing one would be the next speed-up.

## Scene contract

A scene is an ES module whose default export has:

| Member                             | Required | Meaning                                                                              |
| ---------------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `title`, `duration`                | yes      | name, and length in seconds                                                          |
| `render(ctx, t, W, H)`             | yes      | draws the frame at time `t`; **must be a pure function of `t`** and paint everything |
| `note`                             | no       | one line shown under the player                                                      |
| `audio(ac, out, t0)`, `dialogue`   | no       | generated scenes: Web Audio sound, and lines spoken by Piper                         |
| `start`, `stop`, `renderAudio`     | no       | built-in scenes that manage their own sound                                          |
| `mount(el, api)`                   | no       | adds controls under the player                                                       |
| `snapshot()` / `restore(snapshot)` | no       | scenes with state: hands it to export workers as plain data                          |

`npm test` renders every scene (built-in and generated) twice and fails if the same `t` ever draws differently.

## Development

```bash
npm run lint          # ESLint
npm run format        # Prettier (format:check to verify)
npm test              # unit tests: scene purity, export timeline, speech, server helpers
npm run smoke         # headless Chrome: every scene renders, exports play, the app works (CDP_GPU=1 to use the GPU)
npm run check         # all of the above
```

```
server.js             entry point
server/               routes, generate (Claude), tts (Piper), stt (Vosk), http and process helpers,
                      scene-prompt.txt (the prompt sent to Claude; plain text so no formatter rewrites it)
src/main.js           boot
src/app/              player, sidebar, exporter, generator
src/lib/              face, speech, mouth tracking, dictation, export/ (timeline, chunk encoder, worker)
src/scenes/           levels 1–7
generated/            scenes written by Claude
tests/unit/           node:test
tests/browser/        Chrome driver and smoke test; tests/cdp.mjs is its command-line wrapper for screenshots
tools/stt.py          Vosk speech-to-text
```

Only `index.html`, `src/`, `generated/`, `exports/`, `tests/` and `shots/` are served to the browser.
Files are served with Range support, so long videos in `exports/` can be played and scrubbed in the browser.

**🎤 voice input** (Lip sync): browser speech recognition in the selected language; if the browser can't (common on Linux),
it falls back to offline [Vosk](https://alphacephei.com/vosk/) via `tools/stt.py` (English, Hindi, Gujarati, Telugu).

## The film: THE LAST LIGHT

A 10½-minute animated short in 12 scenes and an epilogue (`src/film/`), built on the same idea: every shot is a pure function of time.
Hindi narration and dialogue, English subtitles, synthesized score. The scenes appear in the sidebar with a 🎬, and
**Export film** joins them into one MP4 with no title cards. Shots cross-dissolve, bright areas bloom, the camera
drifts slightly, and the sound is stereo with a shared hall reverb and a recurring theme (`THEME` in `sound.js`).

```
src/film/script.js     every spoken line, its English subtitle, and the voice casting
src/film/scene.js      makeScene(): shots with fades, subtitles, mouth movement, sound
src/film/draw.js       drawing helpers       src/film/people.js   figures, portraits, Adi Shakti, Kaal
src/manga/             face.js, hair.js, pen.js: the head, hair and brush lines the portraits are drawn with
src/film/world.js      Earth, city, Himalayas, temple, village, the seven lights, cosmos
src/film/sound.js      instruments for the score, voice effects, mixing
src/film/scenes/       s01.js … s12.js: each scene's shot list and score
src/film/audio/        the voice lines (WAV) and manifest.js with their lengths and loudness curves
```

```bash
node tools/film-voices.mjs    # re-speak lines after editing script.js (Piper; only changed lines are redone)
node tools/film-timing.mjs    # when each line is spoken, and whether every scene still fits (--lines for all)
```

Voices are three Piper Hindi voices, separated by pace, pitch and effects: `pratham` (narrator; slower and lower
with distortion and echo for Kaal), `rohan` (Aarav), `priyamvada` (Adi Shakti; slower for the old woman, faster and
higher for the child). Subtitles and mouth movement are driven by the manifest, so scenes stay pure and can be
rendered on export workers. Sound levels were set by measurement: speech sits 3–12× above the score, peaks below 1.

## Levels

| #   | Scene              | Technique                                                                                                                                                                                                                                                                                  |
| --- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | Numbers changing   | eased counter, f(t)                                                                                                                                                                                                                                                                        |
| 2   | Color changes      | keyframed palettes, day → night                                                                                                                                                                                                                                                            |
| 3   | Birds flying       | periodic flap (sin), depth parallax                                                                                                                                                                                                                                                        |
| 4   | Fish swimming      | travelling wave along a spine, body rebuilt each frame                                                                                                                                                                                                                                     |
| 5   | Human walking      | forward-kinematics skeleton, phase-shifted joints                                                                                                                                                                                                                                          |
| 6   | Facial expressions | ~6 blendshape numbers, blinks, gaze                                                                                                                                                                                                                                                        |
| 7   | Lip sync           | Piper neural TTS (60+ languages incl. Hindi, Gujarati, Marathi, Tamil, Telugu, Bengali, Urdu) → audio analysed per frame (loudness → jaw, mid band → wide, high band → teeth) → mouth track. Same path for uploaded recordings; mic is live. Robot formant synth kept as an offline option |
| 8   | Text → scene       | prompt → Claude (CLI login, or API with `claude-opus-5-5`) writes a scene module → smoke-tested in the browser, auto-repaired on error → saved to `generated/`. "Refine current" edits an existing one                                                                                     |
| 9   | Realism / VFX      | _next_: hybrid. This repo's motion drives a diffusion model (pose/depth control) for realistic pixels                                                                                                                                                                                      |

## Story pipelines

The same folder holds the pipelines that make narrated story videos. They are scripts, not part of the app, and they
are published as working code: read them, borrow from them, adapt the paths to your machine.

**Daily Hindi and English stories** (`shots/heritage/`): vertical 1080x1920 videos made from drawn stills with camera
moves, a narrator, word captions and a score. One story is one Python module (`shots/heritage/zeher/oxy.py` is a good
example): its facts in the docstring, the picture prompts in `P`, and the narration in `LINES` with the pictures and
mood for each line.

```bash
cd shots/heritage/dwarka
python3 check_ep.py lachit                 # checks the story module before anything is made
cd ../zeher
bash story.sh oxy                          # pictures, voice, score, video and poster for one story
```

`story.sh` runs `win_z.py` (pictures, drawn on a second computer with a GPU; `draw_z.py` draws them on this one),
`voice_z.py` (narration, every word timed), `music_z.py` (score), `build_z.py` (the video, into `exports/`) and
`poster_z.py` (cover). Every step skips what is already done,
so it is safe to run again. `shots/heritage/dwarka/SCRIPT-BRIEF.md` is the brief for writing a story.

**Block-world story films** (`shots/roblox-*/`): 3D films in a toy-block look, rendered with Blender. Each film
folder has `story.py` (narration and timeline), a main file with the shots, and `score.py` (effects and music).
`shots/roblox-dream/rb.py` is the shared toolkit and `shots/roblox-short/` holds the shared scripts.

```bash
# from the repository root; the film folder here is shots/roblox-swap
python3 shots/roblox-swap/story.py voices            # writes the lines to record (v/jobs.json)
PYTHONPATH=voicegen/deps:.pydeps python3 shots/short-sample/speak.py shots/roblox-swap/v < shots/roblox-swap/v/jobs.json
python3 shots/roblox-swap/story.py timeline          # shot lengths, from the recorded voice
PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-short/sound.py roblox-swap words   # then: voice, fx, music, mix
bash shots/roblox-swap/test.sh "1A,1B" 0.5 check     # small test stills of two shots
bash shots/roblox-swap/render_local.sh               # renders every shot, then joins the film into exports/
```

These are original stories in a block-toy style. They are not affiliated with Roblox.

The pipelines expect tools that are not in this repository:

| Needed for   | Tool                                                                        | Where the scripts look                       |
| ------------ | --------------------------------------------------------------------------- | -------------------------------------------- |
| narration    | Libra-TTS (offline voices) and Vosk                                         | `voicegen/model`, `voicegen/deps`, `.pydeps` |
| pictures     | stable-diffusion.cpp (`sd-cli`) with the Anima model                        | `imagegen/bin`, `imagegen/weights`           |
| sharp stills | Real-ESRGAN (ncnn, Vulkan)                                                  | `~/apps/esrgan`                              |
| score        | fluidsynth and the GeneralUser GS SoundFont                                 | `audio-lib/GeneralUser-GS.sf2`               |
| block films  | Blender 4.5                                                                 | `~/apps/blender-4.5.5-linux-x64`             |
| every video  | ffmpeg, Python 3 with numpy and Pillow, Noto Sans Devanagari and Lato fonts | system paths, `shots/bstory/fonts`           |

Some scripts send work to a second computer with a GPU over ssh (`tools/studio-ps.sh`, `win_*.py`, `*.ps1`). The
address in them is the author's own network; replace it with yours or use the local scripts (`draw_*.py`,
`render_local.sh`).

`tools/motion2d/` has motion-capture figures for 2D films, kinetic captions and a shot-plan check; see its README.

## Skills for AI agents

`AGENTS.md` is the guide for coding agents working in this repository. `.claude/skills/` records what the project has
learned, one topic per folder: the rules every Short follows, how the story and block-film pipelines work, what makes
a story film clear, voices and score, and the publishing checklist. Claude Code loads them by itself; other agents can
read the `SKILL.md` files.

## What is not in this repository

Finished videos, pictures, sound, models and other film folders are kept out by `.gitignore`. So are two screens of
the author's own copy of the app, Manga Studio and the Schedule page: the server and the top bar leave them out when
their files are absent. The repository holds code and notes only, so a fresh clone has the app and the pipelines but
no media.

## License

MIT, see `LICENSE`. Vendored code keeps its own licence: `src/vendor/mp4-muxer.mjs` (MIT). The GeneralUser GS
SoundFont is not included; its licence is in `audio-lib/LICENSE-GeneralUser.txt`.
