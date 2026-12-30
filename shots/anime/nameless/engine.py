#!/usr/bin/env python3
"""बेनाम episodes: drawn stills + camera moves + fight effects, ElevenLabs voices.
  python3 engine.py count ep1        characters to record (ElevenLabs credits)
  python3 engine.py voice ep1        record missing lines (cached by voice+text)
  python3 engine.py draw ep1 [a b]   draw missing pictures on this laptop (Anima, 768x432), optional shot range
  python3 engine.py build ep1        exports/benam-ep1.mp4
"""
import hashlib, importlib, json, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
IMG = ROOT / 'imagegen'
sys.path.insert(0, str(HERE))
from cast import STYLE, VOICES, LANG_VOICES


def ep(name):
    return importlib.import_module(name)


def shot_lines(sh, lang='hi'):
    ls = sh.get('lines', [])
    return ls if lang == 'hi' else [(w, t) for (w, _), t in zip(ls, sh['en'])]


def lines(e, lang='hi'):
    for i, sh in enumerate(e.SHOTS):
        for who, text in shot_lines(sh, lang):
            yield i, who, text


def vid(who, lang='hi'): return LANG_VOICES.get(lang, {}).get(who, VOICES[who])


def take(who, text, lang='hi'):
    h = hashlib.sha1(f'{vid(who, lang)}|{text}'.encode()).hexdigest()[:12]
    return HERE / 'voice' / f'{who}-{h}.mp3'


def spoken(text):  # what ElevenLabs bills: the tags count too
    return len(text)


def count(name, lang='hi'):
    e = ep(name); new = [(w, t) for _, w, t in lines(e, lang) if not take(w, t, lang).exists()]
    print(f'{len(new)} lines to record, {sum(spoken(t) for _, t in new)} characters')


def key():
    for line in (ROOT / '.env').read_text().splitlines():
        k, _, v = line.strip().removeprefix('export ').partition('=')
        if k.strip() == 'ELEVENLABS_KEY': return v.strip().strip('"\'')


def say(who, text, out, lang='hi'):
    body = json.dumps({'text': text, 'model_id': 'eleven_v3', 'language_code': lang}).encode()
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid(who, lang)}?output_format=mp3_44100_128', data=body,
                                 headers={'xi-api-key': key(), 'Content-Type': 'application/json'})
    for a in range(6):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: out.write_bytes(r.read()); return
        except urllib.error.HTTPError as err: raise SystemExit(f'{err.code}: {err.read().decode()[:300]}')
        except urllib.error.URLError: time.sleep(5)
    raise SystemExit('no connection')


def voice(name, lang='hi'):
    (HERE / 'voice').mkdir(exist_ok=True)
    for i, who, text in lines(ep(name), lang):
        out = take(who, text, lang)
        if out.exists(): continue
        say(who, text, out, lang); print(f'{i:02d} {who}: {text}', flush=True)


def pic(name, i): return HERE / 'pics' / name / f'{i:02d}.png'


def draw(name, a=0, b=999):
    e = ep(name); (HERE / 'pics' / name).mkdir(parents=True, exist_ok=True)
    for i, sh in enumerate(e.SHOTS):
        i = sh.get('src', i)
        if sh.get('cold') or not (a <= i <= b) or 'pic' not in sh or pic(name, i).exists(): continue
        seed = sh.get('seed', 100 + i)
        r = subprocess.run(['bin/sd-cli', '--diffusion-model', 'weights/anima-turbo-v1.2.safetensors', '--vae', 'weights/qwen_image_vae.safetensors',
                            '--llm', 'weights/qwen_3_06b_base.safetensors', '--backend', 'te=cpu,vae=cpu,diffusion=vulkan0', '--cfg-scale', '1',
                            '--steps', '8', '--sampling-method', 'euler', '-W', '768', '-H', '432', '-p', f"{STYLE}, {sh['pic']}", '-s', str(seed),
                            '-o', str(pic(name, i))], cwd=IMG, env={'LD_LIBRARY_PATH': 'bin', 'PATH': '/usr/bin:/bin'}, capture_output=True, text=True)
        print(time.strftime('%T'), name, i, 'ok' if pic(name, i).exists() else r.stderr[-300:], flush=True)


if __name__ == '__main__':
    cmd, name, *rest = sys.argv[1:]
    if cmd == 'count': count(name, *rest)
    elif cmd == 'voice': voice(name, *rest)
    elif cmd == 'draw': draw(name, *map(int, rest))
    elif cmd == 'build':
        from build import build; build(name, *rest)
    elif cmd == 'teaser':
        from build import teaser; teaser(name, *rest)
