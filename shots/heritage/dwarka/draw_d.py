"""Uses ../safe_draw.py: GPU with a guard, CPU after the first GPU error. python3 draw_p.py p1 [names]: draw vertical pictures (432x768) with Anima, upscale 4x. Shares /tmp/nameless-gpu.lock with the other drawing jobs (one GPU job at a time)."""
import fcntl, importlib, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
from cast_d import STYLE
HERE = Path(__file__).resolve().parent; sys.path.insert(1, str(HERE.parent)); from safe_draw import draw; IMG = HERE.parents[2] / 'imagegen'
name, *only = sys.argv[1:]; m = importlib.import_module(name); d = HERE / 'pics' / name; (d / 'up').mkdir(parents=True, exist_ok=True)
def noisy(p):
    a = np.asarray(Image.open(p).convert('L'), np.float32); return np.abs(np.diff(a, axis=1)).mean() > 22
for k, (prompt, seed) in m.P.items():
    if only and k not in only: continue
    f = d / f'{k}.png'
    if f.exists() and (d / 'up' / f'{k}.png').exists(): continue
    lock = open('/tmp/nameless-gpu.lock', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
    for tr in range(3):
        if tr == 0 and f.exists() and not only and not noisy(f): break
        draw(['--diffusion-model', 'weights/anima-turbo-v1.2.safetensors', '--vae', 'weights/qwen_image_vae.safetensors', '--llm', 'weights/qwen_3_06b_base.safetensors',
              '--cfg-scale', '1', '--steps', '8', '--sampling-method', 'euler', '-W', '432', '-H', '768', '-p', f'{getattr(m, "STYLE", STYLE)}, {prompt}', '-s', str(seed + 1000 * tr), '-o', str(f)], IMG)
        if f.exists() and not noisy(f): break
        print(k, 'noise or failed, again', flush=True); f.unlink(missing_ok=True)
    if not f.exists() or noisy(f):
        f.unlink(missing_ok=True); lock.close(); print(time.strftime('%T'), name, k, 'BAD, left for a later run', flush=True); continue
    subprocess.run(['nice', '-n', '15', str(Path.home() / 'apps/esrgan/realesrgan-ncnn-vulkan'), '-i', str(f), '-o', str(d / 'up' / f'{k}.png'), '-n', 'realesr-animevideov3', '-s', '4', '-m', str(Path.home() / 'apps/esrgan/models')], env={'PATH': '/usr/bin:/bin', 'VK_ICD_FILENAMES': '/usr/share/vulkan/icd.d/lvp_icd.json', 'VK_DRIVER_FILES': '/usr/share/vulkan/icd.d/lvp_icd.json'}, capture_output=True)
    lock.close(); print(time.strftime('%T'), name, k, 'ok', flush=True)
