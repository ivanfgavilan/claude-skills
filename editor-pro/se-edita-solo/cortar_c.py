# corte completo, contado en cuadros: (inicio en crudo, cuadros de salida, velocidad)
import re,subprocess,sys,os
IN=os.path.expanduser('CRUDO.mov'); X=re.search(r'^X="(.*)"',open('cortar.sh').read(),re.M)[1].split(); GR=re.search(r'^GR="(.*)"',open('cortar.sh').read(),re.M)[1]
S=[(53.6,90,1),(89.5,134,1),(128.95,103,1),(169.42,149,1),(218.05,137,1),(259.6,112,1),(277.3667,113,1),(281.1333,36,1.25),(288.05,193,1)]
i=[]; v='';a=''
for k,(s,n,q) in enumerate(S):
    i+=['-ss',str(s),'-t',str(round(n/30*q+.25,4)),'-i',IN]; d=n/30
    v+=f'[{k}:v]setpts=(PTS-STARTPTS)/{q},fps=30,trim=end_frame={n},setpts=PTS-STARTPTS[v{k}];'
    a+=f"[{k}:a]{'atempo=%s,'%q if q!=1 else ''}aresample=48000,atrim=0:{d:.5f},afade=t=in:d=0.02,afade=t=out:st={d-.03:.4f}:d=0.03[a{k}];"
J=len(S)
if sys.argv[1]=='voz': subprocess.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',a+''.join(f'[a{k}]' for k in range(J))+f'concat=n={J}:v=0:a=1,highpass=f=80','-ar','48000','-ac','1','vozc.wav'],check=True)
else: subprocess.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',v+''.join(f'[v{k}]' for k in range(J))+f'concat=n={J}:v=1:a=0,scale=in_range=full:out_range=tv,split[p][q];[q]crop=560:996:225:712,scale=1120:1992:flags=lanczos,unsharp=5:5:0.5,split[r][s];[s]{GR}[t]','-map','[p]',*X,'pc/crudo.mp4','-map','[r]',*X,'pc/cerca.mp4','-map','[t]',*X,'pc/color.mp4'],check=True)
