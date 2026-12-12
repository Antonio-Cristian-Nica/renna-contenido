#!/usr/bin/env node
/* Renderiza una escena HTML (GSAP) a un reel mp4 1080x1920 a 30 fps, con música.

   uso:
     node anim/render.js <escena.html> <salida.mp4> --musica toolkit/musica/x.mp3 [--inicio 0] [--fps 30]
     node anim/render.js <escena.html> --fotos <carpeta> [--tiempos 0.5,2,4.5 | --cada 0.25]   (solo fotogramas sueltos, para revisar)

   La escena debe definir window.TL (gsap.timeline en pausa) y, si quiere, window.DUR y window.renderAt(t).
   Efectos de sonido: window.SFX = [{ t: 1.2, s: "whoosh", v: 0.8 }, ...] con los nombres de anim/sfx/*.wav; se mezclan con la música
   (que baja un poco sola cuando suena un efecto).
   Comprueba al cargar: fuentes listas, sin errores de JavaScript, duración entre 5 y 60 s (los episodios con voz pueden durar hasta 60). */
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
  if (!(DUR >= 5 && DUR <= 90)) { console.error(`duración ${DUR}s fuera de rango (5-90 s)`); await browser.close(); process.exit(1); }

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
  // --solo-audio <video.mp4>: no vuelve a dibujar; reutiliza la imagen de un render anterior y solo rehace el audio
  const soloAudio = opt("solo-audio");
  const mudo = soloAudio ? path.resolve(soloAudio) : salida.replace(/\.mp4$/, "") + ".mudo.mp4";
  const proc = soloAudio ? { stdin: { write: () => true, end: () => {}, on: () => {}, once: () => {} }, on: (e, cb) => cb(0) } : spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
    "-c:v", "libx264", "-preset", "medium", "-b:v", "8000k", "-maxrate", "10000k", "-bufsize", "16000k",
    "-pix_fmt", "yuv420p", "-r", String(FPS), mudo], { stdio: ["pipe", "inherit", "inherit"] });
  const fin = new Promise((r) => proc.on("exit", (c) => r(c)));
  proc.stdin.on("error", () => {});
  const total = Math.round(DUR * FPS);
  for (let f = 0; f < (soloAudio ? 0 : total); f++) {
    if (f % 90 == 0) console.error(`fotograma ${f}/${total}`);
    await seek(f / FPS);
    const buf = await page.screenshot({ type: "jpeg", quality: 94 });
    if (!proc.stdin.write(buf)) await new Promise((r) => proc.stdin.once("drain", r));
  }
  proc.stdin.end();
  // efectos de sonido declarados por la escena: window.SFX = [{ t: segundos, s: "whoosh", v: 0.8 }, ...]  (archivos en anim/sfx/<s>.wav)
  const SFX = await page.evaluate(() => (window.SFX || []).map((e) => ({ t: +e.t, s: String(e.s), v: e.v === undefined ? 1 : +e.v })));
  let code = await fin;
  await Promise.race([browser.close(), new Promise((r) => setTimeout(r, 5000))]);
  if (!code) {
    const ff = ["-y", "-loglevel", "error", "-i", mudo];
    // "voz" = la voz del episodio, en la carpeta de la escena (voz.mp3 o voz.wav); el resto, en anim/sfx/<s>.wav
    const vozDe = () => ["voz.mp3", "voz.wav"].map((f) => path.join(path.dirname(escena), f)).find((f) => fs.existsSync(f)) || "no-hay-voz";
    const ruta = (s) => (s === "voz" ? vozDe() : path.join(RAIZ, "anim", "sfx", s + ".wav"));
    const efectos = SFX.filter((e) => e.t >= 0 && e.t < DUR && fs.existsSync(ruta(e.s)));
    SFX.filter((e) => !efectos.includes(e)).forEach((e) => console.error("aviso: efecto ignorado", JSON.stringify(e)));
    if (musica || efectos.length) {
      let f = "", n = 1, mus = null;
      if (musica) { ff.push("-ss", inicio, "-i", path.resolve(musica)); // con voz (efecto voz_*), la música va de fondo: mucho más baja. --vol-musica para forzar otro valor. Si la canción es más corta que el vídeo, se repite.
        const conVoz = SFX.some((e) => e.s === "voz" || e.s.startsWith("voz_")), vm = +opt("vol-musica", conVoz ? 0.22 : 1);
        f += `[1:a]aloop=loop=-1:size=2e9,atrim=0:${DUR},asetpts=N/SR/TB,volume=${vm},afade=t=in:d=0.3,afade=t=out:st=${(DUR - 1).toFixed(2)}:d=1,aformat=sample_rates=48000:channel_layouts=stereo[mus];`; mus = "[mus]"; n = 2; }
      efectos.forEach((e, i) => { ff.push("-i", ruta(e.s)); const ms = Math.round(e.t * 1000);
        f += `[${n + i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=${ms}|${ms},volume=${e.v.toFixed(2)}[e${i}];`; });
      if (efectos.length) {
        f += efectos.map((_, i) => `[e${i}]`).join("") + `amix=inputs=${efectos.length}:normalize=0:duration=longest,apad=whole_dur=${DUR}[sfx];`;
        if (mus) f += `[sfx]asplit[sfx1][sc];${mus}[sc]sidechaincompress=threshold=0.04:ratio=3:attack=8:release=250[musd];[musd][sfx1]amix=inputs=2:normalize=0:duration=longest[mez];`;
        else f += `[sfx]anull[mez];`;
      } else f += `${mus}anull[mez];`;
      f += `[mez]atrim=0:${DUR},loudnorm=I=-14:TP=-1.5,aresample=48000[a]`;
      ff.push("-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k", "-t", String(DUR));
    }
    ff.push("-c:v", "copy", "-movflags", "+faststart", salida);
    code = require("child_process").spawnSync("ffmpeg", ff, { stdio: "inherit" }).status;
    if (!soloAudio) fs.rmSync(mudo, { force: true });
  }
  if (code) { console.error("ffmpeg falló"); process.exit(1); }
  console.log("ok", path.basename(salida), DUR.toFixed(1) + "s", (fs.statSync(salida).size / 1e6).toFixed(1) + "MB");
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
