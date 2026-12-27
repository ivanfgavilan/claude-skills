# video de arriba: cada fragmento recortado y puesto en su frase
import subprocess,json
C='clips/'; O='originales/'
# inicio, archivo, desde, recorte x,y,ancho,alto, velocidad, zoom ini, zoom fin, origen
S=[(0,'01-popo-moto',0,493,0,905,885,1,1.0,1.07,'50% 45%'),(1.2,'03-popo-ojos',.12,190,165,700,684,1,1.0,1.16,'50% 38%'),(2.2,'02-popo-saludo',.25,508,0,905,885,1,1.0,1.05,'50% 25%'),(4.0,O+'popo-trailer',33.72,508,0,905,885,1,1.0,1.08,'50% 40%'),
(5.25,O+'willsmith',.1,2,78,400,391,1,1.0,1.06,'50% 50%'),(10.9,'04-popo-juicio',0,450,0,905,885,1,1.0,1.09,'48% 30%'),(13.3,O+'popo-trailer',78.15,590,0,905,885,1,1.0,1.08,'40% 40%'),
(14.55,'06-cine-pantalla',0,490,0,860,841,1,1.0,1.12,'50% 30%'),(15.36,'07-cine-publico',.1,400,0,905,885,1,1.0,1.06,'50% 50%'),
(16.05,O+'skydive',19.3,560,0,1104,1080,1,1.0,1.07,'55% 30%'),(17.72,'09-compu-escribe-sola',0,130,300,700,684,1,1.0,1.08,'30% 30%'),(18.95,'negro',0,0,0,0,0,1,1,1,'50% 50%'),
(23.15,O+'skydive',17.56,170,0,1104,1080,1.43,1.0,1.1,'65% 60%'),(25.35,O+'skydive',38.4,'min(640\\,190+t*230)',0,1104,1080,1,1,1,'50% 50%'),
(27.35,'11-juego-perro',0,0,0,1080,1056,1,1,1,'50% 50%'),(36.25,'negro',0,0,0,0,0,1,1,1,'50% 50%'),
(38.7,O+'suleyman',0,240,60,1043,1020,1,1.0,1.04,'60% 40%'),(41.55,O+'suleyman',2.85,740,50,780,763,1,1.0,1.05,'50% 40%'),(44.92,O+'suleyman',6.22,690,40,880,860,1,1.0,1.42,'50% 32%'),(49.45,'negro',0,0,0,0,0,1,1,1,'50% 50%')]
V=59.39; f=[]; a=[]; fr=lambda t:round(t*30)
P=[]
for i,(t,n,ss,x,y,w,h,v,*z) in enumerate(S):
    N=fr(S[i+1][0] if i+1<len(S) else V+.1)-fr(t); o=f'public/c/s{i:02d}.mp4'
    q=['-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-an',o]
    if n=='negro': c=['ffmpeg','-v','error','-y','-f','lavfi','-i','color=black:s=1080x1056:r=30','-frames:v',str(N)]+q
    else: c=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',C+n+'.mp4','-vf',f"crop={w}:{h}:{x}:{y},scale=1080:1056:flags=lanczos,setsar=1,setpts={v}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=0.2,format=yuv420p",'-frames:v',str(N)]+q
    P.append((o,N,subprocess.Popen(c)))
    if i%6==5: [p.wait() for _,_,p in P]
[p.wait() for _,_,p in P]
for o,N,_ in P:
    n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip().strip(','))
    if n!=N: print('OJO',o,n,'de',N)
open('lista.txt','w').write(''.join(f"file '{o}'\n" for o,_,_ in P))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i lista.txt -c:v libx264 -crf 14 -g 15 -preset fast -pix_fmt yuv420p public/arriba.mp4',shell=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss','20','-i',C+O+'willsmith.mp4','-t','2.2','-vf',"crop=200:391:520:78,scale=540:1056:flags=lanczos,setsar=1,fps=30",'-an','-c:v','libx264','-crf','14','-g','15','-pix_fmt','yuv420p','public/w26.mp4'])
json.dump([[s[0],*s[8:11]] for s in S],open('zooms.json','w'))
