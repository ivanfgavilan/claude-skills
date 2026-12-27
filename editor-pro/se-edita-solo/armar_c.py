import json,re
src=open('armar.py').read()
for a,b in(("V=10.9;","V=34.9667;"),("'boca.json'","'bocac.json'"),("sub(37,39,41,'',V)","sub(37,39,41,'',10.9)"),("'public/index.html'","'c/base.html'"),("'plan.json'","'c/plan0.json'"),("open('plantilla.html').read()","open('plantilla.html').read().replace('V-T.lleno-.32','10.9-T.lleno-.32')")): assert a in src,a; src=src.replace(a,b)
EXTRA='''
E=lambda *a,**k:SUB.append(sub(*a))
N.update({128:'EDITOR',139:'Claude'})
E(41,44,47,'',12.06)
A0=len(SUB); E(47,52,54,'',s(54)); E(54,57,59,'x',s(59)); E(59,61,62,'x',s(62)); E(62,63,66,'x',15.85)
A1=len(SUB); E(67,69,71,'x',s(71)); E(71,72,75,'',s(75)); E(75,78,81,'x',s(81)); E(81,83,88,'x',20.42)
E(89,91,93,'x',s(93)); E(93,94,95,'',s(95)); E(95,97,99,'',s(99)); E(99,101,102,'x',24.14)
E(103,107,110,'',s(110)); E(110,110,111,'x',s(111)); E(111,113,117,'',s(117)); E(117,118,119,'x',27.93); E(119,122,123,'',s(123)); E(123,125,127,'x',29.12)
E(129,132,134,'x',s(134)); E(134,137,138,'',s(138)); E(138,140,142,'x',s(142)); E(142,145,148,'x',V)
PE+=[dict(x='editalo como este',a=23.3,z=23.72,e=23.9,ok=1),dict(x='más rápido',a=27.3,z=27.7,e=27.88,ok=1),dict(x='EDITOR',a=29.72,z=29.98,e=30.2,ok=0)]
Z=dict(d=10.9,ref=12.03,gustan=s(58),como=s(59),edit=s(61),aprende=s(63),ellos=s(64),uno=15.8667,graba=16.42,err=s(72),lleno=s(78),solo=s(81),dos=20.4333,video=21.04,tamb=s(96),agre=s(98),baja=23.2,env2=23.9,tres=24.1667,edi=s(105),rv=s(110),cam=s(118),rapido=27.9333,com=29.1333,edw=s(128),yte=30.3,guia=s(133),fin=34.2)
'''
src=src.replace("cl=[];import random",EXTRA+"cl=[];import random",1)
exec(src)
H=dict(video=.55,edito=.86,ia=1.36,yo=1.78,hable=2.32,sale=2.7)
h=open('c/base.html').read()
h=h.replace(' <div id="box">',open('gancho.html').read()+open('final.html').read()+' <div id="box">',1)
h=h.replace('@@TIRA@@',''.join(f'<div class="t" style="left:{28+i*130}px"><img src="t{i}.jpg"></div>' for i in range(7)))
random.seed(2); h=h.replace('@@LINEAS@@',''.join(f'<div class="ln" style="top:{random.randint(270,800)}px;left:0;width:{random.randint(180,420)}px"></div>' for i in range(9)))
h=h.replace('// caja de chat',open('gancho.js').read().replace('@@H@@',json.dumps(H))+open('final.js').read().replace('@@Z@@',json.dumps(Z)).replace('@@ON@@',open('c/onda.json').read())+'// caja de chat',1)
# capa del texto que va detras de la persona + silueta con la misma camara
SIL=''.join(f'<video id="z{i}v" class="g" src="s{i}.webm" muted playsinline data-has-audio="false" data-start="{a:.4f}" data-duration="{n/30:.4f}" data-track-index="{10+i}"></video>' for i,a,n in((1,476/30,19),(2,613/30,17),(3,725/30,19),(4,874/30,59)))
h=h.replace('<div class="som"></div>','<div class="som" style="left:-40px;width:1160px"></div><div id="num"></div><div id="gde"><p>Comentá</p><b>EDITOR</b></div><div class="cam" id="c2b">'+SIL+'</div><div id="osc"></div>',1)
h=h.replace('<div id="ed"><div id="k2">','<div id="ed"><div id="kick2" style="position:absolute;inset:0"><div id="k2">',1).replace('<div id="s2" style="position:absolute;inset:0;transform-origin:540px 850px"></div></div>','<div id="s2" style="position:absolute;inset:0;transform-origin:540px 850px"></div></div></div>',1)
h=h.replace('Pedile a Claude…</span>`','${t>29.1&&t<30.35?"Agregá un comentario…":"Pedile a Claude…"}</span>`')
for v in('v0','v1','v3'): h=re.sub(r'(id="%s".*?data-duration=")[\d.]+'%v,r'\g<1>9',h,1)
# subtitulos de la referencia: arriba y por encima de los cuadros
h=h.replace("$(a<T.hit?\"#s1\":\"#s2\").appendChild(s);","if(n>=%d&&n<%d){s.classList.add('alto');$('#stage').appendChild(s);}else $(a<T.hit?\"#s1\":\"#s2\").appendChild(s);"%(A0,A1),1)
import os,shutil
for n in('fonts','vendor'):
    if not os.path.exists('pc/'+n): shutil.copytree('public/'+n,'pc/'+n)
for n in('tcolor.mp4','persona.webm'): shutil.copy('public/'+n,'pc/'+n)
open('pc/index.html','w').write(h)
P=json.load(open('c/plan0.json')); P['callar']=[[2.72,HIT-.18,0],[11.05,15.8,.4]]; P['sube_en']=34.7; P['fundido']=.5
e=[x for x in P['efectos'] if x[0]!=3.05 and x[0]<10.9]
e+=[[0,'golpe',.5],[H['video'],CL,.55],[H['edito'],WH,.3],[H['edito'],CL,.6],[H['ia'],'golpe',.85],[H['ia'],CL,.6],[H['yo'],SW,.3],[H['yo'],CL,.55],[H['hable'],'golpe',.5],[H['hable'],CL,.6],[H['sale'],WH,.45],[3.05,SW,.25]]
e+=[[x[4],CL,.55] for x in SUB if x[0]>10.9 and x[5]=='x']+[[p['a'],TE,.34] for p in PE if p['a']>10.9]+[[p['e'],CL,.75] for p in PE if p['a']>10.9]+[[p['e']+.05,'burbuja',.28] for p in PE if p['a']>10.9]
e+=[[Z['ref'],WH,.4],[Z['edit']+.4,'subida',.45],[Z['edit']+.46,'golpe',.5]]
for k in('uno','dos','tres'): e+=[[Z[k],'golpe',.95],[Z[k]+.42,SW,.3]]
e+=[[Z['graba'],'burbuja',.3],[Z['err'],'teclado/teclado-apple-escritura-2.wav',.3],[Z['solo'],WH,.4],[Z['solo']+.62,'golpe',.5],[Z['video'],SW,.4],[Z['tamb'],'burbuja',.25],[Z['agre'],SW,.4],[Z['baja'],WH,.3],[Z['edi'],'burbuja',.3],[Z['cam'],CL,.4],[Z['rapido'],WH,.5],[Z['rapido'],'golpe',.6],[Z['com'],WH,.3],[Z['edw'],'golpe',1],[Z['yte'],SW,.3],[Z['guia'],'campana',.55]]+[[Z['guia']+.4+i*.5,CL,.35] for i in range(3)]
P['efectos']=sorted([round(a,3),b,c] for a,b,c in e); json.dump(P,open('plan_c.json','w'),ensure_ascii=False,indent=0)
print(len(SUB),Z)
