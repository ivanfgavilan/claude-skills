import json
from subs import SUB,E,m
V=round(sum(e['n'] for e in E)/30,4); N={e['nom']:e['t'] for e in E if e['nom']}
IT=[('mesa','mesa'),('sillas','sillas'),('fruta','fruta'),('tragos','tragos'),('ensalada','ensalada'),('carne','carne'),('luz','luz…')]
TK='<path d="M14 40 L34 62 L78 8" fill="none" stroke="#5CE68C" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
XX='<path d="M10 12 L66 68 M66 12 L10 68" fill="none" stroke="#FF5257" stroke-width="13" stroke-linecap="round"/>'
lis=''.join(f'<p id="p{a}"><b></b><svg viewBox="0 0 84 80">{XX if a=="luz" else TK}</svg>{b}</p>' for a,b in IT)
B={'I':'','B':'B'}
quien=lambda s:'B' if s in(61.3,95.8,96.7,98.15,12.35,20.9,64.05,66.7,67.65,116.4,129.1,153.65,160.6,161.4,162.95,164.35,202.95) else ''
sub=[[a,b,x,quien(s)] for a,b,x,s,f in SUB]
for i,s in enumerate(sub[:-1]):
    if 0<sub[i+1][0]-s[1]<.45: s[1]=sub[i+1][0]
cut=[]; pv=None
for i,e in enumerate(E):
    b=round(e['t']+e['n']/30,4); sg=i and abs(E[i-1]['fin']-e['src'])<4.2 and E[i-1]['vel']>0
    pv=(1.09 if pv==1 else 1) if sg and e['vel']==1 else 1
    cut.append([e['t'],b,pv,pv+(.035 if e['vel']>0 else 0)])
S=[]
def st(a,b,h,r=0): S.append(dict(a=round(a,3),b=round(b,3),h=h,r=r))
tx=lambda t,x,y,z,c='#fff',w='':f'class="x br" style="left:{x}px;top:{y}px;font-size:{z}px;line-height:{int(z*1.05)}px;color:{c};white-space:nowrap;{w}">{t}</div>'
ce=lambda t,y,z,c='#fff':tx(t,0,y,z,c,'width:1080px;text-align:center;')
pa=lambda t,x,y,z:f'class="x pap" style="left:{x}px;top:{y}px;font-size:{z}px;line-height:{int(z*1.15)}px">{t}</div>'
im=lambda c,x,y,w:f'class="x" style="left:{x}px;top:{y}px"><img src="e/{c}.webp" style="width:{w}px"></div>'
st(N['coso'],N['coso']+.86,ce('nivel albañil',230,130),-3)
st(N['escalera'],N['escalera']+1.6,ce('para arriba!',230,140),-3); st(N['lapso']+.1,N['mesalista']-.05,ce('x3',250,170,'var(--am)'),-3)
st(N['sillas']+.1,N['bn']-.02,ce('dos sillas juntas?',230,120),-3); st(N['bn']+.05,N['bnfin']-.05,f'class="x" style="left:0;top:1360px;width:1080px;text-align:center;font-family:Dms;font-weight:400;font-size:170px;line-height:170px;text-shadow:0 8px 40px #000">mala idea</div>',0)
st(N['lavar']+.1,m(59.5),ce('mientras tanto…',220,130),-3); st(N['sillalista']-1.0,N['frutas']-.05,im('1f921',820,240,170),8)
for c,s,x in(('1f34c',79.85,60),('1f34e',80.3,262),('1f34a',82.0,464),('1f95d',85.35,666),('1f347',85.85,868)): st(m(s),m(87.6),im(c,x,200,152),(-6,5,-4,6,-5)[(x-60)//202])
st(m(94.1),N['cortar']-.02,ce('en pesos argentinos, la mitad',420,74),-3)
st(N['cortar']+2.9,N['quedo']-.05,ce('control de calidad',220,120),-3)
st(m(107.4),m(108.9),f'class="x" style="left:0;top:1440px;width:1080px;text-align:center;font-family:Dms;font-weight:400;font-size:190px;line-height:190px;text-shadow:0 6px 40px rgba(0,0,0,.6)">aesthetic</div>',0)
for x,y,w,d in((60,1420,120,.1),(890,1410,130,.2),(840,1600,90,.3),(150,1620,90,.36)): st(m(107.4)+d,m(108.9),im('2728',x,y,w),0)
st(m(121.85),m(126.5),pa('experta en tragos',90,200,84),-4); st(m(137.0),m(138.0),pa('experiencia: 0',90,200,96),-4); st(m(138.1),m(140.6),pa('experiencia: 0',90,200,96),-4)
st(N['ron']+.9,m(153.4),im('1f379',820,200,190),8)
st(N['pyf']+.1,N['base']-.05,im('1f3b5',120,200,150),-10); st(N['pyf']+.35,N['base']-.05,im('1f3b5',810,240,170),12)
for i in range(3): st(m(184.2)+i*.14,m(186.3),im('1f525',250+i*200,190,180),(-6,0,6)[i])
st(m(186.35),m(187.3),im('1f525',480,230,110),0)
st(N['reves'],N['luz']-.02,ce('todo para abajo…',230,130),-3)
st(N['cena']+.4,N['vista']-.05,ce('valió la pena',210,150,'var(--am)'),-3)
TT=dict(improv=m(3.9)+.25,mision=N['mision']-.05,listafin=N['mesa']-.3,til=dict(mesa=N['mesalista']+.35,sillas=N['sillalista']+.25,fruta=m(114.6),tragos=N['ahiesta']+.25,ensalada=N['ensalada']+1.0,carne=m(189.75)),
 bn=[N['bn'],N['bn']+1.05,N['bn']+2.1],bnfin=N['bnfin'],golpe=[N['mesalista']+.35,N['quedo']],flash=[N['mesa'],N['frutas'],N['quedo'],N['experta'],N['cena']],plata=m(89.88),plata51=m(91.35),platafin=N['cortar'],
 bus=N['base']+.1,busfin=N['lucha']+.05,licua=N['licua'],licuafin=N['licua']+2.2,luz=m(196.2),foto=N['foto'],vista=N['vista'])
h=open('plantilla.html').read()
for a,b in(('@@V@@',str(V)),('@@LIS@@',lis),('@@STK@@',''.join(f'<div id="k{i}" {s["h"]}' for i,s in enumerate(S))),('@@SUB@@',json.dumps(sub,ensure_ascii=False)),('@@CUT@@',json.dumps(cut)),('@@SJ@@',json.dumps([{k:s[k] for k in'abr'} for s in S])),('@@TT@@',json.dumps(TT))): h=h.replace(a,b)
open('pub/index.html','w').write(h); json.dump(dict(V=V,T=TT,N=N,S=[[s['a'],s['b'],s['h'][:40]] for s in S],sub=sub),open('tiempos.json','w'))
if __name__=='__main__': print(V,len(S))
