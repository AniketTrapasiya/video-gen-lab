#!/bin/bash
# do_v2.sh <folder> <cover key>: title+tags, then cover, then caption (the caption last = folder ready)
cd "$(dirname "$0")" || exit 1
python3 -c "import upload_text_v2 as u; u.write('$1', only=['yt-title','tags'])" &&
python3 cover_v2.py "$2" &&
python3 -c "import upload_text_v2 as u; u.write('$1', only=['caption'])"
