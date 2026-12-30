"""python3 music_z.py <name>: a local score whose sections match the story's moods -> music/<name>.wav. Since 25 Dec each story gets its own palette (../score.py): cinematic Western for English Poison Stories, Indian for Hindi Zeher (old version in old-scripts/music_z-v1.py)."""
import importlib, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from tl_z import timeline
from score import make
if __name__ == '__main__': make(sys.argv[1], timeline, HERE / 'music', western=getattr(importlib.import_module(sys.argv[1]), 'LANG', 'hi') == 'en')
