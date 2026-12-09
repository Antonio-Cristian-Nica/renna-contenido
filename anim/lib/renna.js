/* Utilidades comunes para las escenas de renna.
   Contrato de una escena (lo lee anim/render.js):
     - window.TL  : línea de tiempo de GSAP en pausa (gsap.timeline({paused:true})) con TODA la animación.
     - window.DUR : (opcional) duración en segundos; si no, se usa TL.duration().
     - window.renderAt(t) : (opcional) para dibujar en <canvas> de forma determinista en el segundo t.
   Nada de requestAnimationFrame, setTimeout ni Math.random() sin semilla: el render va fotograma a fotograma.
   Al final de toda escena va renna.cierre(TL) (logo, "ya en el app store", "3 días gratis"). */
(function () {
  const NS = "http://www.w3.org/2000/svg";

  // número pseudoaleatorio con semilla (usa esto en lugar de Math.random)
  function rng(seed) {
    let s = seed >>> 0 || 1;
    return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  }

  // logo de renna en SVG (anillos + punto central + punto teal), devuelve el <svg>
  function marca(size, color) {
    color = color || "var(--blanco)";
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 100 100"); svg.setAttribute("width", size); svg.setAttribute("height", size);
    svg.innerHTML =
      `<circle class="m-a2" cx="50" cy="50" r="31" fill="none" stroke="${color}" stroke-width="5"/>` +
      `<circle class="m-a1" cx="50" cy="50" r="20" fill="none" stroke="${color}" stroke-width="5"/>` +
      `<circle class="m-c" cx="50" cy="50" r="7" fill="${color}"/>` +
      `<circle class="m-t" cx="64.1" cy="35.9" r="5.5" fill="#22B8A7"/>`;
    return svg;
  }

  /* Cierre de marca. Se añade al final de TL (o en "at").
     opts.fondo: color de la pantalla del cierre (por defecto el negro de marca).
     opts.texto: color del texto (por defecto blanco roto). Dura ~2,6 s. */
  function cierre(tl, at, opts) {
    opts = opts || {};
    const stage = document.getElementById("stage");
    const fondo = opts.fondo || "#0B0B0A", tinta = opts.texto || "#F4F4F2";
    const tintaInv = opts.fondo && opts.fondo !== "#0B0B0A" ? fondo : "#0B0B0A";
    const c = document.createElement("div");
    c.style.cssText = `position:absolute;inset:0;background:${fondo};z-index:999;opacity:0;`;
    const m = marca(300, tinta); m.style.cssText = "position:absolute;left:390px;top:560px;";
    const n = document.createElement("div");
    n.textContent = "renna";
    n.style.cssText = `position:absolute;left:0;right:0;top:900px;text-align:center;font:500 150px Geist;letter-spacing:-4px;color:${tinta};`;
    const p = document.createElement("div");
    p.textContent = "ya en el app store";
    p.style.cssText = `position:absolute;left:50%;top:1150px;transform:translateX(-50%);padding:26px 50px;border-radius:60px;background:${tinta};color:${tintaInv};font:500 46px Geist;white-space:nowrap;`;
    const s = document.createElement("div");
    s.textContent = "3 días gratis · para iphone";
    s.style.cssText = `position:absolute;left:0;right:0;top:1300px;text-align:center;font:300 38px Geist;color:${tinta};opacity:.7;`;
    c.append(m, n, p, s); stage.appendChild(c);
    const q = (sel) => m.querySelector(sel);
    const t = gsap.timeline();
    t.to(c, { opacity: 1, duration: 0.25, ease: "power2.out" })
     .from(q(".m-c"), { scale: 0, transformOrigin: "50% 50%", duration: 0.35, ease: "back.out(2.5)" }, 0.1)
     .from([q(".m-a1"), q(".m-a2")], { drawSVG: "0%", rotate: -90, transformOrigin: "50% 50%", duration: 0.6, stagger: 0.12, ease: "power3.out" }, 0.2)
     .from(q(".m-t"), { scale: 0, transformOrigin: "50% 50%", duration: 0.35, ease: "back.out(3)" }, 0.75)
     .from(n, { y: 40, opacity: 0, duration: 0.45, ease: "power3.out" }, 0.6)
     .from(p, { y: 50, opacity: 0, scale: 0.85, duration: 0.45, ease: "back.out(2)" }, 0.9)
     .from(s, { opacity: 0, duration: 0.4 }, 1.15)
     .to({}, { duration: 1.1 });               // se queda quieto para que se lea
    tl.add(t, at === undefined ? ">" : at);
    return t;
  }

  if (window.gsap) {
    const plugins = ["SplitText", "CustomEase", "DrawSVGPlugin", "MorphSVGPlugin", "MotionPathPlugin",
                     "ScrambleTextPlugin", "TextPlugin", "Physics2DPlugin", "CustomWiggle"].map((k) => window[k]).filter(Boolean);
    gsap.registerPlugin(...plugins);
    gsap.ticker.lagSmoothing(0);
  }
  window.renna = { rng, marca, cierre };
})();
