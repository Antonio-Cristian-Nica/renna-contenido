/* Iconos y piezas de la interfaz de renna para las escenas (complementa renna-ui.css).
   renna.ui.icono(nombre, color, tam) -> string SVG. Nombres: casa, calendario, escudo, cubiertos, rayo, ajustes, candado, flecha, chispa, reloj
   renna.ui.tabs(activa) -> string HTML de la barra de pestañas ("hoy" | "calendario" | "enfoque" | "comidas")
   renna.ui.mapa(semilla, ancho, alto) -> SVG de un mapa INVENTADO (calles ficticias, ruta teal #ruta, bandera #destino)
   renna.ui.movil(id) -> string HTML de un iPhone vacío con isla y barra de estado; mete tu contenido en #<id> .pantalla */
(function () {
  const P = {
    casa: '<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4z" fill="C"/>',
    calendario: '<rect x="3" y="5" width="18" height="16" rx="3" fill="none" stroke="C" stroke-width="2"/><path d="M3 10h18M8 3v4M16 3v4" stroke="C" stroke-width="2"/><g fill="C"><rect x="6" y="13" width="3" height="2"/><rect x="10.5" y="13" width="3" height="2"/><rect x="15" y="13" width="3" height="2"/><rect x="6" y="16.5" width="3" height="2"/><rect x="10.5" y="16.5" width="3" height="2"/></g>',
    escudo: '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z" fill="C"/>',
    cubiertos: '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M16 3c-2 1-3 4-3 7h3v11" fill="none" stroke="C" stroke-width="2" stroke-linecap="round"/>',
    rayo: '<path d="M13 2 5 13h6l-1 9 8-11h-6z" fill="C"/>',
    ajustes: '<circle cx="12" cy="12" r="3" fill="none" stroke="C" stroke-width="2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2" stroke="C" stroke-width="2"/>',
    candado: '<rect x="5" y="11" width="14" height="10" rx="2" fill="none" stroke="C" stroke-width="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="C" stroke-width="2"/>',
    flecha: '<path d="m9 5 7 7-7 7" fill="none" stroke="C" stroke-width="2.2" stroke-linecap="round"/>',
    chispa: '<path d="M12 2c1 5 3 7 8 8-5 1-7 3-8 8-1-5-3-7-8-8 5-1 7-3 8-8z" fill="C"/>',
    reloj: '<circle cx="12" cy="12" r="9" fill="none" stroke="C" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="C" stroke-width="2"/>',
  };
  function icono(n, color, tam) {
    tam = tam || 28;
    return `<svg viewBox="0 0 24 24" width="${tam}" height="${tam}">${(P[n] || "").replace(/C/g, color || "#F5F5F5")}</svg>`;
  }
  function tabs(activa) {
    const t = [["hoy", "casa", "Hoy"], ["calendario", "calendario", "Calendario"], ["enfoque", "escudo", "Enfoque"], ["comidas", "cubiertos", "Comidas"]];
    return `<div class="tabs">${t.map(([k, i, l]) => `<div class="${k === activa ? "on" : ""}">${icono(i, "#EDEDED", 30)}<span>${l}</span></div>`).join("")}</div>`;
  }
  function movil(id) {
    return `<div class="iphone" id="${id}"><div class="pantalla"><div class="isla"></div>
      <div class="barra-estado"><span class="h">9:41</span><span class="d">▂▄▆ ◉ ▭</span></div></div></div>`;
  }
  /* Mapa INVENTADO (nunca uno real): cuadrícula de calles irregular, manzanas, parque y una ruta teal con origen y bandera.
     mapa(semilla, ancho, alto) -> string SVG. La ruta lleva id "ruta" (para DrawSVG) y el destino id "destino". */
  function mapa(seed, w, h) {
    let s = seed >>> 0 || 7; const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
    let g = `<rect width="${w}" height="${h}" fill="#1E2430"/>`;
    const xs = [], ys = [];
    for (let x = -20; x < w + 40; x += 70 + r() * 70) xs.push(x);
    for (let y = -20; y < h + 40; y += 60 + r() * 70) ys.push(y);
    for (let i = 0; i < xs.length - 1; i++) for (let j = 0; j < ys.length - 1; j++) {
      const c = r() < 0.12 ? "#1F3B33" : (r() < 0.5 ? "#262D3B" : "#2A3242");
      g += `<rect x="${xs[i] + 7}" y="${ys[j] + 7}" width="${xs[i + 1] - xs[i] - 14}" height="${ys[j + 1] - ys[j] - 14}" rx="4" fill="${c}"/>`;
    }
    g += `<path d="M${-20} ${h * 0.7} C ${w * 0.3} ${h * 0.6}, ${w * 0.6} ${h * 0.9}, ${w + 20} ${h * 0.75}" stroke="#34405A" stroke-width="16" fill="none"/>`;
    // ruta: en escalera por las calles
    let x = xs[1], y = ys[ys.length - 2], d = `M${x} ${y}`;
    for (let k = 0; k < 4; k++) { y = ys[Math.max(1, ys.length - 3 - k)]; d += ` L${x} ${y}`; x = xs[Math.min(xs.length - 2, 2 + k)]; d += ` L${x} ${y}`; }
    g += `<path id="ruta" d="${d}" stroke="#24B6A9" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    g += `<circle cx="${xs[1]}" cy="${ys[ys.length - 2]}" r="14" fill="#F5F5F5"/><circle cx="${xs[1]}" cy="${ys[ys.length - 2]}" r="8" fill="#BFBFBF"/>`;
    g += `<g id="destino"><circle cx="${x}" cy="${y}" r="20" fill="#24B6A9" stroke="#0B0B0B" stroke-width="4"/><path d="M${x - 5} ${y + 8} V${y - 9} L${x + 8} ${y - 5} L${x - 5} ${y - 1}" fill="#0B0B0B"/></g>`;
    return `<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" style="display:block">${g}</svg>`;
  }
  window.renna = window.renna || {};
  window.renna.ui = { icono, tabs, movil, mapa };
})();
