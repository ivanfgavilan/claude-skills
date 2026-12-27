import json
V=10.9; W=json.load(open('boca.json'))['palabras']; s=lambda i:round(max(0,W[i][1]-.03),3); f=lambda i:W[i][2]
N={5:'IA',36:'Claude',27:'Y'}; tx=lambda a,b:' '.join(N.get(i,W[i][0]) for i in range(a,b))
def sub(a,k,z,c,b,zz=1): return [s(a),b,[[N.get(i,W[i][0]),s(i)] for i in range(a,k)],tx(k,z),s(k),c,zz]
HIT=7.17
SUB=[sub(13,15,16,'x',s(16)),sub(16,19,20,'',s(20)),sub(20,26,27,'x',HIT),sub(27,30,32,'',s(32)),sub(32,35,37,'x',s(37)),sub(37,39,41,'',V)]
SUB[2][2]=[[a,t] for a,t in SUB[2][2]]
PE=[dict(x='poneme subtítulos',a=3.5,z=4.3,e=4.52,ok=1),dict(x='acercá la cámara',a=4.66,z=5.12,e=5.28,ok=1),dict(x='ponele música y sonidos',a=6.15,z=6.88,e=7.08,ok=1)]
T=dict(caja=3.05,zoom=5.34,hit=HIT,lleno=8.0,tl=8.14,tacha=8.42,cae=8.74,claude=s(36))
cl=[];import random;random.seed(4)
for y,cs,mn,mx in((60,['#2F6FED','#3B82F6'],90,210),(120,['#7A8494','#5B6472'],50,150),(180,['#2EA36B','#38B87C'],120,300),(240,['#C98A2B','#D9A441'],60,170)):
    x=14
    while x<900:
        w=random.randint(mn,mx); cl.append(f'<u style="left:{x}px;top:{y}px;width:{min(w,906-x)}px;background:{random.choice(cs)}"></u>'); x+=w+random.choice((4,4,18))
reg=''.join(f'<span style="left:{20+i*150}px">00:0{i}</span>' for i in range(6))
h=open('plantilla.html').read()
for k,v in dict(V=V,T=T,SUB=SUB,PE=PE).items(): h=h.replace('@@%s@@'%k,json.dumps(v,ensure_ascii=False))
open('public/index.html','w').write(h.replace('@@REG@@',reg).replace('@@CLI@@',''.join(cl)))
CL='clic/clic-de-rat-n-apple-1.wav'; TE='teclado/teclado-apple-escritura-1.wav'; WH='whoosh/whoosh-cl-sico-1.wav'; SW='swish/whoosh-de-vara-de-bamb-1.wav'
e=[[3.05,SW,.22]]+[[p['a'],TE,.34] for p in PE]+[[p['e'],CL,.75] for p in PE]+[[p['e']+.05,'burbuja',.28] for p in PE]
e+=[[s(13),SW,.2],[5.3,WH,.42],[5.46,'golpe',.75],[7.14,'subida',.4],[HIT,'golpe',1],[HIT,WH,.4],[8.0,SW,.36],[T['tl'],'burbuja',.3],[T['tacha'],SW,.4],[T['tacha']+.1,SW,.4],[T['cae'],WH,.36],[9.24,'golpe',.4]]
e+=[[x[4],CL,.62] for x in SUB if x[4]>HIT]
e=sorted([round(a,3),b,c] for a,b,c in e)
json.dump(dict(biblioteca='~/Documents/Editor-Pro/sonidos/biblioteca',musica='musica/musica-lofi-hiphop.wav',desde=round(15.5-HIT,2),voz='anull',vol_musica=.72,sube_en=V,fundido=.35,callar=[[0,HIT-.18,0]],efectos=e),open('plan.json','w'),ensure_ascii=False,indent=0)
print(SUB)
