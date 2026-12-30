"""python3 win_z.py tobacco [names]: draw a story's missing pictures on the Windows GTX 1650 (~67 s each incl. 4x upscale) -> pics/<name>/<k>.png + up/<k>.png.
Shares the Windows GPU with other sessions: takes /tmp/win-gpu.lock around every picture and waits while any sd-cli.exe / esrgan runs there."""
import fcntl, importlib, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(HERE))
KEY = ['-i', str(Path.home() / '.ssh/gpu1650_ed25519'), '-o', 'BatchMode=yes', '-o', 'LogLevel=ERROR', '-o', 'ConnectTimeout=10']
HOST = '18002@192.168.137.1'
name, *only = sys.argv[1:]; m = importlib.import_module(name); d = HERE / 'pics' / name; (d / 'up').mkdir(parents=True, exist_ok=True)
WD = f'zeher\\{name}'


def ps(script):
    return subprocess.run([str(ROOT / 'tools/studio-ps.sh')], input=script, text=True, capture_output=True).stdout


def noisy(p):
    a = np.asarray(Image.open(p).convert('L'), np.float32); return np.abs(np.diff(a, axis=1)).mean() > 22


ps(f'New-Item -ItemType Directory -Force C:\\videolab\\{WD} | Out-Null')
for k, (prompt, seed) in m.P.items():
    if only and k not in only: continue
    if (d / f'{k}.png').exists() and (d / 'up' / f'{k}.png').exists(): continue
    for tr in range(3):
        s = seed + 1000 * tr
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as f: f.write(f'{m.STYLE}, {prompt}')
        subprocess.run(['scp', '-q', *KEY, f.name, f'{HOST}:C:/videolab/zeher/{name}/{k}.txt']); Path(f.name).unlink()
        lock = open('/tmp/win-gpu.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
        while 'BUSY' in ps("if (Get-Process sd-cli,realesrgan-ncnn-vulkan,rife-ncnn-vulkan -ErrorAction SilentlyContinue) { 'BUSY' }"): time.sleep(20)
        out = ps(f'''Set-Location C:\\videolab
Remove-Item {WD}\\{k}.png,{WD}\\up-{k}.png -ErrorAction SilentlyContinue
$p = Get-Content -Raw {WD}\\{k}.txt; & bin\\sd-cli.exe --diffusion-model weights\\anima-turbo-q8_0.gguf --vae weights\\qwen_image_vae.safetensors --llm weights\\qwen_3_06b_base.safetensors --backend "te=cpu,vae=cpu,diffusion=vulkan0" --cfg-scale 1 --steps 8 --sampling-method euler -W 432 -H 768 -p $p -s {s} -o {WD}\\{k}.png *> {WD}\\{k}.log
if (Test-Path {WD}\\{k}.png) {{ & smooth\\esrgan\\realesrgan-ncnn-vulkan.exe -i {WD}\\{k}.png -o {WD}\\up-{k}.png -n realesr-animevideov3 -s 4 -m smooth\\esrgan\\models *> {WD}\\{k}-up.log }}
Test-Path {WD}\\up-{k}.png''')
        lock.close()
        if 'True' not in out: print(time.strftime('%T'), k, 'failed on Windows, again', flush=True); continue
        subprocess.run(['scp', '-q', *KEY, f'{HOST}:C:/videolab/zeher/{name}/{k}.png', str(d / f'{k}.png')])
        subprocess.run(['scp', '-q', *KEY, f'{HOST}:C:/videolab/zeher/{name}/up-{k}.png', str(d / 'up' / f'{k}.png')])
        if (d / f'{k}.png').exists() and not noisy(d / f'{k}.png'): print(time.strftime('%T'), name, k, 'ok', flush=True); break
        print(k, 'noisy, again', flush=True); (d / f'{k}.png').unlink(missing_ok=True); (d / 'up' / f'{k}.png').unlink(missing_ok=True)
    else: print(time.strftime('%T'), name, k, 'BAD, left for a later run', flush=True)
print('WIN DONE', name, flush=True)
