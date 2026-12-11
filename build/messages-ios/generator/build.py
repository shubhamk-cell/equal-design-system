import os, re, json, subprocess, sys
HERE='/private/tmp/claude-501/s/025184336913/scratchpad/dsys'
exec(open(HERE+'/core.py').read()); exec(open(HERE+'/a.py').read()); exec(open(HERE+'/b.py').read()); exec(open(HERE+'/c.py').read())
T=HERE+'/test'; os.makedirs(T,exist_ok=True)
t=json.load(open(HERE+'/project/tokens.json'))
L=[];K=[]
for c in t['color']['tokens']:
    L.append(f"--{c['name']}: {c['value']['light']};"); K.append(f"--{c['name']}: {c['value']['dark']};")
for x in t['shadow']['tokens']: L.append(f"--{x['name']}: {x['value'] if isinstance(x['value'],str) else x['value']['light']};")
R=[]
for fam in ('spacing','radius','stroke','size','opacity','ratio'):
    for x in t[fam]['tokens']: R.append(f"--{x['name']}: {x['value']};")
R.append('--font-sans: '+t['type']['families']['sans']+';')
css=':root,[data-theme="light"]{'+''.join(L)+'}\n[data-theme="dark"]{'+''.join(K)+'}\n:root{'+''.join(R)+'}\n'
open(T+'/tokens.css','w').write(css)
have=set(re.findall(r'(--[a-z0-9-]+):',css))
B="/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
W=int(sys.argv[1]) if len(sys.argv)>1 else 900
heights={}
for name,c in C3.items():
    html=page(c['group'],400,c['css'],c['body'])
    miss=set(re.findall(r'var\((--[a-z0-9-]+)',html))-have
    if miss: print('MISSING',name,miss)
    test=html.replace('<html>','<html data-theme="light">').replace('<head>','<head><link rel="stylesheet" href="tokens.css">',1).replace('</body>','<script>document.documentElement.setAttribute("data-h",Math.ceil(document.querySelector(".themes").getBoundingClientRect().height))</script></body>')
    open(f'{T}/{name}.html','w').write(test)
    out=subprocess.run([B,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=4000',f'--window-size={W},800','--dump-dom',f'file://{T}/{name}.html'],capture_output=True,text=True).stdout
    m=re.search(r'data-h="(\d+)"',out); h=int(m.group(1)) if m else 600
    heights[name]=h
    d=f'{HERE}/project/components/{name}'; os.makedirs(d,exist_ok=True)
    open(d+'/preview.html','w').write(page(c['group'],min(h+8,4000),c['css'],c['body']))
    open(d+'/README.md','w').write(c['readme'])
print(heights)
json.dump(heights,open(T+'/heights.json','w'))
