import json,os,shutil,sys
V=float(sys.argv[1]) if len(sys.argv)>1 else 9.4
D=json.load(open('v2/boca.json')); W=D['palabras']; TX="Nunca te va a servir la inteligencia artificial si le pedís así Mal Haceme un posteo para mi negocio Te devuelve algo que podría ser de cualquiera Mejor Haceme un posteo para mi ferretería para gente que está arreglando su casa Ya sabe quién sos y a quién le hablás Bien Antes de escribir haceme las preguntas que necesites Ahora trabaja con tus datos no con lo que se imagina Pero el que más uso yo es este y casi nadie lo hace Perfecto Ahora decime qué está flojo de lo que escribiste y arreglalo Porque la inteligencia artificial tiende a darte la razón Si no le pedís que critique te aplaude Comentá PEDIR y te mando los cuatro para copiar y pegar".split()
W[49][0]='hablás'
assert len(W)==len(TX) and [w[0] for w in W[:len(TX)]]==[x.lower() for x in TX],[w[0] for w in W[:len(TX)]]
s=lambda i:W[i][1]
g=lambda a,b:[[TX[i],round(max(0,s(i)-.03),3)] for i in range(a,b)]
def sub(a,k,z,c,txt=None): return [max(0,round(s(a)-.04,3)),None,g(a,k),txt or ' '.join(TX[k:z]),round(max(0,s(k)-.03),3),c,z]
S=[sub(0,4,5,''),sub(5,6,8,'x','inteligencia artificial'),sub(8,11,12,''),sub(12,12,13,'r'),sub(13,14,16,''),sub(16,18,19,'x'),sub(19,20,22,''),sub(22,26,27,'x'),sub(27,27,28,''),sub(28,29,31,''),sub(31,33,34,'x'),sub(34,38,41,'x'),sub(41,43,45,''),sub(45,47,50,'x'),
 sub(51,53,54,''),sub(54,56,57,'x'),sub(57,58,59,''),sub(59,60,61,''),sub(61,62,64,'x'),sub(64,69,70,''),sub(70,74,76,''),sub(76,77,78,'x'),sub(78,79,83,''),
 sub(84,88,89,'x'),sub(89,92,93,''),sub(93,94,95,'x'),sub(95,97,99,''),sub(99,102,104,'x'),sub(104,109,110,''),sub(110,111,112,'x'),sub(114,117,119,''),sub(119,120,123,'x')]
S[0][2]=[[w,-1 if i==0 else t] for i,(w,t) in enumerate(S[0][2])]
for i in range(len(S)): S[i][1]=round(min(S[i+1][0] if i+1<len(S) else V,W[S[i][6]-1][2]+.25),2)
S[-1][1]=V
T=dict(nunca=0,ia=s(6),asi=s(11),mal=s(12),ped=[[TX[i],W[i][1],W[i][2]] for i in range(13,19)],te=s(19),dev=s(20),chs=[s(23),s(24),s(26)],mejor=s(27),fr=[s(i) for i in range(12)],gol=[s(4),s(6),s(7),s(11)])
T={k:([round(x,3) for x in v] if k in('chs','gol','fr') else v if k=='ped' else round(v,3)) for k,v in T.items()}
T.update(bien=s(50),pero=s(70),este=s(77),casi=s(79),perf=s(83),razon=s(103),aplaude=s(111),fin=s(112),pedir=s(113),mando=s(117),guino=39.56)
AV=dict(guino=39.56,rie=[[16.3,16.82],[19.5,19.84],[27.12,27.62],[37.5,37.68],[39.44,99]],ceja=[[0,-1],[3.25,.1],[T['te']+.1,.1],[T['mejor']-.05,.7],[9.4,.1],[s(41),.7],[s(45),.2],[s(50),.8],[s(51),.2],[s(64),-.35],[s(70),1.1],[s(83),1.6],[27.2,.6],[s(84),.2],[s(88),-.6],[s(94),.7],[s(95),.2],[s(99),-.2],[s(104),.3],[s(110),.2],[s(112),.8],[s(114),.3],[39.5,.9]],cejaD=[[0,-1],[3.25,.1],[T['te']+.1,1.3],[T['mejor']-.05,.7],[9.4,.1],[s(41),.7],[s(45),.2],[s(50),.8],[s(51),.2],[s(64),-.35],[s(70),1.1],[s(83),1.6],[27.2,.6],[s(84),.2],[s(88),-.6],[s(94),.7],[s(95),.2],[s(99),1.2],[s(104),.3],[s(110),1.2],[s(112),.8],[s(114),.3],[39.5,.2]],
 mx=[[0,-2],[.12,7],[.36,-7],[.58,0],[3.7,-1],[T['te']+.15,6],[7.75,-2],[s(33),4],[s(34),-2],[s(99),7],[s(104),-2],[s(110),6],[s(112),-2]],my=[[0,1],[4.2,-3],[5.4,1],[T['te']+.15,-8],[7.75,1],[s(28)+.1,-5],[s(34),1],[13.05,-6],[s(41),1],[s(51)+.1,-5],[s(56),1],[s(59),-5],[s(62),1],[s(84)+.1,-5],[s(88),1],[s(94)+.1,-6],[s(95),1],[s(110),-7],[s(112),1]],
 inc=[[0,-2.5],[T['ia'],2.5],[T['asi']-.1,-3.5],[T['mal']-.05,1],[4.75,-1.5],[5.35,1.5],[T['te']+.1,3.6,.35],[7.75,-1.5],[T['mejor']-.05,-3],[s(28),1],[s(33),-2.5],[s(38),2.5],[13.1,0],[s(43),3.5,.12],[s(44)+.12,-1,.14],[s(47),3.5,.12],[s(48)+.1,0,.14],[s(50),-2.5],[s(54),2],[s(56),-1.5],[s(60),2.5],[s(62)+.1,-2],[s(66),3],[s(69),-1],[s(72),-3.5],[s(77),2],[s(79),-3],[s(82),1],[s(83),0,.1],[s(84),2],[s(88),-3],[s(92),1.5],[s(94),-2.5],[s(97),2],[s(99),4.5,.35],[s(103),2],[s(106),-2],[s(109),2.5],[s(110),4.5],[s(112),-2.5],[s(113),2.5],[s(117),-2],[s(120),2.5],[39.5,-3]],
 brazo=[[0,0],[T['gol'][2]-.02,1],[T['mal']-.02,0],[T['mejor']-.12,1],[9.5,0],[s(41)-.05,1],[15.45,0],[s(83)-.05,1],[27.5,0],[s(112)-.05,1]],ojos=[[0,1],[T['mejor'],1.12],[9.3,1],[s(50),1.1],[16.6,1],[s(70),.86],[s(83)-.04,1.2],[27.3,1],[s(99),.78],[s(104),1],[s(110),.72],[s(112),1.08],[37.6,1]],parp=[4.12,5.9,8.42,11.3,13.15,15.7,18.22,20.95,24.65,28.05,30.85,33.95,36.25,38.1])
m=T['mal']; g4=T['gol']
# [segundo, duracion, y, alto, centro x, centro y, ancho visible]: franja de ojos -> se abre a golpes -> pantalla llena -> pantalla partida
PA=[[0,0,500,270,545,420,370],[g4[0],.3,330,680,545,474,470],[g4[1],.3,170,960,545,440,560],[g4[2],.34,0,1920,541,540,607],[g4[3],.3,0,1920,532,563,500],[m-.04,.36,1056,864,540,562,1080],[s(70)-.05,.6,1056,864,543,462,740],[s(83)-.05,.3,1056,864,540,562,1080],[s(99),1.2,1056,864,541,540,980],[s(112)-.06,.3,1056,864,540,562,1080]]
R=[s(43),'c']; Q=[s(47),'c']; G=[s(26),'r']; K1=[W[33][2],'c']; K2=[W[40][2],'c']
def dice(x):   # texto con marcas {..}: lista de [palabra, marca]
    r=[]; m=None
    for w in x[0].split():
        if w[0]=='{': m=x[1+x[0][:x[0].index(w)].count('{')]; w=w[1:]
        fin='}' in w; r.append([w.replace('}',''),m]); m=None if fin else m
    return r
CH=[dict(ini=0,pide=[[TX[i],W[i][1],W[i][2],None] for i in range(13,19)],manda=round(W[18][2]+.06,3),resp=[round(s(19)+.1,3),7.6],neg=1,
  dice=[dice(['Claro! Acá va tu posteo:']),dice(['En {nuestro negocio} tenemos {lo que estás buscando} ✨',G,G]),dice(['Calidad, buen precio y {la mejor atención.} Te esperamos! 🙌',G])]),
 dict(ini=round(s(27)+.05,3),pide=[[TX[i]+(',' if i==33 else ''),W[i][1],W[i][2],K1 if i==33 else K2 if i>=38 else None] for i in range(28,41)],manda=round(W[40][2]+.05,3),resp=[round(s(41)-.05,3),14.55],neg=0,
  dice=[dice(['{Se te rompió la canilla} un domingo? 🔧',Q]),dice(['{En la ferretería} te armamos el kit y te explicamos cómo {cambiarla vos mismo.} Traé una foto y salís con todo.',R,Q])])]
DA=[s(63),'c']; FL=[s(88),'r']; co={53:',',92:','}
P3=[[TX[i]+co.get(i,''),W[i][1],W[i][2],None] for i in range(51,59)]
P4=[[TX[i]+co.get(i,''),W[i][1],W[i][2],None] for i in range(84,93)]+[['y',29.86,29.90,None],['arreglalo.',29.90,30.10,None]]
CH+=[dict(ini=round(s(50)+.05,3),pide=P3,manda=round(W[58][2]+.03,3),resp=[round(s(59)-.12,3),20.5],neg=9,scroll=[[s(62),104]],
  dice=[dice(['1. Qué es lo que más vendés?']),dice(['2. Qué días abrís?']),dice(['3. Por qué te eligen a vos?'])],mas=dict(t=round(s(62),3),dice=dice(['{Canillas.} {Abrimos los domingos.} Y {te enseñamos a colocarlas.}',DA,DA,DA]))),
 dict(ini=round(s(70)-.02,3),tapado=round(s(83)-.02,3),pide=P4,manda=30.14,resp=[30.32,31.1],neg=1,foto=30.72,scroll=[[30.14,300],[30.32,196]],
  previo=[dice(['Se te rompió la canilla un domingo? 🔧']),dice(['En la ferretería te armamos el kit y te explicamos cómo cambiarla vos mismo. Traé una foto y {salís con todo.}',FL])],
  dice=[[['Flojo:',None],['<s>“salís con todo”</s>',None],['no dice nada.',None]],dice(['Canilla rota? Hoy domingo estamos abiertos 🔧']),dice(['Traé una foto y te llevás el repuesto justo.'])]),
 dict(ini=32.5,pide=[['Te gusta cómo quedó?',32.52,32.74,None]],manda=32.78,resp=[33.02,33.85],neg=0,dice=[dice(['Me encanta! Quedó perfecto 👏']),dice(['Tenés toda la razón, no le cambiaría nada.'])])]
CLK=[x[4] for x in S]; S=S[4:8]+S[9:]   # el gancho y MAL ya estan en grande: sin subtitulo repetido
shutil.copy(os.path.expanduser('~/Documents/Editor-Pro/avatar/plano.js'),'public/plano.js')
h=open('v2/plantilla.html').read()
for k,v in dict(V=V,BOCAS=D['bocas'][:int(V*30)+2],SUB=S,PA=PA,CH=CH,T=T,AV=AV).items(): h=h.replace('@@%s@@'%k,json.dumps(v,ensure_ascii=False))
open('public/index.html','w').write(h)
B=os.path.expanduser('~/Documents/Editor-Pro/sonidos/biblioteca/'); ls=lambda c:sorted(x for x in os.listdir(B+c) if x.endswith(('.wav','.mp3')))
CL='clic/clic-de-rat-n-apple-1.wav'; TE='teclado/'+ls('teclado')[0]; WH='whoosh/whoosh-cl-sico-1.wav'; SW='swish/whoosh-de-vara-de-bamb-1.wav'
e=[[x,CL,.6] for x in CLK]+[[x,'golpe',v] for x,v in zip(T['gol'],(.55,.65,.8,.9))]+[[T['gol'][2],WH,.3],[T['mal']-.12,WH,.36],[T['mal']+.4,SW,.3],[T['mal']+.66,CL,.5],[.12,SW,.2],[.36,SW,.2],[T['ped'][0][1],TE,.3],[W[28][1],TE,.3],[s(34),TE,.3]]+[[c['manda'],SW,.34] for c in CH]+[[c['manda']-.02,CL,.5] for c in CH]+[[c['resp'][0],'burbuja',.35] for c in CH]+[[x,TE,.3] for x in (s(51),s(54),s(84),s(88))]+[[CH[2]['mas']['t'],'burbuja',.4],[CH[3]['foto'],'campana',.36],[CH[3]['foto'],SW,.3]]
e+=[[T['bien']-.45,'subida',.3],[T['bien'],SW,.34],[T['bien']+.02,'golpe',.6],[T['bien']+.36,SW,.28],[T['bien']+.6,'campana',.3]]
e+=[[T['pero'],WH,.32],[T['pero']+.05,'golpe',.55],[T['este'],'golpe',.4],[T['casi'],'golpe',.4],[T['perf']-.06,'subida',.5],[T['perf']+.02,'golpe',.85],[T['perf']+.62,SW,.3],[T['perf']+.84,'campana',.42]]
e+=[[T['razon']+.1+i*.3,'burbuja',.3] for i in range(7)]+[[T['aplaude']+i*.07,'burbuja',.34] for i in range(8)]+[[T['fin']-.12,WH,.36],[T['pedir']+.04,'golpe',.85],[T['pedir']+.04,CL,.6],[T['mando'],SW,.32]]+[[T['mando']+.1+i*.11,'burbuja',.3] for i in range(4)]+[[T['guino'],'campana',.4]]
e+=[[T['mejor']-.45,'subida',.3],[T['mejor'],SW,.34],[T['mejor']+.02,'golpe',.6],[T['mejor']+.36,SW,.28],[T['mejor']+.6,'campana',.3]]
e=[[round(max(0,a),3),b,c] for a,b,c in e]; e.sort()
PB=dict(musica='musica/musica-lofi-hiphop.wav',vol_musica=.55)   # ver ../MUSICA.md
json.dump(dict(biblioteca='~/Documents/Editor-Pro/sonidos/biblioteca',musica=PB['musica'],desde=PB.get('desde',0),voz='anull',vol_musica=PB['vol_musica'],sube_en=39.45,fundido=.6,callar=[[T['pero'],T['perf']-.1,.25]],efectos=e),open('plan.json','w'),ensure_ascii=False,indent=0)
print(TE,len(e),'efectos'); print([(x[0],x[1],x[3]) for x in S])
