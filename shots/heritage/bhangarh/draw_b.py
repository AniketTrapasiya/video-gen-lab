"""python3 draw_b.py b1 [names]: draw vertical pictures (432x768) with Anima, upscale 4x. Shares /tmp/nameless-gpu.lock with the other drawing jobs (one GPU job at a time)."""
import fcntl, importlib, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
from cast_b import STYLE
HERE = Path(__file__).resolve().parent; IMG = HERE.parents[2] / 'imagegen'
name, *only = sys.argv[1:]; m = importlib.import_module(name); d = HERE / 'pics' / name; (d / 'up').mkdir(parents=True, exist_ok=True)
def noisy(p):
    a = np.asarray(Image.open(p).convert('L'), np.float32); return np.abs(np.diff(a, axis=1)).mean() > 22
for k, (prompt, seed) in m.P.items():
    if only and k not in only: continue
    f = d / f'{k}.png'
    if f.exists() and (d / 'up' / f'{k}.png').exists(): continue
    lock = open('/tmp/nameless-gpu.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
    for tr in range(3):
        if f.exists() and not only: break
        subprocess.run(['bin/sd-cli', '--diffusion-model', 'weights/anima-turbo-v1.2.safetensors', '--vae', 'weights/qwen_image_vae.safetensors', '--llm', 'weights/qwen_3_06b_base.safetensors',
                        '--backend', 'te=cpu,vae=cpu,diffusion=vulkan0', '--cfg-scale', '1', '--steps', '8', '--sampling-method', 'euler', '-W', '432', '-H', '768',
                        '-p', f'{STYLE}, {prompt}', '-s', str(seed + 1000 * tr), '-o', str(f)], cwd=IMG, env={'LD_LIBRARY_PATH': 'bin', 'PATH': '/usr/bin:/bin'}, capture_output=True)
        if f.exists() and not noisy(f): break
        print(k, 'noise or failed, again', flush=True); only = []
    subprocess.run([str(Path.home() / 'apps/esrgan/realesrgan-ncnn-vulkan'), '-i', str(f), '-o', str(d / 'up' / f'{k}.png'), '-n', 'realesr-animevideov3', '-s', '4', '-m', str(Path.home() / 'apps/esrgan/models')], capture_output=True)
    lock.close(); print(time.strftime('%T'), name, k, 'ok', flush=True)
