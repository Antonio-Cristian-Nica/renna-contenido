"""Genera la biblioteca de efectos de sonido de Renna (sintetizados, sin licencias): python3 anim/sfx/generar_sfx.py"""
import numpy as np, wave, os
SR = 48000; D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
def env(n, a=0.005, r=0.2, curva=4):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-curva * np.maximum(0, t - a) / max(r, 1e-4)); return e
def lp(x, f):  # filtro paso bajo de un polo (f puede variar en el tiempo)
    f = np.broadcast_to(f, x.shape); y = np.zeros_like(x); k = 1 - np.exp(-2 * np.pi * f / SR); acc = 0.0
    for i in range(len(x)): acc += k[i] * (x[i] - acc); y[i] = acc
    return y
def hp(x, f): return x - lp(x, f)
def guardar(nombre, x, vol=0.9):
    x = x / (np.abs(x).max() + 1e-9) * vol
    x = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(os.path.join(D, nombre + ".wav"), "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def ruido(seg): return rng.standard_normal(int(SR * seg))
def tono(f, seg, fase=0):
    t = np.arange(int(SR * seg)) / SR; f = np.broadcast_to(f, t.shape); return np.sin(2 * np.pi * np.cumsum(f) / SR + fase)
def estereo_pan(x, desde=-1, hasta=1):
    p = np.linspace(desde, hasta, len(x)); return np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1)

# whoosh (latigazo/transición): ruido filtrado con barrido arriba-abajo y paneo
for nom, seg, f0, f1 in [("whoosh", 0.55, 300, 4500), ("whoosh_corto", 0.32, 500, 6000), ("whoosh_grave", 0.8, 120, 1800)]:
    n = int(SR * seg); t = np.linspace(0, 1, n); f = f0 + (f1 - f0) * np.sin(np.pi * t) ** 2
    x = lp(hp(ruido(seg), 80), f) * np.sin(np.pi * t) ** 1.5
    guardar(nom, estereo_pan(x, -0.7, 0.7), 0.8)
# swoosh de subida (entra algo) y de bajada (sale algo)
n = int(SR * 0.4); t = np.linspace(0, 1, n)
guardar("swoosh_entra", lp(ruido(0.4), 200 + 6000 * t ** 2) * t ** 1.2 * (1 - t) ** 0.3, 0.7)
guardar("swoosh_sale", lp(ruido(0.4), 6000 - 5800 * t ** 0.5) * (1 - t) ** 1.5 * t ** 0.2, 0.7)
# clic (cursor / botón)
x = (tono(2400, 0.04) * 0.5 + lp(ruido(0.04), 5000)) * env(int(SR * 0.04), 0.0005, 0.012, 5); guardar("clic", x, 0.8)
x = (tono(900, 0.06) + 0.4 * tono(1800, 0.06)) * env(int(SR * 0.06), 0.001, 0.02, 5); guardar("toque", x, 0.75)
# pop (aparece etiqueta / tarjeta): tono que cae rápido
n = int(SR * 0.12); f = 900 * np.exp(-np.arange(n) / SR * 18) + 300
guardar("pop", tono(f, 0.12) * env(n, 0.001, 0.05, 4), 0.85)
f = 1400 * np.exp(-np.arange(n) / SR * 22) + 500; guardar("pop_agudo", tono(f, 0.12) * env(n, 0.001, 0.04, 4), 0.8)
# check / acierto: dos notas de campanita (mi-si)
def campana(f, seg=0.6):
    n = int(SR * seg); return (tono(f, seg) + 0.35 * tono(f * 2.01, seg) + 0.15 * tono(f * 3.02, seg)) * env(n, 0.002, 0.25, 4)
a = campana(1318.5, 0.5); b = campana(1975.5, 0.7); x = np.zeros(int(SR * 0.85)); x[:len(a)] += a; x[int(SR * 0.09):int(SR * 0.09) + len(b)] += b
guardar("check", x, 0.6)
guardar("ding", campana(1568, 0.9), 0.55)
# notificación de iOS (dos notas suaves)
a = campana(1046.5, 0.4); b = campana(1568, 0.6); x = np.zeros(int(SR * 0.75)); x[:len(a)] += a; x[int(SR * 0.13):int(SR * 0.13) + len(b)] += b
guardar("notificacion", x, 0.6)
# tecla (escribir): golpe corto de ruido + cuerpo
x = (lp(ruido(0.05), 3500) + 0.6 * tono(320, 0.05)) * env(int(SR * 0.05), 0.0005, 0.012, 5); guardar("tecla", x, 0.6)
# tecleo: ráfaga de 10 teclas irregulares (1,2 s)
x = np.zeros(int(SR * 1.2)); k = guardar
tk = (lp(ruido(0.05), 3500) + 0.6 * tono(320, 0.05)) * env(int(SR * 0.05), 0.0005, 0.012, 5)
p = 0
for i in range(11):
    p += int(SR * (0.07 + 0.06 * rng.random())); g = 0.6 + 0.4 * rng.random()
    if p + len(tk) < len(x): x[p:p + len(tk)] += tk * g
guardar("tecleo", x, 0.6)
# impacto (golpe grave con cola)
n = int(SR * 1.0); f = 110 * np.exp(-np.arange(n) / SR * 6) + 40
x = tono(f, 1.0) * env(n, 0.001, 0.35, 3) + 0.5 * lp(ruido(1.0), 900) * env(n, 0.001, 0.08, 4)
guardar("impacto", x, 0.9)
# riser (subida de tensión, 1,5 s): ruido + tono que suben
n = int(SR * 1.5); t = np.linspace(0, 1, n)
x = lp(ruido(1.5), 300 + 7000 * t ** 2) * t ** 2 + 0.25 * tono(200 + 600 * t ** 2, 1.5) * t ** 2
guardar("riser", x, 0.7)
# brillo / sparkle (aparece el logo): varias campanitas agudas
x = np.zeros(int(SR * 1.2))
for i, f in enumerate([2093, 2637, 3136, 3951, 3136]):
    c = campana(f, 0.6) * 0.6; s = int(SR * 0.06 * i); x[s:s + len(c)] += c
guardar("brillo", x, 0.5)
# tick (contador / reloj)
x = lp(ruido(0.02), 6000) * env(int(SR * 0.02), 0.0003, 0.005, 5) + 0.4 * tono(3000, 0.02) * env(int(SR * 0.02), 0.0003, 0.006, 5)
guardar("tick", x, 0.6)
# glitch / error (algo se rompe)
x = np.zeros(int(SR * 0.35))
for i in range(7):
    s = int(SR * 0.045 * i); seg = tono(rng.choice([180, 240, 2000, 90]), 0.03) * np.sign(tono(37, 0.03))
    x[s:s + len(seg)] += seg * (0.5 + 0.5 * rng.random())
guardar("glitch", lp(x, 3000), 0.6)
print("ok", sorted(f for f in os.listdir(D) if f.endswith(".wav")))

# ── efectos "de meme" (sintetizados, originales) ──
# boom: golpe de bajo enorme con cola larga (zoom dramático)
n = int(SR * 1.8); t = np.arange(n) / SR; f = 75 * np.exp(-t * 2.2) + 38
x = tono(f, 1.8) * env(n, 0.002, 0.9, 2.2) + 0.35 * tono(f * 2, 1.8) * env(n, 0.002, 0.3, 3) + 0.4 * lp(ruido(1.8), 400) * env(n, 0.001, 0.05, 4)
x = np.tanh(x * 2.2); guardar("boom", x, 0.95)
# rasguño: disco que se para en seco (imagen congelada)
n = int(SR * 0.45); t = np.linspace(0, 1, n)
f = 2500 * (1 - t) ** 1.5 + 200
x = lp(ruido(0.45), f) * np.sin(2 * np.pi * np.cumsum(9 + 30 * (1 - t)) / SR) ** 2 + 0.3 * tono(f / 3, 0.45)
guardar("rasguño", x * (1 - t) ** 0.6, 0.85)
# trombón triste: 4 notas que bajan, la última con vibrato
def nota(f, seg, vib=0):
    n = int(SR * seg); t = np.arange(n) / SR; ff = f * (1 + vib * 0.03 * np.sin(2 * np.pi * 5.5 * t)) * (1 - 0.02 * t)
    s = sum(tono(ff * k, seg) / k ** 1.2 for k in range(1, 7)); return lp(s, 2200) * env(n, 0.03, seg * 0.8, 2)
x = np.concatenate([nota(392, 0.32), nota(370, 0.32), nota(349, 0.32), nota(330, 1.1, vib=1)])
guardar("trombon_triste", x, 0.6)
# obturador de cámara (foto / congelado)
x = np.zeros(int(SR * 0.18)); a = lp(ruido(0.03), 6000) * env(int(SR * 0.03), 0.0005, 0.008, 5)
x[:len(a)] += a; x[int(SR * 0.08):int(SR * 0.08) + len(a)] += a * 0.8; guardar("obturador", x, 0.7)
# boing de dibujos (rebote)
n = int(SR * 0.5); t = np.arange(n) / SR; f = 220 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)
guardar("boing", tono(f, 0.5) * env(n, 0.002, 0.25, 3), 0.7)
# tecleo_corto: 8 teclas cada ~0,07 s (0,6 s), para textos que salen palabra a palabra y no deben pisar lo siguiente.
# Usa su propio generador para no cambiar el resto de la biblioteca.
r2 = np.random.default_rng(13); x = np.zeros(int(SR * 0.6))
tk2 = (lp(r2.standard_normal(int(SR * 0.05)), 3500) + 0.6 * tono(320, 0.05)) * env(int(SR * 0.05), 0.0005, 0.012, 5)
for i in range(8):
    p = int(SR * (i * 0.07 + 0.012 * r2.random())); g = 0.65 + 0.35 * r2.random()
    if p + len(tk2) < len(x): x[p:p + len(tk2)] += tk2 * g
guardar("tecleo_corto", x, 0.6)
