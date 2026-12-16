"""Banda sonora original de «86.400» (sintetizada, sin licencias). Genera banda.wav (30 s, 48 kHz, estéreo).
   Los tiempos son los mismos que T en escena.html.
   uso: python3 anim/biblioteca/cine-86400/score.py"""
import numpy as np, wave, os
from scipy import signal

SR = 48000; DUR = 30.0; N = int(SR * DUR)
S2, S3, S3b, NEGRO, DROP, COLAPSO, LOGO = 4.0, 9.0, 11.2, 13.5, 16.5, 23.5, 26.4
FLASH = COLAPSO + 1.95
rng = np.random.default_rng(86400)
D = os.path.dirname(os.path.abspath(__file__))

seco = np.zeros((N, 2)); envio = np.zeros((N, 2))   # pista seca y envío a reverb

def t_(seg): return np.arange(int(SR * seg)) / SR
def hz(nota):  # nota midi -> Hz
    return 440 * 2 ** ((nota - 69) / 12)
def filtro(x, tipo, f, orden=2):
    sos = signal.butter(orden, f, btype=tipo, fs=SR, output="sos"); return signal.sosfilt(sos, x, axis=0)
def saw(f, seg, fase=0.0):
    t = t_(seg); f = np.broadcast_to(f, t.shape); ph = np.cumsum(f) / SR + fase; return 2 * (ph % 1) - 1
def seno(f, seg, fase=0.0):
    t = t_(seg); f = np.broadcast_to(f, t.shape); return np.sin(2 * np.pi * np.cumsum(f) / SR + fase)
def env(seg, a, r, sostener=0.0):
    t = t_(seg); e = np.minimum(1, t / max(a, 1e-4)); return e * np.where(t > a + sostener, np.exp(-(t - a - sostener) / max(r, 1e-4)), 1)
def pan(x, p=0.0):
    x = np.asarray(x); return np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414
def poner(x, t0, v=1.0, rev=0.25, p=0.0):
    x = pan(x, p) if x.ndim == 1 else x
    i = int(t0 * SR); j = min(N, i + len(x));
    if j <= i: return
    seco[i:j] += x[: j - i] * v; envio[i:j] += x[: j - i] * v * rev

# ── 1. dron grave que se abre (0 → NEGRO) ──
seg = NEGRO; t = t_(seg)
dron = sum(saw(hz(n) * (1 + d), seg, fase=k * .3) for k, (n, d) in enumerate([(33, 0), (33, .004), (40, -.003), (45, .002)])) / 4
oscuro, claro = filtro(dron, "low", 180, 4), filtro(dron, "low", 900, 4)
k = (t / seg) ** 1.6
dron = (oscuro * (1 - k) + claro * k) * np.minimum(1, t / 3.0) * (0.55 + 0.45 * k)
dron[-int(SR * .02):] *= np.linspace(1, 0, int(SR * .02))       # corte seco al negro
poner(dron, 0, 0.55, rev=0.15)
# aire: ruido muy filtrado + armónicos altos con trémolo
aire = filtro(rng.standard_normal(len(t)), "band", [3000, 8000]) * 0.08 + (seno(hz(81), seg) + 0.6 * seno(hz(88), seg)) * 0.05 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * t))
aire *= np.minimum(1, t / 2.5); aire[-int(SR * .02):] *= np.linspace(1, 0, int(SR * .02))
poner(np.stack([aire, np.roll(aire, 900)], 1), 0, 0.5, rev=0.6)

# ── 2. reloj: tic-tac; después del corte al suelo se acelera ──
def tic(agudo):
    seg = .06; x = filtro(rng.standard_normal(int(SR * seg)), "high", 2500) * env(seg, .0005, .004) * .6
    x += seno(3300 if agudo else 2600, seg) * env(seg, .0005, .018) * .7 + seno(1150 if agudo else 900, seg) * env(seg, .001, .03) * .35
    return x
ticks = [round(x, 3) for x in np.arange(0.5, 4.6, 0.5)] + [round(4.6 + i * .5, 3) for i in range(9)]
tt, paso = S3, 0.45
while tt < NEGRO - 0.06:
    ticks.append(tt); tt += paso; paso = max(0.045, paso * 0.86)
for i, x in enumerate(ticks):
    v = 0.28 if x < 4.6 else (0.5 if x < S3 else 0.55)
    poner(tic(i % 2 == 0), x, v, rev=0.35, p=(0.25 if i % 2 else -0.25))

# ── 3. arena: siseo granular (más fuerte en los planos de suelo) ──
seg = NEGRO; t = t_(seg); granos = np.zeros(len(t))
for _ in range(2600):
    c = int(rng.uniform(0, seg - .02) * SR); L = int(SR * rng.uniform(.002, .008)); granos[c:c + L] += rng.standard_normal(L) * rng.uniform(.2, 1) * np.hanning(L)
granos = filtro(granos, "band", [1800, 9000]) * (0.18 + 0.55 * ((t > S3) & (t < NEGRO)))
granos[-int(SR * .02):] *= np.linspace(1, 0, int(SR * .02))
poner(np.stack([granos, np.roll(granos, 2400)], 1), 0, 0.35, rev=0.3)

# ── 4. golpes: transición al plano 2, impactos al suelo ──
def boom(seg=2.2, f0=110, f1=34, ruido=.5):
    t = t_(seg); f = f1 + (f0 - f1) * np.exp(-t * 6)
    x = seno(f, seg) * env(seg, .002, .7) + filtro(rng.standard_normal(len(t)), "low", 900) * env(seg, .001, .12) * ruido
    return x
def swell(seg, f0=300, f1=6000, curva=3):  # subida de ruido que acaba de golpe
    t = t_(seg); k = t / seg; x = filtro(rng.standard_normal(len(t)), "band", [200, 9000]) * k ** curva
    sos = signal.butter(2, 1200, btype="low", fs=SR, output="sos"); return x
poner(swell(1.1), S2 - 1.1, 0.12, rev=0.5)
poner(boom(2.0, 90, 38, .25), S2, 0.45, rev=0.4)
poner(boom(2.6, 140, 32, .8), S3, 0.85, rev=0.45)
poner(boom(2.4, 130, 30, .7), S3b, 0.75, rev=0.45)

# ── 5. el negro: silencio, latidos y una aspiración hacia el DROP ──
def latido():
    seg = .35; t = t_(seg); return seno(48 + 40 * np.exp(-t * 30), seg) * env(seg, .003, .09)
for x in (14.0, 14.27, 15.05, 15.32):
    poner(latido(), x, 0.9, rev=0.1)
seg = DROP - 15.3; t = t_(seg); k = t / seg
asp = filtro(rng.standard_normal(len(t)), "band", [300, 7000]) * k ** 3.2 * 0.5 + seno(hz(57) * (1 + k * .5), seg) * k ** 4 * 0.25
poner(np.stack([asp, np.roll(asp, 700)], 1), 15.3, 0.6, rev=0.5)

# ── 6. DROP: braam + subgrave + platillo invertido de cola ──
seg = 4.5; t = t_(seg)
braam = sum(saw(hz(n) * (1 + d), seg) for n, d in [(33, 0), (33, .006), (45, -.004), (40, .003), (48, .005), (57, -.002)]) / 6
corte = 180 + 2600 * np.exp(-((t - .18) / .5) ** 2) * (t < 2) + 500 * np.exp(-t * .8)
# filtro variable: mezcla de tres versiones según el corte
b1, b2, b3 = filtro(braam, "low", 250, 4), filtro(braam, "low", 900, 4), filtro(braam, "low", 2600, 4)
w = np.clip((corte - 250) / (2600 - 250), 0, 1)
braam = np.where(w < .3, b1 * (1 - w / .3) + b2 * (w / .3), b2 * (1 - (w - .3) / .7) + b3 * ((w - .3) / .7))
braam *= env(seg, .015, 1.6, .25)
poner(np.stack([braam, np.roll(braam, 300)], 1), DROP, 0.9, rev=0.35)
poner(boom(3.0, 70, 28, .9), DROP, 1.0, rev=0.3)
lava = filtro(rng.standard_normal(int(SR * 3)), "high", 4000) * env(3, .005, .9)
poner(np.stack([lava, np.roll(lava, 500)], 1), DROP, 0.18, rev=0.7)

# ── 7. el día se ordena: acordes, pulso y arpegio (Am – F – C – G) ──
ACORDES = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
DURA = (COLAPSO - DROP) / 4; BEAT = DURA / 7   # 7 corcheas por acorde, ~ 4 s/compás
for i, ac in enumerate(ACORDES):
    t0 = DROP + i * DURA; seg = DURA + 1.2; t = t_(seg)
    pad = sum(saw(hz(n - 12) * (1 + d), seg) for n in ac for d in (-.004, .004)) / 6
    pad = filtro(pad, "low", 700 + 500 * i, 2) * env(seg, .6, .7, DURA - .6)
    poner(np.stack([pad, np.roll(pad, 1100)], 1), t0, 0.32 + .05 * i, rev=0.6)
    for j in range(7):                                   # bajo pulsante
        seg2 = BEAT * .95; x = saw(hz(ac[0] - 24), seg2); x = filtro(x, "low", 380, 2) * env(seg2, .004, .12)
        poner(x, t0 + j * BEAT + (0.55 if i == 0 else 0), 0.35 * (0.6 + .4 * (i / 3)), rev=0.1)
    notas = [ac[0] + 12, ac[1] + 12, ac[2] + 12, ac[1] + 24, ac[2] + 12, ac[1] + 12, ac[0] + 24]
    for j, n in enumerate(notas):                        # arpegio tipo piano
        if i == 0 and j < 3: continue
        seg2 = 1.4; f = hz(n); x = (seno(f, seg2) + .45 * seno(2 * f, seg2) + .2 * seno(3 * f, seg2) * env(seg2, .001, .08)) * env(seg2, .003, .45)
        poner(x, t0 + j * BEAT, 0.16, rev=0.55, p=(-.35 if j % 2 else .35))
# toms en la segunda mitad
for k in range(14):
    x0 = DROP + 2 * DURA + k * BEAT
    if k % 2 == 0: poner(boom(.6, 160, 60, .4), x0, 0.35 if k % 4 == 0 else .22, rev=0.2)
# subida hacia el colapso
seg = 2.2; t = t_(seg); k = t / seg
sube = filtro(rng.standard_normal(len(t)), "band", [500, 9000]) * k ** 2.5 * .45 + seno(hz(69) * (1 + 1.0 * k ** 2), seg) * k ** 2 * .18
poner(np.stack([sube, np.roll(sube, 500)], 1), COLAPSO - seg, 0.55, rev=0.4)

# ── 8. colapso: todo se aspira hacia el centro y estalla en el logo ──
seg = FLASH - COLAPSO; t = t_(seg); k = t / seg
aspira = filtro(rng.standard_normal(len(t)), "band", [200, 6000]) * k ** 4 * .7 + seno(hz(45) * (1 + 2 * k ** 3), seg) * k ** 3 * .3
poner(np.stack([aspira, np.roll(aspira, 900)], 1), COLAPSO, 0.55, rev=0.5)
poner(boom(3.5, 90, 30, .9), FLASH, 1.0, rev=0.5)
seg = DUR - FLASH; t = t_(seg)
final = sum((seno(hz(n), seg) + .3 * seno(hz(n) * 2.003, seg)) for n in (41, 53, 57, 60, 64, 67, 72)) / 7   # Fmaj9 abierto
final *= env(seg, .05, 2.5, 1.2) * (1 + .08 * np.sin(2 * np.pi * 4.5 * t))
poner(np.stack([final, np.roll(final, 1500)], 1), FLASH, 0.5, rev=0.7)
brillo = filtro(rng.standard_normal(len(t)), "high", 6000) * env(seg, .01, 1.5) * .25
poner(np.stack([brillo, np.roll(brillo, 400)], 1), FLASH, 0.3, rev=0.8)
# campanita del punto teal al aparecer la marca
seg = 2.5; t = t_(seg)
for n, d in ((88, 0), (95, .09)):
    f = hz(n); x = (seno(f, seg) + .4 * seno(f * 2.76, seg) * env(seg, .001, .2) + .2 * seno(f * 5.4, seg) * env(seg, .001, .08)) * env(seg, .002, .7)
    poner(x, LOGO + d, 0.22, rev=0.7, p=.2)

# ── reverb de sala grande (convolución con cola de ruido que decae) ──
L = int(SR * 3.2); tr = np.arange(L) / SR
ir = np.stack([rng.standard_normal(L), rng.standard_normal(L)], 1) * np.exp(-tr / 0.75)[:, None]
ir = filtro(ir, "low", 7000); ir[: int(SR * .02)] *= np.linspace(0, 1, int(SR * .02))[:, None]
ir /= np.sqrt((ir ** 2).sum(0))
rev = np.stack([signal.fftconvolve(envio[:, c], ir[:, c])[:N] for c in range(2)], 1)
# en el negro, la reverb también se corta (el silencio tiene que ser silencio)
corte = np.ones(N); a, b = int(NEGRO * SR), int(13.95 * SR); corte[a:b] = np.linspace(1, 0, b - a) ** 4; corte[b:int(15.2 * SR)] = 0
corte[int(15.2 * SR):int(DROP * SR)] = np.linspace(0, 1, int(DROP * SR) - int(15.2 * SR))
mezcla = seco + rev * 0.55 * corte[:, None]
mezcla = filtro(mezcla, "high", 28)
# compresión suave (tanh) y normalizado a -1 dB
mezcla = np.tanh(mezcla * 1.3) / np.tanh(1.3)
mezcla *= 10 ** (-1 / 20) / np.abs(mezcla).max()
with wave.open(os.path.join(D, "banda.wav"), "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mezcla, -1, 1) * 32767).astype(np.int16).tobytes())
print("banda.wav", round(len(mezcla) / SR, 2), "s")
