"""Pone la pantalla real de Renna en el móvil de un plano generado con la pantalla en verde croma.

   Para que no se note:
   1. Esquinas precisas: se ajusta una recta a cada lado del borde verde y se cortan entre sí (sub-píxel),
      y se suavizan entre fotogramas con un filtro que no se retrasa en los movimientos rápidos.
   2. Desenfoque igual que el plano: se mide lo suave que es el borde del verde (foco) y cuánto se mueven
      las esquinas (movimiento) y se aplica ese desenfoque y ese «motion blur» a la interfaz.
   3. Luz y reflejos del plano: la interfaz hereda el sombreado del verde y los reflejos blancos del cristal.
   4. Clave suave: el borde se funde con transparencia parcial; lo que tape la pantalla (un dedo) queda delante.
   5. Despill: se quita el reflejo verde que la pantalla deja en manos, tazas, etc.

   uso: python3 componer.py plano.mp4 carpeta_pngs_ui salida.mp4 [desfase_ui_segundos] [velocidad_ui]"""
import sys, os, glob, cv2, numpy as np

clip, uidir, out = sys.argv[1:4]
off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
vel = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
ui = sorted(glob.glob(os.path.join(uidir, "*.png")))
cap = cv2.VideoCapture(clip); fps = cap.get(cv2.CAP_PROP_FPS) or 24
W, H = int(cap.get(3)), int(cap.get(4))
tmp = out + ".tmp.mp4"
vw = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))

def verdor(f):                                   # cuánto «más verde que rojo/azul» es cada píxel
    f = f.astype(np.int16); return f[..., 1] - np.maximum(f[..., 0], f[..., 2])

def ordenar(p):
    p = np.asarray(p, np.float32).reshape(4, 2); s = p.sum(1); d = np.diff(p, axis=1).ravel()
    return np.array([p[np.argmin(s)], p[np.argmin(d)], p[np.argmax(s)], p[np.argmax(d)]], np.float32)

def corte(l1, l2):
    (vx1, vy1, x1, y1), (vx2, vy2, x2, y2) = l1, l2
    A = np.array([[vx1, -vx2], [vy1, -vy2]]); b = np.array([x2 - x1, y2 - y1])
    if abs(np.linalg.det(A)) < 1e-6: return None
    t = np.linalg.solve(A, b)[0]; return np.array([x1 + vx1 * t, y1 + vy1 * t], np.float32)

def esquinas(m):
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs: return None
    c = max(cs, key=cv2.contourArea)
    if cv2.contourArea(c) < 1500: return None
    h = cv2.convexHull(c)
    q = None
    for eps in np.linspace(.01, .08, 15):
        a = cv2.approxPolyDP(h, eps * cv2.arcLength(h, True), True)
        if len(a) == 4: q = ordenar(a); break
    if q is None: q = ordenar(cv2.boxPoints(cv2.minAreaRect(h)))
    # afinado: recta por los puntos del casco cercanos a cada lado (sin las esquinas redondeadas)
    pts = cv2.convexHull(c, returnPoints=True).reshape(-1, 2).astype(np.float32)
    dense = []
    for i in range(len(pts)):                         # densificar el casco para tener puntos en cada lado
        a, b = pts[i], pts[(i + 1) % len(pts)]; n = max(2, int(np.linalg.norm(b - a) / 4))
        dense.append(np.linspace(a, b, n, endpoint=False))
    dense = np.concatenate(dense)
    lineas = []
    for i in range(4):
        a, b = q[i], q[(i + 1) % 4]; ab = b - a; L = np.linalg.norm(ab) + 1e-6; u = ab / L; nrm = np.array([-u[1], u[0]])
        rel = dense - a; t = rel @ u; d = np.abs(rel @ nrm)
        sel = dense[(t > .15 * L) & (t < .85 * L) & (d < max(6, .03 * L))]
        if len(sel) < 6: return q
        lineas.append(cv2.fitLine(sel, cv2.DIST_HUBER, 0, .01, .01).ravel())
    r = [corte(lineas[i - 1], lineas[i]) for i in range(4)]   # esquina i = lado anterior ∩ lado i
    if any(x is None for x in r): return q
    r = np.array(r, np.float32)
    return r if np.all(np.linalg.norm(r - q, axis=1) < 40) else q

def mascara_redondeada(uw, uh, frac=.11):
    rm = np.zeros((uh, uw), np.uint8); rr = int(uw * frac)
    cv2.rectangle(rm, (rr, 0), (uw - rr, uh), 255, -1); cv2.rectangle(rm, (0, rr), (uw, uh - rr), 255, -1)
    for cx, cy in [(rr, rr), (uw - rr, rr), (rr, uh - rr), (uw - rr, uh - rr)]: cv2.circle(rm, (cx, cy), rr, 255, -1)
    return rm

def desenfoque_movimiento(img, dx, dy):
    L = float(np.hypot(dx, dy))
    if L < 1.5: return img
    L = min(L, 40); k = int(np.ceil(L)) | 1
    ker = np.zeros((k, k), np.float32); c = k // 2; ang = np.arctan2(dy, dx)
    for s in np.linspace(-L / 2, L / 2, int(L * 2) + 1):
        x, y = int(round(c + s * np.cos(ang))), int(round(c + s * np.sin(ang)))
        if 0 <= x < k and 0 <= y < k: ker[y, x] = 1
    return cv2.filter2D(img, -1, ker / ker.sum())

def lado_en_borde(a, b, tol=5):
    """True si el lado a-b está pegado a un borde de la imagen (la pantalla continúa fuera de cuadro)."""
    for eje, lim in ((0, 0), (0, W - 1), (1, 0), (1, H - 1)):
        if abs(a[eje] - lim) < tol and abs(b[eje] - lim) < tol: return True
    return False

def completar(q, ref):
    """Si un lado de la pantalla está cortado por el borde del encuadre, reconstruye sus dos esquinas
       prolongando los lados contiguos con la proporción (lado / lado opuesto) del último fotograma completo."""
    cortados = [s for s in range(4) if lado_en_borde(q[s], q[(s + 1) % 4])]
    if not cortados or ref is None: return q, not cortados
    if len(cortados) > 1:                               # demasiado fuera de cuadro: mover el último completo
        return ref + (q.mean(0) - ref.mean(0)), False
    s = cortados[0]; a, b, c, d = s, (s + 1) % 4, (s + 2) % 4, (s + 3) % 4   # lado cortado a-b, opuesto c-d
    r = q.copy()
    opuesto_ahora = np.linalg.norm(q[c] - q[d]); opuesto_ref = np.linalg.norm(ref[c] - ref[d]) + 1e-6
    for esq, vecina in ((a, d), (b, c)):                # la esquina cortada está en la recta vecina→esquina
        u = q[esq] - q[vecina]; u /= (np.linalg.norm(u) + 1e-6)
        largo = np.linalg.norm(ref[esq] - ref[vecina]) / opuesto_ref * opuesto_ahora
        r[esq] = q[vecina] + u * largo
    return r, False

prev, vprev, i = None, np.zeros((4, 2), np.float32), 0
ultimo_completo = None
rm_cache = {}
while True:
    ok, f = cap.read()
    if not ok: break
    v = verdor(f)
    m = ((v > 38) & (f[..., 1] > 90)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    q = esquinas(m)
    out_f = f.astype(np.float32)
    if q is not None:
        q, completo = completar(q, ultimo_completo)
        if completo: ultimo_completo = q.copy()
        # suavizado adaptativo: casi sin filtro en movimientos rápidos, más filtro cuando el móvil está quieto
        if prev is None: prev = q
        mov = np.linalg.norm(q - prev, axis=1).mean()
        a = np.clip(.45 + mov / 25, .45, 1.0)
        nuevo = prev + (q - prev) * a
        vel_px = (nuevo - prev).mean(0)
        prev = nuevo
        k = min(len(ui) - 1, max(0, int(((i / fps) - off) * 24 * vel)))
        u = cv2.imread(ui[k]); uh, uw = u.shape[:2]
        if (uw, uh) not in rm_cache: rm_cache[(uw, uh)] = mascara_redondeada(uw, uh)
        src = np.float32([[0, 0], [uw, 0], [uw, uh], [0, uh]])
        Mx = cv2.getPerspectiveTransform(src, prev)
        uiw = cv2.warpPerspective(u, Mx, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        zona0 = cv2.warpPerspective(rm_cache[(uw, uh)], Mx, (W, H))

        # 1) foco: ancho del borde suave del verde (píxeles a medio camino entre verde y no verde)
        suave = np.clip((v.astype(np.float32) - 8) / 40, 0, 1)
        borde = cv2.morphologyEx(m, cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8)) > 0
        parcial = ((suave > .08) & (suave < .92) & borde).sum()
        perim = max(1.0, cv2.arcLength(prev.reshape(-1, 1, 2), True))
        ancho = parcial / perim                       # px de transición (≈1 si está nítido)
        sigma = float(np.clip((ancho - 1.2) * .9, 0, 7))
        if sigma > .3: uiw = cv2.GaussianBlur(uiw, (0, 0), sigma)
        # 2) movimiento: obturador de 180° → la mitad del desplazamiento por fotograma
        uiw = desenfoque_movimiento(uiw, vel_px[0] * .5, vel_px[1] * .5)

        # 3) luz del plano: sombreado del verde + reflejos blancos del cristal
        dentro = (m > 0) & (zona0 > 0)
        if dentro.sum() > 200:
            g = cv2.GaussianBlur(f[..., 1].astype(np.float32), (0, 0), 5)
            ref = np.median(g[dentro]); luz = np.clip(g / max(ref, 1), .6, 1.2)
            uiw *= (.72 + .28 * luz)[..., None]
            blanco = np.minimum(f[..., 0], f[..., 2]).astype(np.float32)   # un reflejo blanco sube rojo y azul a la vez
            bref = np.median(blanco[dentro])
            brillo = np.clip((cv2.GaussianBlur(blanco, (0, 0), 3) - bref - 10) / 120, 0, 1)
            uiw = uiw + (255 - uiw) * (brillo * .75)[..., None]              # mezcla «pantalla»: reflejo sobre el cristal

        # 4) clave suave dentro de la pantalla
        zona = cv2.dilate(zona0, np.ones((17, 17), np.uint8)) > 0
        alfa = np.where(zona, suave, 0).astype(np.float32)
        alfa = np.maximum(alfa, cv2.dilate((m > 0).astype(np.float32), np.ones((3, 3), np.uint8)) * zona)
        alfa = cv2.GaussianBlur(alfa, (0, 0), .9)[..., None]
        out_f = out_f * (1 - alfa) + uiw * alfa
    # 5) despill global
    lim = np.maximum(out_f[..., 0], out_f[..., 2]) + 6
    out_f[..., 1] = np.minimum(out_f[..., 1], lim)
    vw.write(np.clip(out_f, 0, 255).astype(np.uint8)); i += 1
vw.release()
os.system(f'ffmpeg -v error -y -i "{tmp}" -c:v libx264 -crf 16 -pix_fmt yuv420p "{out}" && rm "{tmp}"')
print("ok", i, "fotogramas")
