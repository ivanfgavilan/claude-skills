# corta el crudo por cuadros exactos -> pub/base.mp4 + voz.wav + edl.json
import subprocess,json,array,math,sys
from concurrent.futures import ThreadPoolExecutor
SR=44100; D='d';K='k';N='n';M='m'
# ini, fin, velocidad, volumen (1 voz, .3 ambiente, 0 mudo), color, nombre
S=[(.12,1.95,1,1,D,'hook'),(2.62,3.60,1,1,D),(3.86,6.14,1,1,D),(7.12,8.44,1,1,D),(8.86,11.06,1,1,D),(11.26,11.98,1,1,D),(12.28,13.68,1,1,D,'mision'),(13.88,15.86,1,1,D),
(15.98,17.26,1,1,D,'mesa'),(17.90,19.70,1,1,D),(20.70,22.62,1,.9,D,'joder'),(23.88,25.24,1,1,D,'pesado'),(26.24,27.10,1,.7,D,'coso'),(27.15,28.90,1.6,0,D),(28.95,33.2,2.6,0,D,'escalera'),(33.30,35.88,1.6,0,D),(35.97,44.86,3.4,0,D,'lapso'),(44.97,48.12,1.7,0,D,'mesalista'),
(48.24,49.30,1,.4,D,'sillas'),(49.36,53.28,1,.35,'0','bn'),(53.36,56.86,1.35,.5,D,'bnfin'),(56.96,59.40,1.5,.12,K,'lavar'),(59.42,62.70,1.1,.35,K),
(63.95,66.12,1,1,D,'unasilla'),(66.62,69.22,1,1,D),(69.32,71.15,1.6,0,D),(71.18,72.80,1,.8,D,'sillalista'),
(72.92,74.02,1,1,K,'frutas'),(74.46,75.80,1,.8,K),(77.56,80.72,1,1,K,'lista'),(81.95,84.78,1,1,K),(85.26,87.66,1,1,K),(87.92,89.72,1,1,K,'plata'),(89.84,92.98,1,1,K),(93.02,95.32,1,1,K),
(95.45,98.95,1.15,.7,K,'cortar'),(98.95,103.12,2,0,K),(103.22,104.12,1,1,K,'quedo'),(104.80,111.88,1,1,K),(111.98,112.78,1,1,K),(113.04,115.24,1,1,K,'frutalista'),(115.42,116.10,1,1,K),(116.32,120.55,1,1,K),(120.92,121.50,1,1,K),
(121.66,123.92,1,1,K,'experta'),(124.16,126.56,1,1,K),(127.04,128.20,1,1,K),(129.0,130.5,1,1,K),(130.5,132.2,1.7,.2,K),(132.2,134.6,1,.9,K,'risa'),
(136.62,138.04,1,1,K,'nunca'),(138.08,142.28,1,1,K),(143.0,148.32,1,1,K),(148.80,151.98,1,1,K,'ron'),(152.24,153.42,1,1,K),(153.6,154.82,1,1,K,'conta'),(154.86,160.14,1,1,K,'tuto'),(160.52,162.42,1,1,K,'pyf'),(162.88,165.94,1,1,K,'base'),(165.98,169.90,2,0,K,'lucha'),(169.95,172.16,1,.45,K,'licua'),(172.24,173.78,1.5,.2,K),(173.82,174.55,1,1,K,'ahiesta'),
(174.62,176.32,1,1,K,'ensalada'),(176.96,180.34,1,1,K,'vacio'),(180.74,182.72,1,1,K),(183.0,187.36,1,1,K,'fuego'),(188.66,190.94,1,1,K),
(191.42,194.24,1,1,N,'giro'),('R',33.1,29.0,3.4,'reves'),(194.68,196.76,1,1,N,'luz'),(197.7,202.5,1,1,N,'lindo'),(202.92,203.62,1,1,N),(204.38,205.14,1,1,N),
(205.40,209.1,1,0,M,'cena'),(209.1,213.45,1.35,0,M,'vista'),('F',214.5,4.6,'foto')]
C={D:'eq=contrast=1.05:saturation=1.14:gamma=1.03,colorbalance=rm=.02:bm=-.02',K:'eq=contrast=1.06:saturation=1.12:gamma=1.05,colorbalance=rm=.015:bm=-.025',N:'hqdn3d=4:3:8:6,eq=gamma=1.32:contrast=1.06:saturation=1.15,colorbalance=rs=.03:bs=-.02',M:'hqdn3d=3:2:6:5,eq=gamma=1.35:contrast=1.06:saturation=1.18,colorbalance=rm=.03:bm=-.02','0':'eq=contrast=1.12'}
E=[];t=0
for i,s in enumerate(S):
    if s[0]=='R': n=round((s[1]-s[2])/s[3]*30); e=dict(src=s[2],fin=s[1],vel=-s[3],vol=0,n=n,nom=s[4])
    elif s[0]=='F': n=round(s[2]*30); e=dict(src=s[1],fin=s[1],vel=0,vol=0,n=n,nom=s[3])
    else: n=round((s[1]-s[0])/s[2]*30); e=dict(src=s[0],fin=s[1],vel=s[2],vol=s[3],n=n,nom=s[5] if len(s)>5 else '')
    e['t']=round(t/30,4); t+=n; E.append(e)
json.dump(E,open('edl.json','w')); print('dura',t/30,'tramos',len(E))
if 'v' in sys.argv:
    def v(i):
        s,e=S[i],E[i]; o=f't/{i:02d}.mp4'; X=['-an','-frames:v',str(e['n']),'-r','30','-c:v','h264_videotoolbox','-b:v','28M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',o]
        if s[0]=='R': vf=f"reverse,setpts=(PTS-STARTPTS)/{s[3]},fps=30,hue=s=.25,{C[D]}"; a=['-ss',str(s[2]),'-t',str(s[1]-s[2])]
        elif s[0]=='F': vf="fps=30,"+C['0']+",hue=s=.0,eq=brightness=-.28,gblur=sigma=14"; a=['-ss',str(211),'-t','1']; vf+=",tpad=stop_mode=clone:stop_duration=6"
        else: vf=f"setpts=(PTS-STARTPTS)/{s[2]},fps=30,{C[s[4]]},tpad=stop_mode=clone:stop_duration=0.2"; a=['-ss',str(s[0]),'-t',str(s[1]-s[0]+.1)]
        r=subprocess.run(['ffmpeg','-v','error','-y','-hwaccel','videotoolbox',*a,'-i','crudo.mp4','-vf',vf,*X],capture_output=True,text=True); return r.stderr[:90]
    Q=[i for i in range(len(S)) if 'n' not in sys.argv or S[i][-1]=='foto' or (S[i][0]!='R' and S[i][4]==N)]
    with ThreadPoolExecutor(4) as p: print([x for x in p.map(v,Q) if x])
    open('t/l.txt','w').write(''.join(f"file '{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i t/l.txt -r 30 -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 pub/base.mp4'.split())
T=sum(e['n'] for e in E); out=array.array('h',bytes(2*(T*SR//30)))
def a(e):
    if not e['vol']: return None
    f=f"atempo={e['vel']}," if e['vel']!=1 else ''
    return array.array('h',subprocess.run(['ffmpeg','-v','error','-ss',str(e['src']),'-t',str(e['fin']-e['src']+.05),'-i','crudo.mp4','-vn','-af',f'{f}highpass=f=80','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout)
with ThreadPoolExecutor(6) as p: A=list(p.map(a,E))
def niv(x):
    q=sorted(math.sqrt(sum(v*v for v in x[i:i+1764:4])/441) for i in range(0,len(x)-1764,1764)); return q[int(len(q)*.8)] if q else 1
for e,x in zip(E,A):
    if x is None: continue
    n=e['n']*SR//30; i0=round(e['t']*SR); g=min(5,3300/max(50,niv(x)))*e['vol'] if e['vol']>=.8 else e['vol']*min(2,1500/max(50,niv(x))); f=int(SR*.012)
    for i in range(min(n,len(x))): out[i0+i]=int(max(-32000,min(32000,x[i]*g*min(1,i/f,(n-i)/f))))
import wave
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
for e in E: 
    if e['nom']: print(e['nom'],e['t'],end=' · ')
