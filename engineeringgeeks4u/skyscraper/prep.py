"""times.js (word times + caption chunks) and font.js for scene3d.js. Usage: python3 prep.py voice.json font.ttf"""
import json,sys,base64
L=json.load(open('lines.json')); T=json.load(open(sys.argv[1]))
open('times.js','w').write('export default '+json.dumps([{**t,'cap':l['cap'],'joke':l.get('joke')} for l,t in zip(L,T)])+';')
open('font.js','w').write('export default "'+base64.b64encode(open(sys.argv[2],'rb').read()).decode()+'";')
for l in L: assert len(' '.join(l['cap']).replace('|',' ').split())==len(l['text'].split()),l
