import json,re,shutil,os
exec(open('armar.py').read().replace("'public/index.html'","'public/index.html'"))
H=dict(video=.55,edito=.86,ia=1.36,yo=1.78,hable=2.32,sale=2.7)
h=open('public/index.html').read()
h=h.replace(' <div id="box">',open('gancho.html').read()+' <div id="box">',1)
h=h.replace('// caja de chat',open('gancho.js').read().replace('@@H@@',json.dumps(H))+'// caja de chat',1)
os.makedirs('pb',exist_ok=True)
for n in('crudo.mp4','cerca.mp4','color.mp4','tcolor.mp4','persona.webm'):
    os.path.lexists('pb/'+n) and os.unlink('pb/'+n); (os.symlink if n in('fonts','vendor') else os.link)(os.path.abspath('public/'+n),'pb/'+n)
open('pb/index.html','w').write(h)
P=json.load(open('plan.json')); P['callar']=[[2.72,HIT-.18,0]]
P['efectos']=sorted([x for x in P['efectos'] if x[0]!=3.05]+[[0,'golpe',.5],[H['video'],CL,.55],[H['edito'],WH,.3],[H['edito'],CL,.6],[H['ia'],'golpe',.85],[H['ia'],CL,.6],[H['yo'],SW,.3],[H['yo'],CL,.55],[H['hable'],'golpe',.5],[H['hable'],CL,.6],[H['sale'],WH,.45],[3.05,SW,.25]])
json.dump(P,open('plan_b.json','w'),ensure_ascii=False,indent=0)
