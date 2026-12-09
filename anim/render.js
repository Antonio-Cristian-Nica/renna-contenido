#!/usr/bin/env node
/* Renderiza una escena HTML (GSAP) a un reel mp4 1080x1920 a 30 fps, con música.

   uso:
     node anim/render.js <escena.html> <salida.mp4> --musica toolkit/musica/x.mp3 [--inicio 0] [--fps 30]
     node anim/render.js <escena.html> --fotos <carpeta> [--tiempos 0.5,2,4.5 | --cada 0.25]   (solo fotogramas sueltos, para revisar)

   La escena debe definir window.TL (gsap.timeline en pausa) y, si quiere, window.DUR y window.renderAt(t).
   Comprueba al cargar: fuentes listas, sin errores de JavaScript, duración entre 7 y 20 s. */
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const path = require("path");
const fs = require("fs");

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf("--" + k); return i >= 0 ? args[i + 1] : d; };
const pos = args.filter((a, i) => !a.startsWith("--") && !(i > 0 && args[i - 1].startsWith("--")));
const escena = path.resolve(pos[0] || "");
const salida = pos[1] ? path.resolve(pos[1]) : null;
const fotos = opt("fotos");
const FPS = +opt("fps", 30), W = 1080, H = 1920;
if (!fs.existsSync(escena) || (!salida && !fotos)) { console.error("uso: node anim/render.js escena.html salida.mp4 --musica x.mp3"); process.exit(2); }

// servidor local (los módulos ES y Three.js no cargan desde file://): sirve la raíz del repo
const RAIZ = path.resolve(__dirname, "..");
const TIPOS = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".json": "application/json",
  ".woff2": "font/woff2", ".otf": "font/otf", ".ttf": "font/ttf", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp", ".glb": "model/gltf-binary", ".hdr": "application/octet-stream" };
function servidor() {
  return new Promise((ok) => {
    const srv = require("http").createServer((req, res) => {
      const f = path.join(RAIZ, decodeURIComponent(req.url.split("?")[0]));
      if (!f.startsWith(RAIZ) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { "Content-Type": TIPOS[path.extname(f).toLowerCase()] || "application/octet-stream" });
      fs.createReadStream(f).pipe(res);
    });
    srv.listen(0, "127.0.0.1", () => ok(srv));
  });
}

(async () => {
  const srv = await servidor();
  const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const errores = [];
  page.on("pageerror", (e) => errores.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") errores.push(m.text()); });
  if (!escena.startsWith(RAIZ)) { console.error("la escena tiene que estar dentro del repo"); process.exit(2); }
  await page.goto(`http://127.0.0.1:${srv.address().port}/` + path.relative(RAIZ, escena).split(path.sep).join("/"));
  // window.listo: opcional; si la escena carga cosas asíncronas (texturas, modelos 3D) que lo ponga a true al terminar
  await page.waitForFunction(() => window.TL && document.fonts.status === "loaded" && window.listo !== false, null, { timeout: 60000 })
    .catch(() => { errores.push("la escena no define window.TL o no cargan las fuentes"); });
  await page.evaluate(() => document.fonts.ready);
  if (errores.length) { console.error("ERRORES en la escena:\n" + errores.join("\n")); await browser.close(); process.exit(1); }
  const DUR = await page.evaluate(() => {
    window.TL.pause(0);
    document.getAnimations().forEach((a) => a.pause());
    return +(window.DUR || window.TL.duration());
  });
  if (!(DUR >= 7 && DUR <= 20)) { console.error(`duración ${DUR}s fuera de rango (7-20 s)`); await browser.close(); process.exit(1); }

  const seek = (t) => page.evaluate((t) => {
    window.TL.seek(t, false);
    if (window.renderAt) window.renderAt(t);
    document.getAnimations().forEach((a) => { a.currentTime = t * 1000; });
  }, t);

  if (fotos) {
    fs.mkdirSync(fotos, { recursive: true });
    const tiempos = (opt("tiempos") || "").split(",").filter(Boolean).map(Number);
    const cada = +opt("cada", 0);
    const ts = cada ? Array.from({ length: Math.floor(DUR / cada) + 1 }, (_, i) => +(i * cada).toFixed(2))
             : tiempos.length ? tiempos : Array.from({ length: 12 }, (_, i) => +(DUR * (i + 0.5) / 12).toFixed(2));
    for (const t of ts) { await seek(t); await page.screenshot({ path: path.join(fotos, `t${t.toFixed(2).padStart(5, "0")}.jpg`), type: "jpeg", quality: 85 }); }
    console.log("fotogramas en", fotos, ts.join(", "));
    await browser.close(); process.exit(0);
  }

  // 1) vídeo sin audio desde los fotogramas; 2) se le añade la música en otra pasada
  const musica = opt("musica"), inicio = opt("inicio", "0");
  const mudo = salida.replace(/\.mp4$/, "") + ".mudo.mp4";
  const proc = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
    "-c:v", "libx264", "-preset", "medium", "-b:v", "8000k", "-maxrate", "10000k", "-bufsize", "16000k",
    "-pix_fmt", "yuv420p", "-r", String(FPS), mudo], { stdio: ["pipe", "inherit", "inherit"] });
  const fin = new Promise((r) => proc.on("exit", (c) => r(c)));
  proc.stdin.on("error", () => {});
  const total = Math.round(DUR * FPS);
  for (let f = 0; f < total; f++) {
    if (f % 90 == 0) console.error(`fotograma ${f}/${total}`);
    await seek(f / FPS);
    const buf = await page.screenshot({ type: "jpeg", quality: 94 });
    if (!proc.stdin.write(buf)) await new Promise((r) => proc.stdin.once("drain", r));
  }
  proc.stdin.end();
  let code = await fin;
  await Promise.race([browser.close(), new Promise((r) => setTimeout(r, 5000))]);
  if (!code) {
    const ff = ["-y", "-loglevel", "error", "-i", mudo];
    if (musica) ff.push("-ss", inicio, "-i", path.resolve(musica), "-map", "0:v", "-map", "1:a", "-t", String(DUR),
      "-af", `afade=t=in:d=0.3,afade=t=out:st=${(DUR - 1).toFixed(2)}:d=1,loudnorm=I=-14:TP=-1.5`, "-c:a", "aac", "-b:a", "192k");
    ff.push("-c:v", "copy", "-movflags", "+faststart", salida);
    code = require("child_process").spawnSync("ffmpeg", ff, { stdio: "inherit" }).status;
    fs.rmSync(mudo, { force: true });
  }
  if (code) { console.error("ffmpeg falló"); process.exit(1); }
  console.log("ok", path.basename(salida), DUR.toFixed(1) + "s", (fs.statSync(salida).size / 1e6).toFixed(1) + "MB");
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
