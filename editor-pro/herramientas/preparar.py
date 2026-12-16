# Prepara un proyecto nuevo desde una toma cruda.
# Uso: python3 preparar.py "<video crudo>" <id>
# Crea ~/Documents/Editor-Pro/proyectos/<id>/ con: public/input-video.mp4 (h264 30 fps), audio.wav, transcript.json,
# words.json (para corregir), hoja.jpg (1 cuadro cada 2 s) y un proyecto.json base.
import json, os, subprocess, sys

SRC, ID = sys.argv[1], sys.argv[2]
DIR = os.path.expanduser(f"~/Documents/Editor-Pro/proyectos/{ID}")
os.makedirs(os.path.join(DIR, "public", "stock"), exist_ok=True)
ff = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
dur = round(dur - 0.02, 2)
subprocess.run(ff + ["-i", SRC, "-r", "30", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                     "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                     "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                     os.path.join(DIR, "public", "input-video.mp4")], check=True)
subprocess.run(ff + ["-i", SRC, "-vn", "-ac", "1", "-ar", "16000", os.path.join(DIR, "audio.wav")], check=True)
subprocess.run(ff + ["-i", SRC, "-vf", "fps=0.5,scale=216:384,tile=8x4:padding=4", "-frames:v", "1", os.path.join(DIR, "hoja.jpg")], check=True)
subprocess.run(["npx", "hyperframes", "transcribe", os.path.join(DIR, "audio.wav"), "-d", DIR, "--json", "--model", "small"],
               check=True, capture_output=True)
W = [{"t": w["text"], "s": w["start"], "e": w["end"]} for w in json.load(open(os.path.join(DIR, "transcript.json")))]
json.dump(W, open(os.path.join(DIR, "words.json"), "w"), ensure_ascii=False, indent=0)
pj = os.path.join(DIR, "proyecto.json")
if not os.path.exists(pj):
    json.dump({"duracion": dur, "encuadre": {"escala": 1.0, "recorte": "centro"}, "origen_zoom": [540, 600],
               "subs_top": 1300, "color_clave": "#ff2e40", "musica": "", "stock": [], "zoom": [[0, 1.0]],
               "claves": [], "sonidos_extra": []}, open(pj, "w"), ensure_ascii=False, indent=1)
print(f"Proyecto: {DIR}  ({dur}s)")
print(" ".join(f"[{w['s']:.1f}]{w['t']}" for w in W))
