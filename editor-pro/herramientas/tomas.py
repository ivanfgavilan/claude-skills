# Transcribe por TRAMOS de voz (evita que Whisper entre en bucle con pausas largas) y lista cada toma con sus tiempos reales.
# Uso: python3 tomas.py a.wav salida.json [umbral_dB_sobre_piso=12]     (a.wav: mono 16 kHz)
import array, json, math, os, subprocess, sys, tempfile, wave
from concurrent.futures import ThreadPoolExecutor
A, SAL = sys.argv[1:3]; EXTRA = float(sys.argv[3]) if len(sys.argv) > 3 else 12
M = os.path.expanduser("~/.cache/hyperframes/whisper/models/ggml-medium.bin")
if not os.path.exists(M): M = M.replace("medium", "small")
r = subprocess.run(["ffmpeg", "-v", "error", "-i", A, "-af", "highpass=f=120,lowpass=f=5000", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
x = array.array("h", r); H = 320; e = [20 * math.log10(1 + math.sqrt(sum(v * v for v in x[i:i + H]) / H)) for i in range(0, len(x) - H, H)]
piso = sorted(e)[int(len(e) * .15)]; voz = [v > piso + EXTRA for v in e]; T = []
for i, v in enumerate(voz):
    if v:
        if T and i * .02 - T[-1][1] < .45: T[-1][1] = (i + 1) * .02
        else: T.append([i * .02, (i + 1) * .02])
T = [t for t in T if t[1] - t[0] > .16]; print(f"piso {piso:.0f} dB, {len(T)} tramos"); tmp = tempfile.mkdtemp()
def uno(k):
    a, b = max(0, T[k][0] - .12), T[k][1] + .15; f = f"{tmp}/{k}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", A, "-af", "loudnorm=I=-18,apad=pad_dur=0.6", "-ar", "16000", f + ".wav"], check=True)
    subprocess.run(["whisper-cli", "-m", M, "-l", "es", "-f", f + ".wav", "-ml", "1", "-sow", "-oj", "-of", f, "-mc", "0", "-t", "4", "--prompt", "Agente de inteligencia artificial, WhatsApp, Instagram, Booking, Airbnb, hotel, hostel, alojamiento."], capture_output=True)
    ws = [{"t": s["text"].strip(), "s": round(a + s["offsets"]["from"] / 1000, 2), "e": round(min(b, a + s["offsets"]["to"] / 1000), 2)} for s in json.load(open(f + ".json"))["transcription"] if s["text"].strip()]
    return {"s": round(T[k][0], 2), "e": round(T[k][1], 2), "w": ws}
with ThreadPoolExecutor(2) as p: R = list(p.map(uno, range(len(T))))
json.dump(R, open(SAL, "w"), ensure_ascii=False)
for k, t in enumerate(R): print(f"{k:3d} [{t['s']:.2f}-{t['e']:.2f}]", " ".join(w["t"] for w in t["w"]))
