"""Prepara una voz (mp3/wav de ElevenLabs) para un episodio con Punto.
uso:  python3 anim/voz.py <voz.mp3|carpeta/voz.mp3> <carpeta_del_episodio> [--nombre voz_ep01]
Hace tres cosas:
  1. copia la voz a anim/sfx/<nombre>.wav (48 kHz) para poder ponerla en window.SFX = [{ t: 0, s: "<nombre>", v: 1 }]
     (y una copia en la carpeta del episodio, voz.mp3, que es la que se guarda en el repo y la que usa el render con s: "voz")
  2. escribe <carpeta>/voz.json  -> { fps: 60, a: [amplitud 0..1 por fotograma] }   para el lipsync: P.frame(t, amp(t))
  3. imprime las frases detectadas (silencios > 0,18 s) con su inicio y fin, para atar gestos y subtítulos a la voz
"""
import sys, os, json, subprocess, numpy as np
args = [a for a in sys.argv[1:] if not a.startswith("--")]
nombre = sys.argv[sys.argv.index("--nombre") + 1] if "--nombre" in sys.argv else None
src, carpeta = args[0], args[1]
nombre = nombre or "voz_" + os.path.basename(os.path.normpath(carpeta))
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dst = os.path.join(RAIZ, "anim", "sfx", nombre + ".wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ar", "48000", "-ac", "2", dst], check=True)
destino = os.path.join(carpeta, "voz.mp3")
if os.path.abspath(src) != os.path.abspath(destino):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ar", "48000", "-ac", "2", "-b:a", "192k", destino], check=True)
pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
FPS, SR = 60, 16000; hop = SR // FPS
n = len(x) // hop
rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
ref = np.percentile(rms[rms > 0.005], 95) if (rms > 0.005).any() else 1
a = np.clip(rms / ref, 0, 1)
a = np.convolve(a, [0.25, 0.5, 0.25], "same")          # suaviza un poco (la boca no tiembla)
a[a < 0.06] = 0
json.dump({"fps": FPS, "dur": round(len(x) / SR, 3), "a": [round(float(v), 3) for v in a]}, open(os.path.join(carpeta, "voz.json"), "w"))
# frases: tramos con voz separados por silencios de más de 0,18 s
voz = a > 0.08; frases = []; i = 0
while i < n:
    if voz[i]:
        j = i
        while j < n and (voz[j] or (j + 11 < n and voz[j:j + 11].any())): j += 1
        frases.append((i / FPS, j / FPS)); i = j
    else: i += 1
print(f"voz {len(x)/SR:.2f} s -> {dst}")
for k, (s, e) in enumerate(frases): print(f"{k:2d}  {s:6.2f} - {e:6.2f}")
