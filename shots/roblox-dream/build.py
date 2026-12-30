"""Packs scene01.client.luau into a place file that opens in Roblox Studio: python3 shots/roblox-dream/build.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
src = (H / 'scene01.client.luau').read_text(); assert ']]>' not in src
def item(cls, props, kids=''): return f'<Item class="{cls}" referent="{cls}"><Properties><string name="Name">{cls}</string>{props}</Properties>{kids}</Item>'
script = item('LocalScript', f'<bool name="Disabled">false</bool><ProtectedString name="Source"><![CDATA[{src}]]></ProtectedString>').replace('<string name="Name">LocalScript', '<string name="Name">Scene01')
xml = ('<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="4">'
  + item('Workspace', '<bool name="StreamingEnabled">false</bool>') + item('Players', '<bool name="CharacterAutoLoads">false</bool>')
  + item('Lighting', '<token name="Technology">4</token><bool name="GlobalShadows">true</bool>')
  + item('StarterPlayer', '', item('StarterPlayerScripts', '', script)) + '</roblox>')
(H / 'last-dreamer-scene01.rbxlx').write_text(xml); print('ok', len(xml))
