"""Format A (9:00 / 14:00), TikTok/IG native style, in three beats:
  1. hook  : real photo/clip + one static caption (white, thin black outline, a bit below the middle)
  2. answer: the same background blurred, an iPhone with the real renna screens (quick cuts)
  3. brand : renna mark + "renna" + "ya en el app store"
python3 ugc_caption.py <image|video> "caption (| = line break)" <music.mp3> <music_start_s> <out.mp4> [screens=hoy,imprevisto,comidas] [hook_s=3.8]"""
import sys, os, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
src, text, music, mstart, out = sys.argv[1:6]
SCREENS = (sys.argv[6] if len(sys.argv) > 6 else "hoy,imprevisto,comidas").split(",")
HOOK = float(sys.argv[7]) if len(sys.argv) > 7 else 3.8
SHOT = 0.8                       # seconds per screen
T_SCR = HOOK; T_END = HOOK + SHOT * len(SCREENS) + 0.3
DUR = T_END + 2.2
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "pantallas")
F_CAP = os.path.join(HERE, "fuentes", "Inter-SemiBold.otf")
F_BRAND = os.path.join(HERE, "fuentes", "Geist_500Medium.ttf")
F_BRAND_R = os.path.join(HERE, "fuentes", "Geist_400Regular.ttf")
TEAL = (167, 184, 34)  # BGR of #22B8A7

cl = lambda x: max(0.0, min(1.0, x))
k = lambda t, a, b: cl((t - a) / (b - a))
eo = lambda x: 1 - (1 - x) ** 3
def back(x, s=1.7):
    x = cl(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2

def cover(img, w, h):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih)
    r = cv2.resize(img, (int(iw * s + 0.5), int(ih * s + 0.5)), interpolation=cv2.INTER_LANCZOS4)
    y, x = (r.shape[0] - h) // 2, (r.shape[1] - w) // 2
    return r[y:y + h, x:x + w]

def text_layer(lines_spec):
    """lines_spec: list of (text, font, size, y, rgba, stroke) -> float RGBA (H, W, 4) in BGR order"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for s, fpath, size, y, fill, stroke in lines_spec:
        f = ImageFont.truetype(fpath, size); x = (W - d.textlength(s, font=f)) / 2
        d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    a = np.array(im).astype(np.float32) / 255
    return np.concatenate([a[..., 2::-1], a[..., 3:4]], -1)

def over(img, L, x=0, y=0, alpha=1.0):
    h, w = L.shape[:2]; xa, ya, xb, yb = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if xa >= xb or ya >= yb: return img
    l = L[ya - y:yb - y, xa - x:xb - x]; a = l[..., 3:4] * alpha
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - a) + l[..., :3] * a
    return img

# ---- 1. caption (wrapped)
f = ImageFont.truetype(F_CAP, 58); dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
lines = []
for part in text.split("|"):
    cur = ""
    for w_ in part.split():
        t_ = (cur + " " + w_).strip()
        if dd.textlength(t_, font=f) > 900 and cur: lines.append(cur); cur = w_
        else: cur = t_
    lines.append(cur)
y0 = int(H * 0.60 - len(lines) * 70 / 2)
CAP = text_layer([(l, F_CAP, 58, y0 + i * 70, (255, 255, 255, 255), 4) for i, l in enumerate(lines)])

# ---- 2. phone mockups with the real screens (BGR + alpha), drop shadow included
PW = 600; SW = PW - 28
def phone(name):
    shot = cv2.imread(f"{SHOTS}/{name}.png")
    sh_ = cv2.resize(shot, (SW, int(SW * shot.shape[0] / shot.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    PH = sh_.shape[0] + 28; pad = 60
    L = np.zeros((PH + pad * 2, PW + pad * 2, 4), np.float32)
    m = Image.new("L", (PW + pad * 2, PH + pad * 2), 0); ImageDraw.Draw(m).rounded_rectangle((pad, pad + 20, pad + PW, pad + PH + 20), 96, fill=150)
    shadow = cv2.GaussianBlur(np.array(m).astype(np.float32) / 255, (0, 0), 28)
    L[..., 3] = shadow
    body = Image.new("L", (PW, PH), 0); ImageDraw.Draw(body).rounded_rectangle((0, 0, PW - 1, PH - 1), 92, fill=255)
    bm = np.array(body).astype(np.float32) / 255
    grad = np.linspace(0.20, 0.08, PH)[:, None, None] * np.ones((PH, PW, 3), np.float32)
    scr = Image.new("L", (SW, sh_.shape[0]), 0); ImageDraw.Draw(scr).rounded_rectangle((0, 0, SW - 1, sh_.shape[0] - 1), 80, fill=255)
    sm = np.array(scr).astype(np.float32)[..., None] / 255
    grad[14:14 + sh_.shape[0], 14:14 + SW] = grad[14:14 + sh_.shape[0], 14:14 + SW] * (1 - sm) + sh_ * sm
    reg = L[pad:pad + PH, pad:pad + PW]
    reg[..., :3] = grad; reg[..., 3] = np.maximum(reg[..., 3], bm)
    return L
PHONES = [phone(n) for n in SCREENS]

# ---- 3. brand end
def mark(size, u):
    """renna mark: rings r=31/20 stroke 5, centre r=7, teal dot r=5.5 at (64.1,35.9) in a 100 box; u = 0..1 animation"""
    s = size / 100; im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for r, a in ((20, 0.15), (31, 0.3)):
        v = eo(k(u, a, a + 0.5)) * r
        if v > 1: d.ellipse(((50 - v) * s, (50 - v) * s, (50 + v) * s, (50 + v) * s), outline=(244, 244, 242, 255), width=max(1, int(5 * s)))
    v = back(k(u, 0, 0.35)) * 7
    if v > 0.3: d.ellipse(((50 - v) * s, (50 - v) * s, (50 + v) * s, (50 + v) * s), fill=(244, 244, 242, 255))
    v = back(k(u, 0.65, 0.95)) * 5.5
    if v > 0.3: d.ellipse(((64.1 - v) * s, (35.9 - v) * s, (64.1 + v) * s, (35.9 + v) * s), fill=(34, 184, 167, 255))
    a = np.array(im).astype(np.float32) / 255
    return np.concatenate([a[..., 2::-1], a[..., 3:4]], -1)
NAME = text_layer([("renna", F_BRAND, 150, 1010, (244, 244, 242, 255), 0)])
pill_im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill_im)
fp = ImageFont.truetype(F_BRAND, 46); tw = pd.textlength("ya en el app store", font=fp)
pd.rounded_rectangle(((W - tw) / 2 - 46, 1240, (W + tw) / 2 + 46, 1350), 55, fill=(255, 255, 255, 255))
pd.text(((W - tw) / 2, 1268), "ya en el app store", font=fp, fill=(13, 13, 13, 255))
fs = ImageFont.truetype(F_BRAND_R, 36); s2 = "3 días gratis · para iphone"; pd.text(((W - pd.textlength(s2, font=fs)) / 2, 1395), s2, font=fs, fill=(244, 244, 242, 170))
a_ = np.array(pill_im).astype(np.float32) / 255; PILL = np.concatenate([a_[..., 2::-1], a_[..., 3:4]], -1)

# ---- background source
is_video = src.lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
GEN = None
if src.startswith("gen:"):           # procedural background: gen:<mode>:<seed>
    import bg_gen
    _, mode, sd = src.split(":"); GEN = bg_gen.make(mode, int(sd))
elif is_video:
    cap_v = cv2.VideoCapture(src)
else:
    big = cover(cv2.imread(src), int(W * 1.12), int(H * 1.12)).astype(np.float32)
    bl = cv2.GaussianBlur(big, (0, 0), 1.2); big = np.clip(big * 1.35 - bl * 0.35, 0, 255)

def background(t):
    if GEN is not None:
        return GEN(t)
    if is_video:
        ok, fr = cap_v.read()
        if not ok: cap_v.set(cv2.CAP_PROP_POS_FRAMES, 0); ok, fr = cap_v.read()
        return cover(fr, W, H).astype(np.float32) / 255
    z = 1.0 + 0.07 * (t / DUR)
    sx = 6 * np.sin(t * 0.9) + 2 * np.sin(t * 2.7); sy = 5 * np.sin(t * 0.7 + 1) + 2 * np.sin(t * 2.3)
    M = cv2.getRotationMatrix2D((big.shape[1] / 2, big.shape[0] / 2), 0.3 * np.sin(t * 0.6), z)
    M[0, 2] += sx - (big.shape[1] - W) / 2; M[1, 2] += sy - (big.shape[0] - H) / 2
    return cv2.warpAffine(big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) / 255

rng = np.random.default_rng(1)
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-ss", str(mstart), "-t", str(DUR), "-i", music, "-map", "0:v", "-map", "1:a",
                      "-af", f"afade=t=in:d=0.3,afade=t=out:st={DUR - 0.9}:d=0.9,loudnorm=I=-14:TP=-1.5",
                      "-c:v", "libx264", "-preset", "slow", "-b:v", "5000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                      "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
PAGE = np.array([0.039, 0.043, 0.043], np.float32)  # #0B0B0A in BGR
for fi in range(int(DUR * FPS)):
    t = fi / FPS
    img = background(t)
    if t < T_SCR:
        img = over(img, CAP)
    elif t < T_END:
        # answer: background blurs and darkens, the phone flies up, screens cut every SHOT seconds
        u = k(t, T_SCR, T_SCR + 0.35)
        img = cv2.GaussianBlur(img, (0, 0), 1 + 24 * u) * (1 - 0.55 * u)
        i = min(len(PHONES) - 1, int((t - T_SCR) / SHOT)); L = PHONES[i]
        rise = eo(k(t, T_SCR, T_SCR + 0.45)); since = (t - T_SCR) - i * SHOT
        kick = 0 if i == 0 else 1 - eo(k(since, 0, 0.25))          # small push on each cut
        sc = 0.92 + 0.08 * rise + 0.03 * kick
        Ls = cv2.resize(L, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        x = (W - Ls.shape[1]) // 2; y = int((H - Ls.shape[0]) // 2 + (1 - rise) * 900 + 40 * kick)
        img = over(img, Ls, x, y)
    else:
        # brand end: page colour, the mark draws itself, name and pill pop in
        e = k(t, T_END, T_END + 0.25)
        img = img * (1 - e) + PAGE * e
        u = (t - T_END) / 1.1
        M_ = mark(300, u); img = over(img, M_, (W - 300) // 2, 640)
        nu = eo(k(t, T_END + 0.5, T_END + 0.9)); img = over(img, NAME, 0, int((1 - nu) * 30), nu)
        pu = back(k(t, T_END + 0.8, T_END + 1.2)); img = over(img, PILL, 0, int((1 - min(1, pu)) * 40), min(1.0, max(0.0, pu)))
    img = img + rng.normal(0, 0.010, (H, W, 1)).astype(np.float32)
    p.stdin.write((np.clip(img, 0, 1) * 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("ok", out, round(DUR, 1), "s")
