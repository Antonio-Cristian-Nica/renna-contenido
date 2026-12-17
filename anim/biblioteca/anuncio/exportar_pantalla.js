// Exporta una pantalla de la app (HTML con window.renderAt(t)) a PNGs a 24 fps.  uso: node exportar_pantalla.js pantalla.html salida/ duracion
const { chromium } = require("playwright"), http = require("http"), fs = require("fs"), path = require("path");
const RAIZ = path.resolve(__dirname, "../../.."), [, , HTML, OUT, DURS] = process.argv, DUR = +DURS, W = 860, H = 1864;
const tipos = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".woff2": "font/woff2", ".otf": "font/otf", ".jpg": "image/jpeg", ".png": "image/png" };
const srv = http.createServer((q, s) => { const f = path.join(RAIZ, decodeURIComponent(q.url.split("?")[0])); if (!fs.existsSync(f)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { "Content-Type": tipos[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(s); }).listen(0, async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.goto(`http://127.0.0.1:${srv.address().port}/${path.relative(RAIZ, path.resolve(HTML))}`); await pg.waitForFunction(() => window.listo, null, { timeout: 30000 });
  fs.mkdirSync(OUT, { recursive: true }); let i = 0;
  for (let t = 0; t < DUR - 1e-6; t += 1 / 24) { await pg.evaluate((t) => window.renderAt(t), t); await pg.screenshot({ path: path.join(OUT, `f${String(i++).padStart(4, "0")}.png`) }); }
  await b.close(); srv.close(); console.log("ok", i, "fotogramas"); });
