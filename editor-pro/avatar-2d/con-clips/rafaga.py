# gancho: rafaga vertical a pantalla completa (0 a 3.4 s)
import subprocess,json
C='clips/'; P='originales/popo-trailer'
# archivo, desde, centro x, y, alto, cuadros
S=[(P,33.0,960,0,560,6),('originales/willsmith',.6,205,78,391,5),('11-juego-perro',1.2,560,0,1056,5),(P,58.6,960,0,885,5),('originales/skydive',20.6,1270,0,1080,5),('originales/suleyman',9.2,1130,0,1080,5),(P,26.0,900,0,885,6),
 ('03-popo-ojos',.5,500,140,745,8),(P,66.3,1190,0,885,8),(P,80.6,870,0,885,8),(P,52.5,900,0,885,8),(P,63.4,1170,0,885,8),(P,87.9,730,0,885,8),(P,19.4,960,0,885,8),(P,84.4,960,0,885,10)]
ps=[];t=0;Z=[]
for i,(n,ss,cx,y,h,f) in enumerate(S):
    w=round(h*9/16/2)*2; x=max(0,cx-w//2); Z.append(round(t/30,3)); t+=f
    ps.append(subprocess.Popen(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',C+n+'.mp4','-vf',f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.3,format=yuv420p','-frames:v',str(f),'-an','-c:v','libx264','-crf','14','-preset','fast',f'public/c/r{i:02d}.mp4']))
    if i%5==4: [p.wait() for p in ps]
[p.wait() for p in ps]; open('lr.txt','w').write(''.join(f"file 'public/c/r{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i lr.txt -c:v libx264 -crf 14 -g 5 -pix_fmt yuv420p public/rafaga.mp4',shell=True); json.dump(Z,open('rafaga.json','w')); print(t,Z)
