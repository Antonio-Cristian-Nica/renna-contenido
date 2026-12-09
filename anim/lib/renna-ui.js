/* Iconos y piezas de la interfaz de renna para las escenas (complementa renna-ui.css).
   renna.ui.icono(nombre, color, tam) -> string SVG. Nombres: casa, calendario, escudo, cubiertos, rayo, ajustes, candado, flecha, chispa, reloj
   renna.ui.tabs(activa) -> string HTML de la barra de pestañas ("hoy" | "calendario" | "enfoque" | "comidas")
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
  window.renna = window.renna || {};
  window.renna.ui = { icono, tabs, movil };
})();
