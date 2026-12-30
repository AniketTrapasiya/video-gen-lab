# Video Gen Lab: guide for AI coding agents

Read this file first. If `AGENTS.local.md` exists next to it, read that too: it holds the owner's
private setup (accounts, machines, what is in flight) and wins over this file where they differ.

## What this project is

"Video as code". A film is a program that draws frame `t`, plus synthesised or recorded sound,
exported to MP4. Nothing is filmed and no paid service is required.

```
server.js, server/     Node server on http://127.0.0.1:8765 (npm start): the app and its API
src/                   the browser app: Studio, Video Library, Publish, Channel
src/lib/export/        MP4 exporter (WebCodecs + mp4-muxer, worker pool)
generated/             sample scenes made in the app
shots/heritage/        daily Hindi and English story videos: drawn stills + camera moves + voice + score
shots/roblox-*/        block-world story films rendered with Blender (shared tools: shots/roblox-short/)
shots/anime/nameless/  build.py, engine.py, cast.py: the still-picture renderer the story builders import
shots/short-sample/    speak.py: offline voices (Libra-TTS) with a spoken-word check (Vosk)
audio-lib/fsynth.py    music from a SoundFont through fluidsynth
tools/                 stt.py, film-*.mjs, youtube.mjs, studio-ps.sh, motion2d/ (mocap figures, captions, shot check)
docs/shorts-rules.md   rules every Short follows
.claude/skills/        what the project has learned, one skill per topic
tests/                 unit tests and the headless-Chrome smoke test
```

## Run and check

```bash
npm install
npm start          # http://127.0.0.1:8765
npm test           # unit tests: scene purity, export timeline, speech, server helpers
npm run smoke      # headless Chrome: every scene renders, exports play
```

The story pipelines need extra local tools that are not in the repository. See "Story pipelines"
in `README.md`.

## Rules

1. **Free and local first.** No paid APIs, GPU rentals or subscriptions unless the owner asks.
2. **Original content only.** Never recreate an existing show, film, character or brand. A look may be
   inspired by a style; it is never a copy, and brand names stay out of titles.
3. **Never publish or schedule anything unless the owner asked for it.**
4. **Secrets stay out of the repository, chat and logs.** Keys live in `.env` and in
   `~/.config/video-gen-lab/`. Never print them.
5. **Look at your output before reporting.** Render frames or a contact sheet, check the sound, and
   say what you saw.
6. **Never delete exports or other people's work**, and stop only the processes you started.
7. **One GPU job at a time.** Check before starting one.

## Repository rules

The same folder is a working studio and a public repository. The repository holds code and notes only.

- **Never commit** media (video, pictures, sound), models, exports, keys, account ids, machine addresses,
  private production notes or anything about a person.
- `.gitignore` uses allow-lists for `shots/`, `tools/`, `generated/` and `docs/`: a new file there
  is private until a line lets it in. To publish a new story folder or tool, add that line and say so.
- "Remove from the repository" means ignore it in `.gitignore`. Do not delete files from disk unless the
  owner says to delete them.
- Manga Studio and the Schedule page are local-only screens. The app must keep working without their files
  (`optionalModule` in `server/config.js`, `OPTIONAL` in `src/nav.js`).
- No absolute home paths in code: use `$HOME`, `Path.home()` or a path relative to the file.
- Before a commit, read `git status` and `git diff --cached --stat`. If a file you did not expect is
  staged, stop and fix `.gitignore`.
- Never push unless the owner asked for that push.

## Skills

`.claude/skills/<name>/SKILL.md` records what was learned the hard way: how the pipelines work, what
made videos fail and what fixed them. Read the matching skill before starting that kind of work.

When a lesson is learned (the owner rejects something, a bug costs an hour, a rule changes), update the
matching skill in the same piece of work, or add a new one. Write the rule, why it exists and how to
apply it. Keep names of accounts, people and machines out of skills.
