"""Offline speech-to-text with Vosk.

Usage: python3 tools/stt.py <lang>  < raw 16 kHz mono signed 16-bit PCM on stdin
Prints {"text": "..."}. The model for <lang> downloads on first use into voices/stt/.
"""
import json
import os
import sys
import urllib.request
import zipfile

MODELS = {
    "en": "vosk-model-small-en-us-0.15",
    "hi": "vosk-model-small-hi-0.22",
    "gu": "vosk-model-small-gu-0.42",
    "te": "vosk-model-small-te-0.42",
}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voices", "stt")


# Hugging Face mirror is much faster where it has the model; alphacephei.com is the original source.
SOURCES = [
    "https://huggingface.co/rhasspy/vosk-models/resolve/main/{lang}/{name}.zip",
    "https://alphacephei.com/vosk/models/{name}.zip",
]


def download(url, dest):
    """Download with resume, so an interrupted slow download continues where it stopped."""
    part = dest + ".part"
    have = os.path.getsize(part) if os.path.exists(part) else 0
    req = urllib.request.Request(url, headers={"Range": f"bytes={have}-"} if have else {})
    with urllib.request.urlopen(req, timeout=60) as res:
        if have and res.status != 206:  # server ignored the range: start over
            have = 0
        with open(part, "ab" if have else "wb") as f:
            while chunk := res.read(1 << 16):
                f.write(chunk)
    os.rename(part, dest)


def ensure_model(lang):
    name = MODELS[lang]
    path = os.path.join(ROOT, name)
    if not os.path.isdir(path):
        os.makedirs(ROOT, exist_ok=True)
        archive = path + ".zip"
        last = None
        for i, src in enumerate(SOURCES):
            try:
                # each source keeps its own partial file so a resume never mixes two servers
                download(src.format(lang=lang, name=name), f"{archive}.{i}")
                os.rename(f"{archive}.{i}", archive)
                break
            except Exception as e:  # try the next source
                last = e
        else:
            raise RuntimeError(f"could not download the {lang} speech model: {last}")
        with zipfile.ZipFile(archive) as z:
            z.extractall(ROOT)
        os.remove(archive)
    return path


def main():
    lang = sys.argv[1]
    if lang not in MODELS:
        print(json.dumps({"error": f"offline dictation supports: {', '.join(MODELS)}"}))
        return
    try:
        path = ensure_model(lang)
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        return

    from vosk import KaldiRecognizer, Model, SetLogLevel

    SetLogLevel(-1)
    rec = KaldiRecognizer(Model(path), 16000)
    data = sys.stdin.buffer.read()
    parts = []
    for i in range(0, len(data), 8000):
        if rec.AcceptWaveform(data[i : i + 8000]):
            parts.append(json.loads(rec.Result())["text"])
    parts.append(json.loads(rec.FinalResult())["text"])
    print(json.dumps({"text": " ".join(p for p in parts if p)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
