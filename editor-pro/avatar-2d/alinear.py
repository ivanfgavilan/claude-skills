# Alinea cada LETRA con el sonido (modelo entrenado con el mismo audio, sin librerias) y saca una boca por cuadro.
# Uso: alinear.py voz palabras.json salida.json   -> {bocas:[30fps], palabras:[[w,ini,fin]], letras:[[l,ini,fin]]}
import json,sys,subprocess,array,math,cmath,unicodedata
VOZ,PAL,SAL=sys.argv[1:4]; FIX={'hacer':'ser','comenta':'comentá'}; SR=16000; H=160; NF=512
d=json.load(open(PAL)); W=[[(x.get('word') or x['text']).strip().strip('.,').lower(),x['start'],x['end']] for s in d['segments'] for x in s['words']]
for w in W: w[0]=FIX.get(w[0],w[0])
a=array.array('h',subprocess.run(['ffmpeg','-v','error','-i',VOZ,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout); a.extend([0]*NF)
N=(len(a)-NF)//H; win=[.54-.46*math.cos(2*math.pi*i/399) for i in range(400)]
rev=[int(format(i,'09b')[::-1],2) for i in range(NF)]; tw={m:[cmath.exp(-2j*math.pi*k/m) for k in range(m//2)] for m in [2**i for i in range(1,10)]}
def fft(x):
    x=[x[i] for i in rev]; m=2
    while m<=NF:
        h=m//2; t=tw[m]
        for i in range(0,NF,m):
            for k in range(h): u=x[i+k]; v=x[i+k+h]*t[k]; x[i+k]=u+v; x[i+k+h]=u-v
        m*=2
    return x
ed=[int(NF/SR*700*(10**(m/2595)-1)) for m in [150+ (2790-150)*i/15 for i in range(16)]]
FE=[];EN=[]
for f in range(0,N,2):       # dos cuadros reales por FFT
    c=[]; 
    for i in range(400):
        p=f*H+i-120; q=p+H; c.append(complex((a[p] if 0<=p<len(a) else 0)*win[i],(a[q] if 0<=q<len(a) else 0)*win[i]))
    X=fft(c+[0]*(NF-400))
    P1=[abs((X[k]+X[-k].conjugate())/2)**2 for k in range(1,NF//2)]; P2=[abs((X[k]-X[-k].conjugate())/2)**2 for k in range(1,NF//2)]
    for P in (P1,P2):
        e=10*math.log10(sum(P)/NF/400/32768**2*2.5+1e-10); b=[10*math.log10(sum(P[ed[i]:max(ed[i]+1,ed[i+1])])+1e3) for i in range(15)]; m=sum(b)/15; FE.append([x-m for x in b]+[max(-70,e)]); EN.append(e)
N=min(N,len(FE)); FE=FE[:N]; FE=[v+[FE[min(N-1,i+2)][-1]-FE[max(0,i-2)][-1]] for i,v in enumerate(FE)]; DI=len(FE[0])
def letras(w):
    r=[];k=0
    while k<len(w):
        b=unicodedata.normalize('NFD',w[k])[0]; n=unicodedata.normalize('NFD',w[k+1])[0] if k+1<len(w) else ''
        n2=unicodedata.normalize('NFD',w[k+2])[0] if k+2<len(w) else ''
        if b in 'qg' and n=='u' and n2 in ('e','i'): r.append((b,'T' if b=='q' else 'D'));k+=2;continue
        if b=='h': k+=1;continue
        if b+n in('ll','rr'): k+=1
        if b=='c' and n=='h': r.append(('ch','S'));k+=2;continue
        cl=b if b in 'aeiou' else 'S' if b in 'szx' or (b=='c' and n in('e','i')) else 'N' if b in 'mn' else 'T' if b in 'ptckq' else 'J' if b=='j' or (b=='g' and n in('e','i')) else 'D' if b in 'bvdg' else {'l':'L','r':'R','f':'F','y':'Y'}.get(b,'D')
        if b=='y' and (len(w)==1 or k==len(w)-1): cl='i'
        if b=='l' and w[k:k+1]!=w[k] : cl='Y'
        r.append((b,cl));k+=1
    return r
ST=[('_','sil',-1)]
for j,(w,s,e) in enumerate(W): ST+=[(l,c,j) for l,c in letras(w)]+[('_','sil',-1)]
def ventana(i):
    l,c,j=ST[i]
    if j>=0: return W[j][1]-.3,W[j][2]+.35
    js=[ST[k][2] for k in (i-1,i+1) if 0<=k<len(ST)]; return (W[js[0]][1] if i else -1),(W[js[-1]][2] if i<len(ST)-1 else 1e9)
VE=[ventana(i) for i in range(len(ST))]
# arranque: parejo dentro de cada palabra, silencio por volumen
AL=[None]*N
for j,(w,s,e) in enumerate(W):
    I=[i for i,x in enumerate(ST) if x[2]==j]
    for f in range(int(s*100),min(N,int(e*100))): AL[f]=I[min(len(I)-1,int((f/100-s)/(e-s+1e-9)*len(I)))]
CLS=sorted({x[1] for x in ST})
def modelo():
    G={}; g=[sum(v[k] for v in FE)/N for k in range(DI)]; gv=[sum((v[k]-g[k])**2 for v in FE)/N for k in range(DI)]
    for c in CLS:
        V=[FE[f] for f in range(N) if (ST[AL[f]][1] if AL[f] is not None and (EN[f]>-46 or ST[AL[f]][1] in 'T') else 'sil')==c]; n=len(V); q=12
        mu=[(sum(v[k] for v in V)+q*g[k])/(n+q) for k in range(DI)]; va=[(sum((v[k]-mu[k])**2 for v in V)+q*gv[k])/(n+q)+4 for k in range(DI)]
        G[c]=(mu,[1/(2*x) for x in va],-.5*sum(map(math.log,va)))
    return G
MIN=3; INF=-1e18
for it in range(7):
    G=modelo(); LL={c:[(G[c][2]-sum(p*(x-m)**2 for x,m,p in zip(v,G[c][0],G[c][1])))*.35 for v in FE] for c in CLS}
    # estados expandidos: MIN subestados por letra, silencio salteable
    S=len(ST); P=[[INF]*MIN for _ in range(S)]; back=[]; P[0][MIN-1]=0
    for f in range(N):
        Q=[[INF]*MIN for _ in range(S)]; B={}; t=f/100
        for i in range(S):
            if not VE[i][0]<=t<=VE[i][1]: continue
            l,c,j=ST[i]; ll=LL[c][f]
            ent=[(P[i-1][-1],i-1)] if i else []
            if i>1 and ST[i-1][2]<0: ent.append((P[i-2][-1],i-2))
            if ent:
                b=max(ent)
                if b[0]>INF/2: Q[i][0]=b[0]+ll; B[i,0]=(b[1],MIN-1)
            for k in range(1,MIN):
                if P[i][k-1]>INF/2: Q[i][k]=P[i][k-1]+ll; B[i,k]=(i,k-1)
            if P[i][-1]>INF/2 and P[i][-1]+ll-.12>Q[i][-1]: Q[i][-1]=P[i][-1]+ll-(.12 if j>=0 else 0); B[i,MIN-1]=(i,MIN-1)
        back.append(B); P=Q
    i,k=max(((P[i][-1],i) for i in (S-1,S-2)))[1],MIN-1; assert P[i][-1]>INF/2,'sin camino'
    for f in range(N-1,-1,-1): AL[f]=i; i,k=back[f].get((i,k),(0,MIN-1))
SEG=[];f=0
while f<N:
    g=f
    while g<N and AL[g]==AL[f]: g+=1
    SEG.append([AL[f],f/100,g/100]);f=g
LE=[[*ST[i],s,e] for i,s,e in SEG]
WO=[]
for j,(w,s,e) in enumerate(W): x=[y for y in LE if y[2]==j]; WO.append([w,x[0][3],x[-1][4]])
# ---- bocas
BO=dict(a='a',e='e',i='i',y='i',o='o',u='u',s='i',z='i',c=None,t='i',d='i',n='i',f='f',v='f',m='cerrada',b='cerrada',p='cerrada'); T=[]
for n,(l,c,j,s,e) in enumerate(LE):
    if c=='sil': b='cerrada' if e-s>=.07 else None
    elif l=='c' and c=='S': b='i'
    else: b=BO.get(l)
    pr=3 if b=='cerrada' else 2 if l in 'aeiou' and c!='sil' else 2 if b=='f' else 1
    if b is None and T: T[-1][2]=e; continue
    if b is None: continue
    if T and T[-1][0]==b: T[-1][2]=e; T[-1][3]=max(pr,T[-1][3])
    else: T.append([b,s,e,pr])
F=int(N/100*30); BC=[]
for f in range(F):          # la boca se adelanta 1 cuadro al sonido
    t=(f+1.4)/30; BC.append(next((x for x in T if x[1]<=t<x[2]),['cerrada',0,0,3]))
def corridas(): 
    r=[];i=0
    while i<F:
        g=i
        while g<F and BC[g][0]==BC[i][0]: g+=1
        r.append([i,g,BC[i][3]]);i=g
    return r
for _ in range(400):        # minimo 2 cuadros: el cierre y las vocales le ganan un cuadro a la vecina larga; lo demas se absorbe
    R=corridas(); k=[(p,n) for n,(i,g,p) in enumerate(R) if g-i==1 and i>0 and g<F]
    if not k: break
    p,n=max(k); i,g,_p=R[n]; A,Z=R[n-1],R[n+1]
    if p>=2 and Z[1]-Z[0]>=3: BC[g]=BC[i]
    elif p>=2 and A[1]-A[0]>=3: BC[i-1]=BC[i]
    else: BC[i]=BC[i-1] if A[2]>=Z[2] else BC[g]
B=[x[0] for x in BC]
json.dump(dict(bocas=B,palabras=WO,letras=[[l,s,e] for l,c,j,s,e in LE]),open(SAL,'w'))
# ---- control
hf=lambda s,e:(lambda v:sum(v)/max(1,len(v)))([sum(FE[f][11:15])/4 for f in range(int(s*100),int(e*100))])
en=lambda s,e:(lambda v:sum(v)/max(1,len(v)))([EN[f] for f in range(int(s*100),int(e*100))])
for c in CLS: x=[y for y in LE if y[1]==c]; print(f"{c:4} n={len(x):3} dur {sum(y[4]-y[3] for y in x)/len(x):.3f}s volumen {sum(en(y[3],y[4]) for y in x)/len(x):6.1f} agudos {sum(hf(y[3],y[4]) for y in x)/len(x):6.1f}")
r=corridas(); print('minimo de cuadros',min(g-i for i,g,_ in r[1:-1]),'| cambios/s %.1f'%(len(r)/(F/30)),'| vocal mas larga %.2f'%max(y[4]-y[3] for y in LE if y[1] in 'aeiou'))
print('silencio con boca abierta:',sum(1 for f in range(F) if B[f]!='cerrada' and max(EN[max(0,int(f/30*100)-4):int(f/30*100)+9] or [-99])<-42),'cuadros')
print(' '.join(f'{w}@{s:.2f}-{e:.2f}' for w,s,e in WO[:30])); print(' '.join(f'{i/30:.2f}{B[i][:2]}{g-i}' for i,g,_ in r if i<285))
