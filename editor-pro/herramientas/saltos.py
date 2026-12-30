# Busca cuadros "saltados": un cuadro distinto del anterior y del siguiente, que entre si son iguales (temblor de un marco,
# texto que parpadea). Pasa cuando HyperFrames reparte el render en varios procesos y una animacion no esta del todo definida.
# Uso: python3 saltos.py render.mp4   -> lista de segundos sospechosos (vacia = limpio)
import subprocess,sys
W,H=108,192; N=W*H; B=12
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
def bl(x,y): return [sum(abs(a-b) for r in range(by,by+B) for a,b in zip(x[r*W+bx:r*W+bx+B],y[r*W+bx:r*W+bx+B]))/B/B for by in range(0,H,B) for bx in range(0,W,B)]
q=[];n=0;S=[];dp=None
while True:
    f=p.stdout.read(N)
    if len(f)<N: break
    q.append(f); d1=bl(q[-2],q[-1]) if len(q)>1 else None
    if len(q)==3:
        d2=bl(q[0],q[2]); m=max(min(a,b)-2*c for a,b,c in zip(dp,d1,d2))
        if m>4: S.append((n-1,round(m,1)))
        q.pop(0)
    dp=d1; n+=1
print(n,'cuadros |',len(S),'saltos:',[(round(k/30,2),m) for k,m in S][:60])
