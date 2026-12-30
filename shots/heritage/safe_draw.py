"""Run sd-cli on the GPU while watching the kernel log. At the first Intel GPU error the job is killed and everything after it is drawn on the CPU
(20 Dec 2026: GPU hangs froze the laptop). NO_GPU next to this file means CPU only: delete it to try the GPU again."""
import subprocess, time
from pathlib import Path
FLAG = Path(__file__).resolve().parent / 'NO_GPU'
BAD = r'Fence expiration|GPU HANG|[Rr]esetting (rcs|chip|GT)'
def gpu_error(since):
    return subprocess.run(['journalctl', '-k', '-q', '--no-pager', '--since', since, '-g', BAD], capture_output=True, text=True).stdout.strip()
def draw(args, cwd):
    """args: sd-cli arguments without --backend. Returns 'gpu' or 'cpu'."""
    env = {'LD_LIBRARY_PATH': 'bin', 'PATH': '/usr/bin:/bin'}
    if not FLAG.exists():
        since = time.strftime('%F %T'); err = ''
        p = subprocess.Popen(['nice', '-n', '10', 'bin/sd-cli', *args, '--backend', 'te=cpu,vae=cpu,diffusion=vulkan0'], cwd=cwd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        while p.poll() is None and not err: time.sleep(1); err = gpu_error(since)
        err = err or gpu_error(since)
        if not err: return 'gpu'
        p.kill(); p.wait(); FLAG.write_text(time.strftime('%F %T ') + err[:300] + '\n'); print('GPU ERROR, switching to CPU:', err[:120], flush=True)
        Path(args[args.index('-o') + 1]).unlink(missing_ok=True)
    subprocess.run(['nice', '-n', '0', 'bin/sd-cli', *args, '-t', '4', '--backend', 'te=cpu,vae=cpu,diffusion=cpu'], cwd=cwd, env=env, capture_output=True); return 'cpu'
