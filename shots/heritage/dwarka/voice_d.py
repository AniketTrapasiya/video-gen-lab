"""PYTHONPATH=voicegen/deps:.pydeps python3 shots/heritage/dwarka/voice_p.py p1   (repo root): free Libra Sam, Hindi, dramatic fast; time every word with Hindi Vosk -> p1.json"""
import hashlib, importlib, json, sys, wave
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'shots/short-sample'))
from speak import trim, tighten
VOICE, STYLE, PACE = 'sam', 'dramatic', 'fast'
TEMPO = 1.15     # sped up after recording (pitch kept), to fit about 90 s per part
name = sys.argv[1]; m = importlib.import_module(name); T = HERE / 'voice' / name; T.mkdir(parents=True, exist_ok=True); SEED = getattr(m, 'SEEDS', {})
jobs = [dict(id=hashlib.sha1(f'{VOICE}|{STYLE}|{PACE}|{t}|{SEED.get(i, 1)}'.encode()).hexdigest()[:12], text=t, seed=SEED.get(i, 1)) for i, (t, *_) in enumerate(m.LINES)]
import os
good = lambda p: p.exists() and p.stat().st_size > 2000     # a power cut once left an empty file behind
todo = [j for j in jobs if not good(T / f"{j['id']}.wav")]
if todo:
    from libra_tts import LibraTTS
    tts = LibraTTS(str(ROOT / 'voicegen/model'), backend='onnx', threads=6)
    for j in todo:
        a = tts.synthesize(j['text'], voice=VOICE, lang=getattr(m, 'LANG', 'hi'), style=STYLE, pace=PACE, seed=j['seed'])
        a = tighten(trim(a, tts.sample_rate), tts.sample_rate); a = a * (.89 / max(float(np.abs(a).max()), 1e-6))
        tmp = T / f"{j['id']}.part.wav"
        with wave.open(str(tmp), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(tts.sample_rate); w.writeframes((a * 32767).astype(np.int16).tobytes())
        os.replace(tmp, T / f"{j['id']}.wav")
        print('recorded', j['text'][:30], round(len(a) / tts.sample_rate, 1), flush=True)
from vosk import KaldiRecognizer, Model, SetLogLevel
import difflib
SetLogLevel(-1); model = Model(str(ROOT / ('voices/stt/vosk-model-small-en-us-0.15' if getattr(m, 'LANG', 'hi') == 'en' else 'voices/stt/vosk-model-small-hi-0.22'))); out = []
clean = lambda w: w.strip(',.!?:…"।;').lower()
import subprocess
TEMPO = getattr(m, 'TEMPO', TEMPO)
if hasattr(m, 'TARGET'):     # written long: the voice is sped up so the whole video lands near TARGET seconds (never past 1.45, it must stay clear)
    nat = 0.0
    for j in jobs:
        with wave.open(str(T / f"{j['id']}.wav")) as w: nat += w.getnframes() / w.getframerate()
    n = len(jobs); pauses = .12 + .08 * n + .14 * sum(1 for l in m.LINES[1:] if l[3]) + 1.5
    TEMPO = round(min(1.45, max(1.0, nat / (float(__import__('os').environ.get('TARGET') or m.TARGET) - pauses))), 2); print('voice as recorded', round(nat, 1), 's -> tempo', TEMPO, flush=True)
for j in jobs:
    sp = T / f"{j['id']}@{TEMPO}.wav"
    if not good(sp):
        tmp = T / f"{j['id']}@{TEMPO}.part.wav"; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(T / f"{j['id']}.wav"), '-af', f'atempo={TEMPO}', str(tmp)], check=True); os.replace(tmp, sp)
    j['id'] = f"{j['id']}@{TEMPO}"
for j, (text, *_) in zip(jobs, m.LINES):
    with wave.open(str(T / f"{j['id']}.wav")) as w: rate, a = w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    dur = len(a) / rate; a16 = np.interp(np.arange(0, len(a), rate / 16000), np.arange(len(a)), a).astype(np.int16); shown = text.split()
    rec = KaldiRecognizer(model, 16000); rec.SetWords(True); rec.AcceptWaveform(a16.tobytes()); h = json.loads(rec.FinalResult()).get('result', [])
    score = difflib.SequenceMatcher(None, [clean(x) for x in shown], [x['word'] for x in h]).ratio()
    ok = len(h) == len(shown)
    if ok: ts = [(x['start'], x['end']) for x in h]
    else:
        tot = sum(len(w) + 2 for w in shown); t = .05; ts = []
        for w in shown: d = (dur - .1) * (len(w) + 2) / tot; ts.append((t, t + d)); t += d
    out.append(dict(file=f"voice/{name}/{j['id']}.wav", text=text, dur=round(dur, 3), ok=ok, heard=round(score, 2), words=[dict(w=w, s=round(s, 3), e=round(e, 3)) for w, (s, e) in zip(shown, ts)]))
(HERE / f'{name}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out), 'lines', round(sum(l['dur'] for l in out), 1), 's; understood:', [l['heard'] for l in out])
