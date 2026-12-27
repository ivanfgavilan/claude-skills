import json
# quien (I/B/?), ini, fin (segundos del crudo), texto; *asi* = palabra destacada
T='''.2 1.25 bueno, como vamos a pasar
1.25 1.95 la *Navidad solos*'''
E=json.load(open('edl.json'))
def m(s):
    for e in E:
        if e['vel']>0 and e['src']-.02<=s<=e['fin']+.02: return round(e['t']+(s-e['src'])/e['vel'],3)
    raise SystemExit(f'fuera del corte: {s}')
SUB=[]
for l in T.split('\n'):
    a,b,x=l.split(' ',2); SUB.append([m(float(a)),m(float(b)),x,float(a),float(b)])
if __name__=='__main__':
    import subprocess,array
    w=array.array('h',subprocess.run('ffmpeg -v error -i crudo.mp4 -vn -ac 1 -ar 8000 -af highpass=f=80,lowpass=f=900 -f s16le -'.split(),capture_output=True).stdout)
    for a,b,x,s,f in SUB:
        r=[]
        for i in range(int(s*8000),int(f*8000)-600,240):
            y=w[i:i+480]; e0=sum(v*v for v in y)
            if e0/480<20000: continue
            c={l:sum(y[k]*w[i+l+k] for k in range(0,480,2)) for l in range(24,100)}; top=max(c.values()); 
            if top*2<.55*e0: continue
            l=next((l for l in range(25,99) if c[l]>.88*top and c[l]>=c[l-1] and c[l]>=c[l+1]),None)
            if l: r.append(8000/l)
        r.sort(); print(f"{s:7.2f} {int(r[len(r)//2]) if r else 0:4d}Hz {'B' if r and r[len(r)//2]>185 else 'I'} {x}")
