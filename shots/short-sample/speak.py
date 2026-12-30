"""Speaks lines with the offline Libra-TTS voices, then reads each take back with Vosk to check the words.

Usage: PYTHONPATH=voicegen/deps:.pydeps python3 shots/short-sample/speak.py <out-dir> < jobs.json
jobs: [{"id", "text", "voice", "style", "pace", "seed"}]; writes <out-dir>/<id>.wav and prints one JSON line per job.
"""
import json
import os
import sys
import time
import wave

import numpy as np
from libra_tts import LibraTTS
from vosk import KaldiRecognizer, Model, SetLogLevel

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def trim(audio, rate, floor_db=-42.0, pad=0.05):
    """Cuts the silence around the speech, so mouths start moving when the voice does."""
    step = rate // 100
    n = len(audio) // step
    level = np.sqrt(np.square(audio[: n * step].reshape(n, step)).mean(1))
    loud = np.flatnonzero(level > level.max() * 10 ** (floor_db / 20))
    if not len(loud):
        return audio
    keep = int(pad * rate)
    return audio[max(0, loud[0] * step - keep) : (loud[-1] + 1) * step + keep]


def tighten(audio, rate, longest=0.35, floor_db=-42.0):
    """Shortens long silences inside a line, which would drag the comic timing."""
    step = rate // 100
    n = len(audio) // step
    level = np.sqrt(np.square(audio[: n * step].reshape(n, step)).mean(1))
    keep, quiet = np.ones(len(audio), bool), 0
    for i, v in enumerate(level):
        quiet = quiet + 1 if v <= level.max() * 10 ** (floor_db / 20) else 0
        if quiet > longest * 100:
            keep[i * step : (i + 1) * step] = False
    return audio[keep]


def heard(recognizer_model, audio, rate):
    at = np.arange(0, len(audio), rate / 16000)
    pcm = (np.interp(at, np.arange(len(audio)), audio) * 32767).astype(np.int16)
    pcm = np.concatenate([np.zeros(8000, np.int16), pcm, np.zeros(8000, np.int16)]).tobytes()
    rec = KaldiRecognizer(recognizer_model, 16000)
    parts = []
    for i in range(0, len(pcm), 8000):
        if rec.AcceptWaveform(pcm[i : i + 8000]):
            parts.append(json.loads(rec.Result())["text"])
    parts.append(json.loads(rec.FinalResult())["text"])
    return " ".join(p for p in parts if p)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    jobs = json.load(sys.stdin)
    SetLogLevel(-1)
    recognizer = Model(os.path.join(ROOT, "voices", "stt", "vosk-model-small-en-us-0.15"))
    tts = LibraTTS(os.path.join(ROOT, "voicegen", "model"), backend="onnx", threads=4)
    for job in jobs:
        start = time.time()
        audio = tts.synthesize(
            job["text"],
            voice=job["voice"],
            lang="en",
            style=job.get("style"),
            pace=job.get("pace"),
            seed=job.get("seed", 0),
        )
        audio = tighten(trim(audio, tts.sample_rate), tts.sample_rate)
        audio = audio * (0.89 / max(float(np.abs(audio).max()), 1e-6))
        with wave.open(os.path.join(out, job["id"] + ".wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(tts.sample_rate)
            w.writeframes((audio * 32767).astype(np.int16).tobytes())
        result = {
            "id": job["id"],
            "seconds": round(len(audio) / tts.sample_rate, 2),
            "took": round(time.time() - start, 1),
            "heard": heard(recognizer, audio, tts.sample_rate),
        }
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
