/* PERSONAJE de la serie: el punto teal del logo «Renna.» cobra vida. Estilo plano y limpio (nada infantil):
   esfera teal con sombreado suave, ojos de cápsula negros, cejas finas, brazos y piernas de línea fina.
   Personalidad: seco, irónico, procrastinador que lo intenta. Habla tranquilo (voz de ElevenLabs).
   Uso:
     const P = renna.personaje.crear("#donde");            // SVG 600x900; posiciónalo/escálalo con CSS
     P.pose(TL, "señala", t, 0.35)   poses: neutral, señala, encoge, facepalm, pulgar, celebra, presenta, cruzado, jarras, piensa
     P.cara(TL, "seco", t)           caras: normal, seco, sorpresa, feliz, triste, enfadado, sospecha, panico
     P.mirar(TL, dx, dy, t)          pupilas -1..1
     P.salto(TL, t); P.aplastar(TL, t)   estirar y aplastar
     P.parpadeos(TL, desde, hasta); P.respira(TL, desde, hasta)
     en window.renderAt(t): P.frame(t, amplitudVoz0a1)   (escribe las articulaciones y mueve la boca)  */
(function () {
  const NEG = "#121214", T1 = "#4FD6C8", T2 = "#24B6A9", T3 = "#147F76";
  const POSES = {   // [brazoI, antebrazoI, brazoD, antebrazoD, inclinaCuerpo]   (grados; I = izquierda de la pantalla)
    neutral:  [18, -8, -18, 8, 0],
    señala:   [18, -8, -132, -12, -4],
    encoge:   [52, 86, -52, -86, 0],
    facepalm: [18, -8, 168, -62, 6],
    pulgar:   [18, -8, -34, 160, -3],
    celebra:  [140, 20, -140, -20, 0],
    presenta: [18, -8, -84, -18, -5],
    cruzado:  [-34, -96, 34, 96, 0],
    jarras:   [62, -128, -62, 128, 0],
    piensa:   [18, -8, -24, 150, 4],
  };
  const CARAS = {   // párpado sup (0..1), párpado inf (0..1), ceja I [y, rot], ceja D [y, rot], boca
    normal:   { ps: 0.12, pi: 0, ci: [0, 0], cd: [0, 0], boca: "linea" },
    seco:     { ps: 0.48, pi: 0, ci: [10, 0], cd: [10, 0], boca: "recta" },
    sorpresa: { ps: 0, pi: 0, ci: [-26, 0], cd: [-26, 0], boca: "o" },
    feliz:    { ps: 0.1, pi: 0.34, ci: [-10, -8], cd: [-10, 8], boca: "sonrisa" },
    triste:   { ps: 0.32, pi: 0, ci: [-4, -18], cd: [-4, 18], boca: "triste" },
    enfadado: { ps: 0.34, pi: 0, ci: [10, 20], cd: [10, -20], boca: "recta" },
    sospecha: { ps: 0.56, pi: 0.12, ci: [12, 8], cd: [-14, 4], boca: "torcida" },
    panico:   { ps: 0, pi: 0, ci: [-30, -16], cd: [-30, 16], boca: "grito" },
  };
  CARAS["pánico"] = CARAS.panico;
  let n = 0;
  const L = (d, w = 12) => `<path d="${d}" fill="none" stroke="${NEG}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;

  function brazo(lado) {
    const sx = lado === "i" ? 128 : 472;
    return `<g class="b-${lado}" transform="translate(${sx} 470)">
      <g class="sup">${L("M0 0 L0 112")}
        <g class="inf" transform="translate(0 112)">${L("M0 0 L0 96")}
          <g transform="translate(0 100)">
            <g class="dedo" opacity="0">${L("M0 0 L0 30", 8)}</g>
            <g class="pulg" opacity="0">${L("M0 0 L0 -30", 8)}</g>
            <circle r="17" fill="${NEG}"/></g>
        </g></g></g>`;
  }

  function svg(id) {
    return `<svg class="personaje" id="${id}" viewBox="0 0 600 900" width="600" height="900" overflow="visible">
  <defs>
    <radialGradient id="${id}-g" gradientUnits="userSpaceOnUse" cx="236" cy="320" r="300">
      <stop offset="0" stop-color="${T1}"/><stop offset=".55" stop-color="${T2}"/><stop offset="1" stop-color="${T3}"/></radialGradient>
    <clipPath id="${id}-oi"><rect x="220" y="318" width="50" height="100" rx="25"/></clipPath>
    <clipPath id="${id}-od"><rect x="330" y="318" width="50" height="100" rx="25"/></clipPath>
    <clipPath id="${id}-wi"><rect class="vent" x="200" y="300" width="90" height="140"/></clipPath>
    <clipPath id="${id}-wd"><rect class="vent" x="310" y="300" width="90" height="140"/></clipPath>
  </defs>
  <ellipse class="sombra" cx="300" cy="868" rx="150" ry="14" fill="#0B1020" opacity=".14"/>
  <g class="raiz">
    <g class="piernas">
      ${L("M262 600 Q256 720 246 846")}${L("M338 600 Q344 720 354 846")}
      <path d="M210 858 q0 -22 36 -22 q20 0 22 22 z" fill="${NEG}"/><path d="M390 858 q0 -22 -36 -22 q-20 0 -22 22 z" fill="${NEG}"/>
    </g>
    <g class="cuerpo">
      <circle cx="300" cy="430" r="192" fill="url(#${id}-g)"/>
      <ellipse cx="226" cy="324" rx="46" ry="26" fill="#fff" opacity=".22" transform="rotate(-28 226 324)"/>
      <g class="cara">
        <g class="ojo-i"><g clip-path="url(#${id}-wi)"><g clip-path="url(#${id}-oi)">
          <rect x="220" y="318" width="50" height="100" rx="25" fill="${NEG}"/>
          <g class="pupila"><circle cx="254" cy="342" r="9" fill="#fff"/></g></g></g></g>
        <g class="ojo-d"><g clip-path="url(#${id}-wd)"><g clip-path="url(#${id}-od)">
          <rect x="330" y="318" width="50" height="100" rx="25" fill="${NEG}"/>
          <g class="pupila"><circle cx="364" cy="342" r="9" fill="#fff"/></g></g></g></g>
        <g class="ceja-i">${L("M218 290 L272 290", 10)}</g>
        <g class="ceja-d">${L("M328 290 L382 290", 10)}</g>
        <g class="bocas">
          <g data-b="linea">${L("M284 476 Q300 482 316 476", 8)}</g>
          <g data-b="recta" opacity="0">${L("M284 478 L316 478", 8)}</g>
          <g data-b="torcida" opacity="0">${L("M282 482 Q300 482 318 470", 8)}</g>
          <g data-b="triste" opacity="0">${L("M282 486 Q300 470 318 486", 8)}</g>
          <g data-b="sonrisa" opacity="0">${L("M276 470 Q300 494 324 470", 8)}</g>
          <g data-b="o" opacity="0"><ellipse cx="300" cy="482" rx="13" ry="17" fill="${NEG}"/></g>
          <g data-b="grito" opacity="0"><path d="M276 466 Q300 460 324 466 Q328 508 300 510 Q272 508 276 466 Z" fill="${NEG}"/></g>
          <g data-b="habla" opacity="0"><g class="hb"><ellipse cx="300" cy="480" rx="20" ry="15" fill="${NEG}"/></g></g>
        </g>
        <g class="gota" opacity="0"><path d="M448 300 q-16 26 0 34 q16 -8 0 -34 z" fill="#BFE8FF"/></g>
      </g>
      ${brazo("i")}${brazo("d")}
    </g>
  </g>
</svg>`;
  }

  function crear(sel, opc = {}) {
    const id = opc.id || `pj${++n}`;
    const cont = typeof sel === "string" ? document.querySelector(sel) : sel;
    cont.insertAdjacentHTML("beforeend", svg(id));
    const R = cont.querySelector(`#${id}`), q = (s) => R.querySelector(s), qa = (s) => R.querySelectorAll(s);
    // articulaciones: estado numérico que anima GSAP y que se escribe como atributo transform (sin líos de origen)
    const J = {
      bI: { r: 0 }, aI: { r: 0 }, bD: { r: 0 }, aD: { r: 0 },
      cuerpo: { r: 0, sx: 1, sy: 1 }, raiz: { y: 0 }, cara: { x: 0, y: 0 },
      ceI: { y: 0, r: 0 }, ceD: { y: 0, r: 0 }, ps: { y: 0 }, pi: { y: 0 }, parp: { k: 0 }, pup: { x: 0, y: 0 }, hb: { s: 0.3, w: 1 },
    };
    const E = {
      bI: q(".b-i .sup"), aI: q(".b-i .inf"), bD: q(".b-d .sup"), aD: q(".b-d .inf"), cuerpo: q(".cuerpo"), raiz: q(".raiz"), cara: q(".cara"),
      ceI: q(".ceja-i"), ceD: q(".ceja-d"), vent: qa(".vent"), pup: qa(".pupila"), hb: q(".hb"),
    };
    const set = (el, v) => (el.length !== undefined ? el.forEach((e) => e.setAttribute("transform", v)) : el.setAttribute("transform", v));
    function escribir() {
      set(E.bI, `rotate(${J.bI.r})`); set(E.aI, `translate(0 112) rotate(${J.aI.r})`);
      set(E.bD, `rotate(${J.bD.r})`); set(E.aD, `translate(0 112) rotate(${J.aD.r})`);
      const c = J.cuerpo; set(E.cuerpo, `rotate(${c.r} 300 846) translate(300 622) scale(${c.sx} ${c.sy}) translate(-300 -622)`);
      set(E.raiz, `translate(0 ${J.raiz.y})`); set(E.cara, `translate(${J.cara.x} ${J.cara.y})`);
      set(E.ceI, `translate(0 ${J.ceI.y}) rotate(${J.ceI.r} 245 290)`); set(E.ceD, `translate(0 ${J.ceD.y}) rotate(${J.ceD.r} 355 290)`);
      const k = J.parp.k; // parpadeo: los dos párpados se cierran
      const top = 318 + J.ps.y * 100, bot = 418 - J.pi.y * 100, mid = top + (bot - top) * 0.6, a = top + (mid - top) * k, b = bot - (bot - mid) * k;
      E.vent.forEach((r) => { r.setAttribute("y", a); r.setAttribute("height", Math.max(0.5, b - a)); });
      set(E.pup, `translate(${J.pup.x * 8} ${J.pup.y * 14})`);
      set(E.hb, `translate(300 470) scale(${J.hb.w} ${J.hb.s}) translate(-300 -470)`);
    }
    const bocas = {}; qa(".bocas > [data-b]").forEach((b) => (bocas[b.dataset.b] = b));
    let bocaVis = "linea"; const marcas = [[0, "linea"]], gotas = [[0, 0]];
    function pintaBoca(nom) { if (nom === bocaVis) return; for (const k in bocas) bocas[k].setAttribute("opacity", k === nom ? 1 : 0); bocaVis = nom; }
    const en = (lista, t) => { let v = lista[0][1]; for (const [tm, x] of lista) if (tm <= t + 1e-6) v = x; return v; };

    const api = {
      el: R, id, J,
      pose(tl, nombre, t, dur = 0.38, ease = "back.out(1.5)") {
        const p = POSES[nombre]; if (!p) throw new Error("pose " + nombre);
        tl.to(J.bI, { r: p[0], duration: dur, ease }, t).to(J.aI, { r: p[1], duration: dur, ease }, t)
          .to(J.bD, { r: p[2], duration: dur, ease }, t).to(J.aD, { r: p[3], duration: dur, ease }, t)
          .to(J.cuerpo, { r: p[4], duration: dur, ease: "power2.out" }, t)
          .set(q(".b-d .dedo"), { opacity: nombre === "señala" ? 1 : 0 }, t + dur * 0.3)
          .set(q(".b-d .pulg"), { opacity: nombre === "pulgar" ? 1 : 0 }, t + dur * 0.3);
        return api;
      },
      cara(tl, nombre, t, dur = 0.16) {
        const c = CARAS[nombre]; if (!c) throw new Error("cara " + nombre);
        tl.to(J.ps, { y: c.ps, duration: dur, ease: "power2.out" }, t).to(J.pi, { y: c.pi, duration: dur, ease: "power2.out" }, t)
          .to(J.ceI, { y: c.ci[0], r: c.ci[1], duration: dur, ease: "back.out(2)" }, t)
          .to(J.ceD, { y: c.cd[0], r: c.cd[1], duration: dur, ease: "back.out(2)" }, t);
        marcas.push([t, c.boca]); marcas.sort((a, b) => a[0] - b[0]);
        gotas.push([t, c === CARAS.panico ? 1 : 0]); gotas.sort((a, b) => a[0] - b[0]);
        return api;
      },
      mirar(tl, dx, dy, t, dur = 0.18) { tl.to(J.pup, { x: dx, y: dy, duration: dur, ease: "power2.out" }, t); tl.to(J.cara, { x: dx * 14, y: dy * 8, duration: dur * 1.6, ease: "power2.out" }, t); return api; },
      salto(tl, t, alto = 60) {
        tl.to(J.cuerpo, { sx: 1.08, sy: 0.9, duration: 0.09, ease: "power2.out" }, t)
          .to(J.cuerpo, { sx: 0.94, sy: 1.08, duration: 0.12, ease: "power2.out" }, t + 0.09)
          .to(J.raiz, { y: -alto, duration: 0.2, ease: "power2.out" }, t + 0.09)
          .to(J.raiz, { y: 0, duration: 0.18, ease: "power2.in" }, t + 0.29)
          .to(J.cuerpo, { sx: 1.07, sy: 0.92, duration: 0.07, ease: "power2.out" }, t + 0.47)
          .to(J.cuerpo, { sx: 1, sy: 1, duration: 0.3, ease: "elastic.out(1,0.4)" }, t + 0.54);
        return api;
      },
      aplastar(tl, t, k = 0.12) { // reacción seca (golpe de "boom")
        tl.to(J.cuerpo, { sx: 1 + k, sy: 1 - k, duration: 0.06, ease: "power2.out" }, t).to(J.cuerpo, { sx: 1, sy: 1, duration: 0.45, ease: "elastic.out(1,0.35)" }, t + 0.06);
        return api;
      },
      parpadeos(tl, desde, hasta, cada = 3.2) {
        for (let t = desde + 0.7, i = 0; t < hasta; i++, t += cada * (0.65 + 0.7 * ((i * 0.618) % 1)))
          tl.to(J.parp, { k: 1, duration: 0.06, yoyo: true, repeat: 1, ease: "power1.inOut" }, t);
        return api;
      },
      respira(tl, desde, hasta) {
        const r = Math.max(1, Math.floor((hasta - desde) / 1.4));
        tl.fromTo(J.cuerpo, { sy: 1 }, { sy: 1.015, duration: 1.4, repeat: r, yoyo: true, ease: "sine.inOut", immediateRender: false }, desde);
        return api;
      },
      frame(t, a = 0) {
        const hablando = a > 0.08;
        pintaBoca(hablando ? "habla" : en(marcas, t));
        q(".gota").setAttribute("opacity", en(gotas, t));
        if (hablando) { J.hb.s = 0.25 + 0.9 * Math.min(1, a * 1.3); J.hb.w = [1, 0.8, 1.15][Math.floor(t * 12) % 3]; }
        escribir();
      },
    };
    escribir();
    return api;
  }
  window.renna = window.renna || {};
  window.renna.personaje = { crear, POSES, CARAS };
})();
