# uso: python3 cortar.py <proyecto>   (lee <proyecto>/edl.py y <proyecto>/tomas/<id>.mp4 ya en 1080x1920 30fps)
# Corta cada toma, la acelera, le da color "reel de viaje" y arma public/base.mp4 con cuadros exactos.
import subprocess, sys, os
D = sys.argv[1]; os.chdir(D); os.makedirs("segs", exist_ok=True)
exec(open("edl.py").read())
GR = "eq=saturation=1.32:contrast=1.07:brightness=0.025:gamma=0.97,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02,unsharp=5:5:0.5"
lst = []
for i, (a, b, c, s0, sp) in enumerate(EDL):
    n = round(b * 30) - round(a * 30); out = f"segs/{i:02d}.mp4"   # cuadros acumulados: no deriva
    d = n / 30
    if c is None:
        src = ["-f", "lavfi", "-i", "color=c=black:s=1080x1920:r=30"]
    elif not os.path.exists(f"tomas/{c}.mp4"):   # foto (tomas/<id>.jpg): vertical → paneo lateral; apaisada → sobre fondo desenfocado
        img = f"tomas/{c}.jpg"
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", img], capture_output=True, text=True).stdout.strip().split(","))
        if h / w >= 1.2:
            vf = f"scale=-2:2112,crop=1080:1920:x='(iw-1080)*(0.32+0.36*t/{d:.3f})':y='(ih-1920)/2',fps=30,{GR}"
        else:
            vf = (f"split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.08[bg];"
                  f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,fps=30,{GR}")
        src = ["-loop", "1", "-framerate", "30", "-i", img, "-filter_complex" if ";" in vf else "-vf", vf]
    else:
        src = ["-ss", str(s0), "-i", f"tomas/{c}.mp4", "-vf", f"setpts=PTS/{sp},fps=30,{GR}"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    lst.append(f"file '{i:02d}.mp4'")
open("segs/lista.txt", "w").write("\n".join(lst))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "segs/lista.txt", "-c", "copy", "public/base.mp4"], check=True)
print("public/base.mp4 listo")
