"""python3 draw_win.py abbakka d1 lepakshi1:hook,gap ...: draws pictures on the Windows laptop's GTX 1650 (about 110 s each), last picture first,
while draw_d.py goes first to last on this laptop. 'ep:a,b' REdraws just those pictures: the new one replaces the old only when it is ready, and the
old one moves to pics/<ep>/rejected/. Waits for the Windows laptop's Wi-Fi hotspot, joins it, and waits again if it drops. One Windows drawing at a time
(/tmp/win-gpu.lock). Pictures land with a rename, so draw_d.py never sees half a file."""
import fcntl, importlib, os, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
from cast_d import STYLE
HERE = Path(__file__).resolve().parent
# the hotspot name and ssh address of the Windows laptop are private: ~/.config/video-gen-lab/studio.json {"ssid": ..., "host": "user@address"}
import json; _f = Path.home() / '.config/video-gen-lab/studio.json'; _c = json.loads(_f.read_text()) if _f.exists() else {}
SSID, HOST = os.environ.get('STUDIO_SSID') or _c.get('ssid', ''), os.environ.get('STUDIO_HOST') or _c.get('host', '')
if not (SSID and HOST): sys.exit('draw_win.py: set ssid and host in ~/.config/video-gen-lab/studio.json')
K = ['-i', str(Path.home() / '.ssh/gpu1650_ed25519'), '-o', 'BatchMode=yes', '-o', 'LogLevel=ERROR', '-o', 'ConnectTimeout=8', '-o', 'ServerAliveInterval=10', '-o', 'ServerAliveCountMax=4']
def say(*a): print(time.strftime('%T'), *a, flush=True)
def run(c, t=60):
    try: return subprocess.run(c, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired: return subprocess.CompletedProcess(c, 99, '', 'timeout')
def ssh(cmd, t=60): return run(['ssh', *K, HOST, cmd], t)
def connect():
    told = False
    while ssh('hostname').returncode:
        if SSID in run(['nmcli', '-t', '-f', 'SSID', 'dev', 'wifi', 'list', '--rescan', 'yes']).stdout.split('\n'):
            say('hotspot found, joining:', run(['nmcli', 'dev', 'wifi', 'connect', SSID]).stdout.strip()[-80:]); time.sleep(4)
        else:
            if not told: say('waiting for the hotspot'); told = True
            time.sleep(25)
def busy(): return 'sd-cli' in ssh('tasklist /FI "IMAGENAME eq sd-cli.exe"').stdout
def noisy(p): return np.abs(np.diff(np.asarray(Image.open(p).convert('L'), np.float32), axis=1)).mean() > 22
def one(ep, k, style, prompt, seed, redo):
    d = HERE / 'pics' / ep; (d / 'up').mkdir(parents=True, exist_ok=True); n = f'hw_{ep}_{k}'; tmp = d / f'.{k}.win.png'; up = d / f'.{k}.win.up.png'; txt = d / f'.{k}.txt'
    txt.write_text(f'{style}, {prompt}'); t = time.time()
    if run(['scp', '-q', *K, str(txt), f'{HOST}:C:/videolab/out/{n}.txt']).returncode: return False
    txt.unlink(); r = ssh(f'powershell -NoProfile -ExecutionPolicy Bypass -File C:\\videolab\\draw.ps1 -Name {n} -Seed {seed} -W 432 -H 768', 420)
    if run(['scp', '-q', *K, f'{HOST}:C:/videolab/out/{n}-{seed}.png', str(tmp)]).returncode: say(ep, k, 'no picture:', (r.stdout + r.stderr)[-200:]); return False
    if noisy(tmp): say(ep, k, 'noise'); tmp.unlink(); return False
    e = {'PATH': '/usr/bin:/bin', 'VK_ICD_FILENAMES': '/usr/share/vulkan/icd.d/lvp_icd.json', 'VK_DRIVER_FILES': '/usr/share/vulkan/icd.d/lvp_icd.json'}
    A = Path.home() / 'apps/esrgan'; subprocess.run([str(A / 'realesrgan-ncnn-vulkan'), '-i', str(tmp), '-o', str(up), '-n', 'realesr-animevideov3', '-s', '4', '-m', str(A / 'models')], env=e, capture_output=True)
    if not up.exists(): say(ep, k, 'upscale failed'); return False
    if redo:      # keep the picture that is being replaced
        (d / 'rejected').mkdir(exist_ok=True); s = time.strftime('%H%M%S')
        if (d / f'{k}.png').exists(): os.replace(d / f'{k}.png', d / 'rejected' / f'{k}-{s}.png')
        if (d / 'up' / f'{k}.png').exists(): os.replace(d / 'up' / f'{k}.png', d / 'rejected' / f'{k}-{s}-up.png')
    os.replace(up, d / 'up' / f'{k}.png'); os.replace(tmp, d / f'{k}.png'); say(ep, k, 'redrawn' if redo else 'ok', round(time.time() - t), 's'); return True
for arg in sys.argv[1:]:
    ep, _, only = arg.partition(':'); only = [x for x in only.split(',') if x]; m = importlib.import_module(ep); d = HERE / 'pics' / ep; fails, done = {}, set()
    while True:
        todo = [k for k in reversed(list(m.P)) if fails.get(k, 0) < 3 and ((k in only and k not in done) if only else not (d / 'up' / f'{k}.png').exists())]
        if not todo: break
        k = todo[0]; prompt, seed = m.P[k]; connect()
        with open('/tmp/win-gpu.lock', 'w') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if not only and (d / 'up' / f'{k}.png').exists(): continue
            while busy(): say('the Windows graphics card is busy with another drawing, waiting'); time.sleep(45)
            ok = one(ep, k, getattr(m, 'STYLE', STYLE), prompt, seed + 1000 * fails.get(k, 0), bool(only))
        if ok: done.add(k)
        else: fails[k] = fails.get(k, 0) + 1; time.sleep(5)
    bad = [k for k, n in fails.items() if n >= 3]
    if bad: say(ep, 'GAVE UP on', bad)
say('DONE', ' '.join(sys.argv[1:]))
