"""Pone la pantalla real de Renna en el móvil de un plano generado con la pantalla en verde croma.
   Detecta el verde en cada fotograma, saca las 4 esquinas de la pantalla, deforma la interfaz con perspectiva
   y la mete solo donde hay verde (lo que tape la pantalla, como un dedo, queda por delante).
   uso: python3 componer.py plano.mp4 carpeta_pngs_ui salida.mp4 [desfase_ui_segundos]"""
import sys, os, glob, cv2, numpy as np
clip, uidir, out = sys.argv[1:4]; off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
ui = sorted(glob.glob(os.path.join(uidir, "*.png")))
cap = cv2.VideoCapture(clip); fps = cap.get(cv2.CAP_PROP_FPS) or 24
W, H = int(cap.get(3)), int(cap.get(4))
vw = cv2.VideoWriter(out + ".tmp.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))

def mascara_verde(f):
    b, g, r = [f[:, :, i].astype(np.int16) for i in range(3)]
    m = ((g - np.maximum(r, b)) > 38) & (g > 90)
    return m.astype(np.uint8) * 255

def ordenar(p):
    p = p.reshape(4, 2).astype(np.float32); s = p.sum(1); d = np.diff(p, axis=1).ravel()
    return np.array([p[np.argmin(s)], p[np.argmin(d)], p[np.argmax(s)], p[np.argmax(d)]], np.float32)  # tl, tr, br, bl

def esquinas(m):
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cs: return None
    c = max(cs, key=cv2.contourArea)
    if cv2.contourArea(c) < 1500: return None
    h = cv2.convexHull(c)                       # el casco ignora los mordiscos de un dedo
    for eps in np.linspace(.01, .08, 15):
        a = cv2.approxPolyDP(h, eps * cv2.arcLength(h, True), True)
        if len(a) == 4: return ordenar(a)
    return ordenar(cv2.boxPoints(cv2.minAreaRect(h)))

prev, i = None, 0
while True:
    ok, f = cap.read()
    if not ok: break
    m = mascara_verde(f)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    q = esquinas(m)
    if q is not None:
        prev = q if prev is None else prev * .35 + q * .65          # suavizado entre fotogramas
        k = min(len(ui) - 1, max(0, int((i / fps - off) * 24)))
        u = cv2.imread(ui[k]); uh, uw = u.shape[:2]
        # esquinas redondeadas de la pantalla
        rm = np.zeros((uh, uw), np.uint8); rr = int(uw * .11)
        cv2.rectangle(rm, (rr, 0), (uw - rr, uh), 255, -1); cv2.rectangle(rm, (0, rr), (uw, uh - rr), 255, -1)
        for cx, cy in [(rr, rr), (uw - rr, rr), (rr, uh - rr), (uw - rr, uh - rr)]: cv2.circle(rm, (cx, cy), rr, 255, -1)
        src = np.float32([[0, 0], [uw, 0], [uw, uh], [0, uh]])
        Mx = cv2.getPerspectiveTransform(src, prev)
        uw_ = cv2.warpPerspective(u, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # luz: la pantalla hereda el sombreado del verde (reflejos, zonas más oscuras)
        g = f[:, :, 1].astype(np.float32); gl = cv2.GaussianBlur(g, (0, 0), 6)
        ref = np.median(gl[m > 0]) if (m > 0).any() else 200
        luz = np.clip(gl / max(ref, 1), .7, 1.15)[..., None]
        uw_ = np.clip(uw_.astype(np.float32) * (.75 + .25 * luz), 0, 255)
        zona0 = cv2.warpPerspective(rm, Mx, (W, H))
        bb, gg, rr2 = [f[:, :, i].astype(np.int16) for i in range(3)]
        suave = (((gg - np.maximum(rr2, bb)) > 10) & (zona0 > 0)).astype(np.uint8) * 255   # dentro de la pantalla, clave permisiva (reflejos claros)
        m = cv2.bitwise_or(cv2.bitwise_and(m, cv2.dilate(zona0, np.ones((17, 17), np.uint8))), suave)
        alfa = cv2.dilate(m, np.ones((3, 3), np.uint8)); alfa = cv2.GaussianBlur(alfa, (0, 0), 1.2).astype(np.float32) / 255
        zona = cv2.dilate(zona0, np.ones((17, 17), np.uint8))
        alfa *= zona.astype(np.float32) / 255                     # solo dentro de la pantalla detectada (no la taza verde)
        alfa = alfa[..., None]
        f = (f.astype(np.float32) * (1 - alfa) + uw_ * alfa)
        # quitar el halo verde que quede alrededor
        f = np.clip(f, 0, 255).astype(np.uint8)
    # despill global: en estos planos no hay nada verde de verdad, así que el reflejo verde de la pantalla (en tazas, manos…) se neutraliza
    fi = f.astype(np.int16); lim = np.maximum(fi[..., 0], fi[..., 2]) + 6
    fi[..., 1] = np.minimum(fi[..., 1], lim); f = np.clip(fi, 0, 255).astype(np.uint8)
    vw.write(f); i += 1
vw.release()
os.system(f'ffmpeg -v error -y -i "{out}.tmp.mp4" -c:v libx264 -crf 17 -pix_fmt yuv420p "{out}" && rm "{out}.tmp.mp4"')
print("ok", i, "fotogramas")
