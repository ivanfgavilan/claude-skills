import json,os,re,sys,wave,array,subprocess,math
from armar import TT as T,N,E,V,S
from subs import m
SR=44100
# efectos propios (sintetizados) -> fx/*.wav
src=open(os.path.expanduser('~/Documents/claude-skills/editor-pro/comedia/banda_comica.py')).read()
if not os.path.exists('fx/pop.wav'):
    i=src.index('import array'); s=src[i:]; s=re.sub(r'R, SAL, PL = sys.argv.1:4.; *','',s); s=re.sub(r'random.seed\(5\); P = .*','random.seed(5)',s); s=re.sub(r'^dur = .*$','dur=1; P={"musica":[],"efectos":[]}',s,flags=re.M)
    j=s.index('"pop": lambda'); k=s.rindex('\n',0,j); nom=re.search(r'(\w+)\s*=\s*\{',s[s.rindex('\n',0,k-1):j]).group(1); c=re.search(r'^\}|\}$',s[j:],re.M).end()+j if 0 else s.index('for t, n, g in P["efectos"]') if 'for t, n, g in P["efectos"]' in s else s.index('\n}',s.index('"chorro"'))+2
    G={}; exec(s[:c],G)
    for n,f in G[nom].items():
        d=f(); p=max(map(abs,d)); w=wave.open(f'fx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(array.array('h',[int(x/p*30000) for x in d]).tobytes()); w.close()
    print(sorted(G[nom]))
def leer(f,ss=0,t=None): return array.array('h',subprocess.run(['ffmpeg','-v','error','-ss',str(ss),*(['-t',str(t)] if t else []),'-i',f,'-ac','1','-ar',str(SR),'-af','loudnorm=I=-16:TP=-2','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout)
# musica: alegre hasta que se corta en "al final…"; calida desde "igual esta lindo"
corte=N['giro']+.12; dos=m(199.4)-.3; A=leer('m/963.mp3'); B=leer('m/963.mp3'); n=int(V*SR); mus=array.array('h',bytes(2*n))
cr=SR*2; La=len(A)-SR*4   # si no alcanza, vuelve a empezar encimando 2 s
for i in range(int(corte*SR)):
    x=A[i] if i<La else (A[i]*(1-(i-La)/cr)+A[SR*8+i-La]*((i-La)/cr) if i<La+cr else A[SR*8+i-La]); mus[i]=int(max(-32000,min(32000,x)))
for i in range(int(dos*SR),n):
    j=i-int(dos*SR); 
    if j<len(B): mus[i]=int(B[j]*min(1,j/SR/1.2))
# sube cuando no habla nadie
habla=[(e['t'],e['t']+e['n']/30) for e in E if e['vol']>=.8]; env=[]; 
for q in range(int(V*20)+2):
    t=q/20; env.append(.38 if any(a-.12<=t<=b+.1 for a,b in habla) else 1)
sm=[sum(env[max(0,i-4):i+5])/len(env[max(0,i-4):i+5]) for i in range(len(env))]
for i in range(n): mus[i]=int(mus[i]*sm[i*20//SR])
w=wave.open('musica.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mus.tobytes()); w.close()
Y='../../proyectos/MI-VLOG/'; X=lambda x:Y+f'fx/{x}.wav'; CL='clic/clic-de-rat-n-apple-1.wav'; WH='whoosh/whoosh-cl-sico-1.wav'; SW='swish/whoosh-de-vara-de-bamb-1.wav'; TE='teclado/teclado-apple-escritura-1.wav'
e=[[T['mision'],SW,.2]]+[[t,WH,.25] for t in T['flash']]+[[t,'golpe',.35] for t in T['bn']]
e+=[[T['plata'],X('rueda'),.25],[T['plata51'],'dinero/caja-registradora-ka-ching-1.wav',.4],[T['bus']+.25,TE,.35],[T['busfin']-.1,CL,.4],[N['reves'],SW,.35],[T['foto'],CL,.5]]
json.dump(dict(biblioteca='~/Documents/Editor-Pro/sonidos/biblioteca',musica=Y+'musica.wav',desde=0,voz='anull',vol_musica=.95,sube_en=V-.01,fundido=1.2,callar=[],efectos=sorted([round(a,3),b,c] for a,b,c in e)),open('plan.json','w'),indent=0)
print('musica corta',corte,'vuelve',dos,'efectos',len(e))
