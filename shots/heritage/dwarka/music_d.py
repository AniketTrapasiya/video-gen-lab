"""python3 music_d.py <ep>: a local score whose sections match the story's moods -> music/<ep>.wav. Since 25 Dec each episode gets its own Indian palette (../score.py; old single-palette version in old-scripts/music_d-v1.py)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from tl_d import timeline
from score import make
if __name__ == '__main__': make(sys.argv[1], timeline, HERE / 'music', western=False)
