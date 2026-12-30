#!/bin/bash
# Turns a scene's Luau layout into its animation file: export/export.sh scene01
cd "$(dirname "$0")/.."; T=$(mktemp --suffix=.luau); cat export/mock.luau $1.client.luau export/export_tail.luau > $T
export/luau/luau $T > $1.anim.json.new && python3 -c "import json,sys;d=json.load(open('$1.anim.json.new'));print(len(d['parts']),'parts',len(d['frames']),'frames')" && mv $1.anim.json.new $1.anim.json; rm -f $T
