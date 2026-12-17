"""Banda sonora original de «El pasillo» (sintetizada). Genera banda.wav sincronizada con el montaje.
   Tiempos del montaje: tramo1 0–9.04 · tramo2 9.04–17.08 · app 17.08–22.08 · tramo3 22.08–34.13 · espera hasta 35.63"""
import numpy as np, wave, os
from scipy import signal

SR = 48000; DUR = 35.625; N = int(SR * DUR)
T2, APP, T3, FIN = 9.0417, 17.0833, 22.0833, 30.6
rng = np.random.default_rng(347)
D = os.path.dirname(os.path.abspath(__file__))
seco = np.zeros((N, 2)); envio = np.zeros((N, 2))

def t_(s): return np.arange(int(SR * s)) / SR
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def filtro(x, tipo, f, o=2): return signal.sosfilt(signal.butter(o, f, btype=tipo, fs=SR, output="sos"), x, axis=0)
def saw(f, s): t = t_(s); f = np.broadcast_to(f, t.shape); return 2 * ((np.cumsum(f) / SR) % 1) - 1
def seno(f, s, ph=0.0): t = t_(s); f = np.broadcast_to(f, t.shape); return np.sin(2 * np.pi * np.cumsum(f) / SR + ph)
def env(s, a, r, h=0.0):
    t = t_(s); e = np.minimum(1, t / max(a, 1e-4)); return e * np.where(t > a + h, np.exp(-(t - a - h) / max(r, 1e-4)), 1)
def est(x, d=600): return np.stack([x, np.roll(x, d)], 1)
def pon(x, t0, v=1.0, rev=.3):
    x = est(x, 0) if x.ndim == 1 else x
    i = int(t0 * SR); j = min(N, i + len(x))
    if j > i: seco[i:j] += x[:j - i] * v; envio[i:j] += x[:j - i] * v * rev
def ruido(s): return rng.standard_normal(int(SR * s))
def boom(s=2.0, f0=110, f1=34, r=.5):
    t = t_(s); return seno(f1 + (f0 - f1) * np.exp(-t * 6), s) * env(s, .002, .6) + filtro(ruido(s), "low", 900) * env(s, .001, .1) * r
def subida(s, curva=3, lo=300, hi=8000):
    k = t_(s) / s; return filtro(ruido(s), "band", [lo, hi]) * k ** curva

# ── 1. NOCHE (0 → APP): dron que inquieta, vibraciones, susurros del pasillo, latidos ──
s = APP; t = t_(s)
dron = sum(saw(hz(n) * (1 + d), s) for n, d in [(31, 0), (31, .005), (38, -.004), (43, .003)]) / 4
k = (t / s) ** 1.4
dron = filtro(dron, "low", 160, 4) * (1 - k) + filtro(dron, "low", 700, 4) * k
dron *= np.minimum(1, t / 2.5) * (.5 + .5 * k)
pon(est(dron, 400), 0, .5, .2)
aire = filtro(ruido(s), "band", [2500, 7000]) * .06 * np.minimum(1, t / 3)
pon(est(aire, 1500), 0, .6, .6)
def vibra():  # zumbido de móvil sobre la mesilla
    s = .45; t = t_(s); return seno(170, s) * (np.sin(2 * np.pi * 34 * t) > 0) * env(s, .01, .12, .25) * .6
for x in (1.2, 1.75, 3.6, 4.15): pon(vibra(), x, .5, .15)
# susurros: ruido formántico con trémolo, cuando se abre el pasillo
for x in np.arange(5.6, APP - .6, .55):
    s = 1.3; w = filtro(ruido(s), "band", [rng.uniform(900, 1500), rng.uniform(2600, 4200)]) * env(s, .35, .35) * (.6 + .4 * np.sin(2 * np.pi * rng.uniform(5, 9) * t_(s)))
    pon(est(w, int(rng.uniform(200, 2000))), x, .22, .8)
# parpadeos eléctricos de las puertas
for x in rng.uniform(6.5, APP - .5, 14):
    s = .12; pon(filtro(ruido(s), "high", 3000) * env(s, .001, .025) * (np.sin(2 * np.pi * 120 * t_(s)) > 0), x, .25, .5)
# latido que se acelera
x, paso = 11.0, .95
while x < APP - .4:
    s = .3; lat = seno(50 + 35 * np.exp(-t_(s) * 28), s) * env(s, .003, .08)
    pon(lat, x, .95, .1); pon(lat * .7, x + .24, .95, .1); x += paso; paso = max(.5, paso * .9)
pon(boom(1.8, 100, 36, .2), T2, .35, .4)                               # paso al pasillo
pon(est(subida(1.2, 3.5), 500), APP - 1.2, .55, .4)                    # aspiración hacia la pantalla

# ── 2. DENTRO DE LA APP: corte limpio, pad cálido y sonidos de interfaz ──
s = 5.4; t = t_(s)
pad = sum(saw(hz(n) * (1 + d), s) for n in (57, 64, 69, 72) for d in (-.004, .004)) / 8
pad = filtro(pad, "low", 1400) * env(s, .25, .6, 4.2)
pon(est(pad, 900), APP, .28, .6)
pon(seno(hz(93), .8) * env(.8, .002, .25), APP + .05, .2, .7)        # «ping» al entrar
def pop(f=1800):
    s = .09; return (seno(f, s) * env(s, .001, .02) + filtro(ruido(s), "high", 4000) * env(s, .0005, .006) * .3)
for i in range(5): pon(pop(1500 + i * 150), APP + .25 + i * .19 + .55, .35, .25)   # bloques que aterrizan
for i in range(4): pon(pop(2400), APP + 1.4 + i * .19, .18, .3)                     # etiquetas
pon(est(filtro(ruido(.45), "band", [500, 5000]) * np.hanning(int(SR * .45)), 300), APP + 2.3, .22, .3)  # sube la hoja
pon(pop(1100), APP + 3.3, .4, .2)                                      # interruptor «Después»
pon(est(subida(.9, 2.5), 400), T3 - .9, .45, .4)

# ── 3. AMANECE: las puertas se cierran, la luz entra y todo se abre ──
pon(est(subida(.6, .5)[::-1], 400), T3, .4, .5)                         # salida de la pantalla (barrido invertido)
for i, x in enumerate([1.5, 2.1, 2.7, 3.25, 3.8, 4.3]):                # portazos suaves + destello teal
    pon(boom(.9, 140, 55, .35), T3 + x, .5 - i * .03, .3)
    pon(seno(hz(84 + i * 2), .9) * env(.9, .002, .3), T3 + x + .03, .07, .7)
# acordes cálidos que crecen hacia la ventana (Am → F → C → G, y Fmaj9 final)
ACORDES = [((45, 57, 60, 64), T3 + 2.0, 2.6), ((41, 53, 57, 60), T3 + 4.6, 1.9), ((48, 55, 60, 64, 67), T3 + 6.5, 3.0)]
for notas, x, s in ACORDES:
    t = t_(s + 2); c = sum(saw(hz(n) * (1 + d), s + 2) for n in notas for d in (-.003, .003)) / (2 * len(notas))
    pon(est(filtro(c, "low", 1800) * env(s + 2, .5, 1.0, s - .5), 1100), x, .3, .6)
pon(boom(2.6, 80, 30, .6), T3 + 5.5, .6, .5)                           # cruzar la ventana
for j, n in enumerate([72, 76, 79, 84, 79, 76, 81, 84]):               # arpegio tipo piano al amanecer
    s = 1.6; f = hz(n); x = (seno(f, s) + .4 * seno(2 * f, s) + .15 * seno(3 * f, s) * env(s, .001, .08)) * env(s, .003, .6)
    pon(x, T3 + 5.6 + j * .32, .12, .6)
s = DUR - (T3 + 8.5); t = t_(s)
fin = sum(seno(hz(n), s) + .25 * seno(hz(n) * 2.003, s) for n in (41, 53, 57, 60, 64, 67, 72)) / 7
pon(est(fin * env(s, .8, 2.5, 2.0), 1500), T3 + 8.5, .45, .7)
for n, d in ((88, 0), (95, .1)):                                       # campanita de la marca
    s = 2.5; f = hz(n); pon((seno(f, s) + .35 * seno(f * 2.76, s) * env(s, .001, .2)) * env(s, .002, .8), FIN + .35 + d, .18, .7)

# ── reverb de sala y master ──
L = int(SR * 3.0); tr = np.arange(L) / SR
ir = np.stack([rng.standard_normal(L), rng.standard_normal(L)], 1) * np.exp(-tr / .7)[:, None]
ir = filtro(ir, "low", 7000); ir /= np.sqrt((ir ** 2).sum(0))
rev = np.stack([signal.fftconvolve(envio[:, c], ir[:, c])[:N] for c in range(2)], 1)
mezcla = filtro(seco + rev * .55, "high", 28)
mezcla = np.tanh(mezcla * 1.3) / np.tanh(1.3)
mezcla *= 10 ** (-1 / 20) / np.abs(mezcla).max()
with wave.open(os.path.join(D, "banda.wav"), "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mezcla, -1, 1) * 32767).astype(np.int16).tobytes())
print("banda.wav", DUR, "s")
