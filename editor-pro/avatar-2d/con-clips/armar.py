import json,os,subprocess,array,math
V=59.39; W=json.load(open('v2/boca.json'))['palabras']; B=json.load(open('v2/boca.json'))['bocas']; Z=json.load(open('zooms.json'))
TX="En 2027 vas a poder hacer una película entera solo, desde tu pieza En 2023 la IA no podía ni mostrar a Will Smith comiendo fideos Este año, un coreano hizo una película casi solo en dos meses y la pasaron en el cine Vas a hablarle a tu computadora y va a trabajar ella Le decís: buscame los tres vuelos más baratos y pasáselos a mi hermano Y ves cómo el mouse se mueve solo Esto salió hace dos semanas Vas a poder inventar tu propio videojuego sin saber programar Una carrera por tu barrio con tu perro de copiloto Lo escribís y lo jugás con tus amigos Y ahora la que no sé si me gusta El jefe de inteligencia artificial de Microsoft dice que en 2027 o como mucho en 2028 la IA va a hacer mejor que nosotros casi todo lo que hacemos en una computadora Así que decime: si en 2027 le pudieras pedir una sola cosa qué le pedís? Seguime para más información como esta que te voy mostrando todo lo que se viene".split()
assert len(TX)==len(W),(len(TX),len(W))
s=lambda i:W[i][1]; e=lambda i:W[i][2]; r=lambda x:round(max(0,x),3)
# grupos: primera palabra, palabra clave, fin
G=[(0,1,2),(2,7,9),(9,11,13),(13,14,15),(15,17,19),(19,22,24),(24,25,26),(26,28,30),(30,32,33),(33,34,35),(35,36,38),(38,40,41),(41,42,44),(44,46,47),(47,49,50),(50,53,55),
(68,71,73),(73,75,76),(76,79,81),(81,84,85),(85,87,88),(88,90,91),(91,92,93),(93,95,96),(96,97,99),(99,100,101),(101,102,103),(103,105,106),(106,107,109),
(118,121,123),(123,124,125),(125,127,129),(129,132,134),(134,139,140),(140,141,142),(142,142,144),(144,146,147),(147,149,150),(150,152,153),(153,155,156),(156,158,159),(159,159,162),(162,163,165),(165,165,166),(166,168,169),(169,170,171),(171,174,175),(175,178,180)]
SUB=[]
for n,(a,k,z) in enumerate(G):
    fin=e(z-1)+.25; 
    if n+1<len(G) and G[n+1][0]==z: fin=min(fin+.3,s(G[n+1][0])-.03)
    SUB.append([0 if n==0 else r(s(a)-.03),r(fin),[[TX[i],-1 if n==0 else r(s(i)-.03)] for i in range(a,k)],' '.join(TX[k:z]).rstrip(',:'),r(s(k)-.03) if n else 0.0])
SUB[-1][1]=V; SUB=SUB[2:]   # las dos primeras frases van en grande en el gancho
RZ=json.load(open('rafaga.json')); FG=3.4
H=dict(fin=FG,vas=r(s(2)-.03),p2=[[TX[i],r(s(i)-.03)] for i in range(2,7)],peli=r(s(7)),ent=r(s(8)),brazo=[[0,0],[s(7)-.05,1]])
a=array.array('h',subprocess.run(['ffmpeg','-v','error','-i','voz.wav','-ac','1','-ar','6000','-f','s16le','-'],capture_output=True).stdout)
VOL=[round(max(0,min(1,(10*math.log10(sum(x*x for x in a[i:i+200])/200/32768**2+1e-9)+42)/28)),2) for i in range(0,len(a)-199,200)]
OPEN=r(s(25)-.03)
TX2=TX[:]; TX2[57]='Buscame'
T=dict(abre=OPEN,ws=5.25,wsf=10.9,ped0=18.95,ped=[[TX2[i],r(s(i)-.03),r(e(i))] for i in range(57,68)],vuelos=r(s(59)),pasa=r(s(64)),herm=r(s(67)),ped1=23.15,salio=r(s(77)),salf=27.35,juego=27.35,negro=36.25,ng=[[TX[i],r(s(i)-.03)] for i in range(109,118)],ms=38.7,msf=49.45,caja=49.45,si27=r(s(155)-.03),sola=r(s(159)-.03),que=r(s(162)-.03),sig=r(s(165)-.05),info=r(s(168)-.05),viene=r(s(175)),fin=V)
cort=[z[0] for z in Z]
GU=[27.35+x for x in (1.10,2.0,2.93,4.6,5.40,6.23,7.87)]; HU=[27.35+x for x in (1.1,1.2,1.3,2,2.13,2.23,2.93,3.03,3.17,4.6,4.7,4.8,5.4,5.5,5.6,6.23,6.37,6.47,7.87,7.97,8.07,8.67,8.77)]
my=[[0,1]]; mira=[3.4,OPEN,10.9,14.55,17.72,20.3,23.15,25.85,27.35,31.95,38.7,51.0,55.9]
for m in mira: my+=[[m+.06,-8],[m+.75,1]]
mx=[[0,-1],[5.4,-2],[OPEN+.1,4],[OPEN+.8,-1],[20.4,5],[21.2,-2],[31.9,4],[32.8,-2],[36.3,0],[51.1,-4],[51.8,0]]
inc=[[0,-2]]; sg=1
inc+=[[.9,2.4],[1.5,-2],[2.2,2.6],[2.66,-2.6]]
for x in SUB:
    if 36<x[4]<38.8: continue
    inc.append([x[4]-.05,2.6*sg if x[4]<38 or x[4]>49 else 1.3*sg]); sg=-sg
inc+=[[t,2.4*(1 if i%2 else -1)] for i,t in enumerate([19.8,20.6,21.1,21.8,22.45])]+[[36.3,0,.4]]; inc.sort()
ceja=[[0,.9],[1.4,.4],[5.3,-.5],[OPEN,1.3],[10,.4],[14.55,.9],[15.9,.3],[18.95,.8],[19.7,.2],[23.2,.9],[24.2,.3],[25.85,1.1],[26.6,.4],[27.4,.9],[28.6,.3],[29.95,.9],[30.7,.3],[32.7,1.2],[33.6,.4],[35.0,1],[36.2,-.6],[41.6,.5],[42.8,-.2],[43.7,.5],[44.7,-.3],[46.95,.6],[47.8,-.2],[49.7,.5],[52.8,1],[53.8,1.2],[54.8,.7],[56.4,.3],[57.9,.9]]
cd=[list(x) for x in ceja]; 
for x in cd:
    if x[0] in (5.3,53.8): x[1]=1.3 if x[0]==5.3 else .3
brazo=[[0,1],[4.0,0],[OPEN-.05,1],[10.2,0],[25.8,1],[26.9,0],[33.95,1],[35.9,0],[42.9,1],[44.6,0],[52.8,1],[53.9,0],[54.8,1]]
AV=dict(guino=58.93,rie=[[4.87,5.35],[9.7,10.12],[15.75,16.12],[24.98,25.4],[29.53,29.63],[30.74,31.1],[33.64,33.98],[36.07,36.2],[54.68,54.83],[58.86,99]],ceja=ceja,cejaD=cd,mx=mx,my=my,inc=inc,brazo=brazo,ojos=[[0,1.12],[1.5,1],[5.3,.85],[OPEN,1.15],[10,1],[25.8,1.12],[26.7,1],[32.7,1.12],[33.7,1],[36.3,.88],[46.9,1.05],[47.8,.9],[49.6,1],[54.8,1.08],[56,1]],
 parp=[3.95,6.45,9.95,13.25,16.05,19.6,22.9,26.65,29.55,32.42,36.35,38.45,41.5,44.8,47.75,50.5,53.8,56.9])
PA=[[0,0,472,1080],[3.4,.6,440,960],[5.25,.25,472,1080],[10.9,.25,455,1000],[16.05,.25,472,1080],[25.85,.3,440,940],[27.35,.3,472,1080],[36.25,.9,415,800],[38.7,.4,455,1000],[44.92,3.5,430,880],[49.45,.3,472,1080],[52.8,.4,445,950],[54.8,.3,472,1080]]
h=open('plantilla.html').read()
for k,v in dict(V=V,BOCAS=B[:int(V*30)+3],SUB=SUB,T=T,AV=AV,PA=PA,Z=Z,VOL=VOL,RZ=RZ,H=H).items(): h=h.replace('@@%s@@'%k,json.dumps(v,ensure_ascii=False))
assert '@@' not in h; open('public/index.html','w').write(h)
CL='clic/clic-de-rat-n-apple-1.wav'; TE='teclado/teclado-apple-escritura-1.wav'; WH='whoosh/whoosh-cl-sico-1.wav'; SW='swish/whoosh-de-vara-de-bamb-1.wav'; FX='../../proyectos/2027/fx/'; NE=(36.2,38.6)
E=[[x[4],CL,.55 if not 38.6<x[4]<49.4 else .35] for x in SUB]
E+=[[c-.08,SW,.28] for c in cort[3:] if c not in(36.25,27.35,5.25,38.7)]+[[c-.12,WH,.34] for c in (5.25,27.35,38.7)]
E+=[[.02,'golpe',.7],[4.0,'golpe',.5],[OPEN-.02,'golpe',.8],[OPEN-.12,WH,.3],[OPEN+.3,'campana',.28],[10.9,'golpe',.5],[14.55,'golpe',.5],[T['salio']+.08,'golpe',.85],[T['salio']+.1,CL,.5]]
E+=[[T['ped'][0][1],TE,.32],[T['ped'][5][1],TE,.3],[T['pasa'],TE,.3]]+[[T['vuelos']+i*.13,'burbuja',.34] for i in range(3)]+[[T['herm']-.1,SW,.36],[T['herm']+.2,'campana',.3]]
E+=[[27.35,FX+'motor.wav',.09]]+[[x,FX+'guau.wav',.2 if x<34 else .3] for x in GU]+[[x,'campana',.09] for x in HU]
E+=[[35.25,'campana',.35],[36.25,'golpe',.95],[41.6,'golpe',.4],[43.7,'golpe',.4],[46.96,'golpe',.6],[T['si27'],'burbuja',.3],[T['sola'],TE,.25],[T['que'],'golpe',.4],[T['sig']+.02,'golpe',.85],[T['sig']+.36,CL,.8],[T['sig']+.4,'campana',.4],[AV['guino'],'campana',.35]]+[[T['info']+i*.12,'burbuja',.32] for i in range(3)]
E=[[x,n,(v*.4 if 'guau' in n and 30<x<30.6 else v)] for x,n,v in E if not(29.3<x<30.2 and n in('campana',SW))]
E+=[[x,CL,.3] for x in RZ[1:]]+[[x,SW,.2] for x in RZ[1::2]]+[[H['vas'],'golpe',.5],[H['peli'],'golpe',.7],[H['ent'],'golpe',.8],[FG-.02,'subida',.4],[FG,'golpe',.95],[FG-.1,WH,.4]]
E=sorted([r(x),n,v] for x,n,v in E)
json.dump(dict(biblioteca='~/Documents/Editor-Pro/sonidos/biblioteca',musica='musica/musica-lofi-hiphop.wav',desde=0,voz='anull',vol_musica=.55,sube_en=58.88,fundido=.5,callar=[[29.55,30.8,.55],[36.2,38.45,0],[38.7,49.3,.6]],efectos=E),open('plan.json','w'),ensure_ascii=False,indent=0)
print(len(E),'efectos'); print([(x[0],x[1],x[3]) for x in SUB])
