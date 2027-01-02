"""Rebuild test/page.html from the current sources with the placeholder webhook.
Run from this folder (source/event-headshots):  python3 test/mkpage.py
(It runs build.py with the test hook, wraps the block in the local test page, then rebuilds with the real hook.)"""
import os, subprocess
M='<!-- SDPH Event Headshot Booths v2: PAGE BODY'
head=open('test/page-head.txt').read()  # wrapper that stands in for the Squarespace page around the block
env=dict(os.environ, HOOK='https://hooks.example.test/placeholder')
subprocess.run(['python3','build.py'],env=env,check=True,stdout=subprocess.DEVNULL)
block=open('2-event-page-code-block.txt').read()
assert 'hooks.example.test' in block and 'hooks.zapier.com' not in block
open('test/page.html','w').write(head+block+'\n<footer style="height:300px;background:#000"></footer></body></html>')
env.pop('HOOK')
subprocess.run(['python3','build.py'],env={k:v for k,v in os.environ.items() if k!='HOOK'},check=True,stdout=subprocess.DEVNULL)
assert 'hooks.zapier.com' in open('2-event-page-code-block.txt').read()
print('test page rebuilt; real block rebuilt')
