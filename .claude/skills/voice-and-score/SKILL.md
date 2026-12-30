---
name: voice-and-score
description: How narration and music are made for the story videos (free offline voices, auditions, word timing, per-story score palettes, levels). Use when recording a voice, changing pace, or making or mixing a score.
---

# Voice and score

## Voice

- Free and local first. `shots/short-sample/speak.py` speaks lines with offline Libra-TTS voices and reads
  each take back with Vosk to check the words. Run it from the repository root with
  `PYTHONPATH=voicegen/deps:.pydeps`.
- Paid voice services are used only when the owner asks. Their credits are scarce: audition one line, and
  record a full script only after the owner approves both the voice and the text.
- One narrator per film unless the owner asks for a cast.
- Takes are cached by a hash of voice, style, pace, text and seed, so only changed lines are recorded
  again. To redo one bad line, change its seed (`SEEDS = {line_index: 2}` in the story module).
- Every word is timed with speech recognition; captions and cuts are placed from those timings.
- Length is set by `TARGET` in the story module. The voice step records at a natural pace and works out
  the tempo. After speeding up, check the take is still understood.
- No whooshes or noise between lines. Only real impact hits.

## Score

- Every story gets its own score. `shots/heritage/score.py` picks a palette (key, tempo, scale, lead
  instruments, drums) from the story's name, or from `MUSIC = n` in the module. Set `MUSIC` so that
  neighbours in the release order sound different.
- Indian palettes for Hindi heritage stories, cinematic Western ones for English stories.
- The score's sections follow the story's moods, so a mood change in `LINES` changes the music.
- Music is rendered locally through fluidsynth with the GeneralUser GS SoundFont (`audio-lib/fsynth.py`).
  The SoundFont is a download, placed at `audio-lib/GeneralUser-GS.sf2`.
- Music must be melodic and continuous. Synth beeps and a different track for every mood were rejected.

## Levels

- Voice about -12 to -14 dB, music 10-12 dB under it.
- Master to -14 LUFS with a -1 dBTP peak:
  `ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k out.mp4`.
  Keep the original export too.
- Listen to the hook, one middle section and the ending before calling a mix done.
