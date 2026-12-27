import json
from subs import SUB,E,m
V=round(sum(e['n'] for e in E)/30,4); N={e['nom']:e['t'] for e in E if e['nom']}
IT=[('mesa','mesa'),('sillas','sillas'),('fruta','fruta'),('tragos','tragos'),('ensalada','ensalada'),('carne','carne'),('luz','luz…')]
TK='<path d="M14 40 L34 62 L78 8" fill="none" stroke="#1E7A4C" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
XX='<path d="M10 12 L66 68 M66 12 L10 68" fill="none" stroke="#E5383B" stroke-width="13" stroke-linecap="round"/>'
lis=''.join(f'<p id="p{a}"><b></b><svg viewBox="0 0 84 80">{XX if a=="luz" else TK}</svg>{b}</p>' for a,b in IT)
B={'I':'','B':'B'}
quien=lambda s:'B' if s in(12.35,20.9,64.05,66.7,67.65,116.4,129.1,153.65,160.6,161.4,162.95,164.35,202.95) else ''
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
st(N['lapso']+.1,N['mesalista']-.05,ce('x3',250,110))
st(N['bn']+.05,N['bnfin']-.05,ce('mala idea',1400,110))
st(N['lavar']+.1,N['unasilla']-.1,ce('mientras tanto…',230,76))
st(m(94.1),N['cortar']-.02,ce('en pesos argentinos, la mitad',400,50))
st(m(137.0),m(140.6),ce('experiencia en tragos: 0',230,68))
TT=dict(improv=m(3.9)+.25,mision=N['mision']-.05,listafin=N['mesa']-.3,til=dict(mesa=N['mesalista']+.35,sillas=N['sillalista']+.25,fruta=m(114.6),tragos=N['ahiesta']+.25,ensalada=N['ensalada']+1.0,carne=m(189.75)),
 bn=[N['bn'],N['bn']+1.05,N['bn']+2.1],bnfin=N['bnfin'],golpe=[N['mesalista']+.35,N['quedo']],flash=[N['mesa'],N['frutas'],N['quedo'],N['experta'],N['cena']],plata=m(89.88),plata51=m(91.35),platafin=N['cortar'],
 bus=N['base']+.1,busfin=N['lucha']+.05,licua=N['licua'],licuafin=N['licua']+2.2,luz=m(196.2),foto=N['foto'],vista=N['vista'])
h=open('plantilla.html').read()
for a,b in(('@@V@@',str(V)),('@@LIS@@',lis),('@@STK@@',''.join(f'<div id="k{i}" {s["h"]}' for i,s in enumerate(S))),('@@SUB@@',json.dumps(sub,ensure_ascii=False)),('@@CUT@@',json.dumps(cut)),('@@SJ@@',json.dumps([{k:s[k] for k in'abr'} for s in S])),('@@TT@@',json.dumps(TT))): h=h.replace(a,b)
open('pub/index.html','w').write(h); json.dump(dict(V=V,T=TT,N=N,S=[[s['a'],s['b'],s['h'][:40]] for s in S],sub=sub),open('tiempos.json','w'))
if __name__=='__main__': print(V,len(S))
