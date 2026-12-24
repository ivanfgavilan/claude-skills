# Empareja la voz: levanta SOLO las sílabas dichas bajito (finales de frase) sin tocar lo que ya está fuerte ni subir el ruido.
# Uso: python3 voz_pareja.py entrada.wav salida.wav [max_db=9]     (wav mono 16 bits)
import array, math, sys, wave
E, S = sys.argv[1:3]; MX = float(sys.argv[3]) if len(sys.argv) > 3 else 9
w = wave.open(E); SR = w.getframerate(); X = array.array("h", w.readframes(w.getnframes())); h = SR // 100
db = [10 * math.log10(sum(x * x for x in X[i:i + h]) / h / 32768 ** 2 + 1e-10) for i in range(0, len(X) - h + 1, h)]
fz = sorted(db)[int(len(db) * .85)]                      # nivel de la voz fuerte
n = len(db); niv = [max(db[max(0, i - 2):i + 3]) for i in range(n)]
def g(l):
    d = fz - 4 - l                                       # cuánto le falta a esta sílaba
    if d <= 0: return 0
    x = min(MX, d * .7)
    return x * max(0, min(1, (l - (fz - 26)) / 6))        # por debajo de fz-26 es aire o ruido: no se toca
gs = [g(l) for l in niv]; gs = [sum(gs[max(0, i - 3):i + 4]) / len(gs[max(0, i - 3):i + 4]) for i in range(n)] + [0, 0]
gs[n] = gs[n + 1] = gs[n - 1]; o = array.array("h", bytes(2 * len(X)))
for k, x in enumerate(X):
    i = min(n, k // h); f = (k % h) / h; o[k] = int(max(-32767, min(32767, x * 10 ** ((gs[i] * (1 - f) + gs[min(n + 1, i + 1)] * f) / 20))))
with wave.open(S, "wb") as q: q.setnchannels(1); q.setsampwidth(2); q.setframerate(SR); q.writeframes(o.tobytes())
print("voz fuerte %.1f dB, subida media %.1f dB" % (fz, sum(gs) / len(gs)))
