// om-hf.js — adaptador para usar el motor de gramáticas de huashu-motion (runtime/clip, MIT) dentro de HyperFrames.
// Reemplaza al `om.js` de huashu con lo mínimo que clip.js pide: OM.vars, OM.clock, OM.ready y OM.region.
// No trae OM.cue (anclas a palabras de su locución) ni OM.sfx (sus efectos): aquí la voz y el sonido van por
// el flujo propio (ritmo.py, agregar_sfx.py). Escrito el 2026-12-12; OM.clock y OM.vars copian el comportamiento
// de huashu-motion runtime/om.js (MIT, © Huashu).
(() => {
  const OM = window.OM = window.OM || {};

  // Variables de la composición, con el tipo declarado (Studio puede devolver "1.5" como texto).
  OM.vars = () => {
    const api = window.__hyperframes && window.__hyperframes.getVariables;
    const v = { ...(api ? api() : {}) };
    let decl = [];
    try { decl = JSON.parse(document.documentElement.getAttribute('data-composition-variables') || '[]'); } catch (e) { decl = []; }
    for (const d of decl) {
      if (!d || !d.id) continue;
      if (!(d.id in v) && 'default' in d) v[d.id] = d.default;
      if (d.type === 'number' && typeof v[d.id] === 'string' && v[d.id].trim() !== '' && isFinite(Number(v[d.id]))) v[d.id] = Number(v[d.id]);
      if (d.type === 'boolean' && typeof v[d.id] === 'string') v[d.id] = v[d.id] === 'true';
    }
    return v;
  };

  // La línea de tiempo pausada mueve un proxy; cada búsqueda (render, cuadro fijo, Studio) redibuja el canvas
  // con draw(t), después de que el resto de los tweens de ese cuadro ya se aplicó.
  OM.clock = function (tl, draw, duration, at) {
    let t = 0, seeking = false;
    const p = {};
    Object.defineProperty(p, 't', { get: () => t, set: (v) => { t = v; if (!seeking) draw(v); } });
    tl.fromTo(p, { t: 0 }, { t: duration, duration, ease: 'none', immediateRender: false }, at || 0);
    const totalTime = tl.totalTime;
    tl.totalTime = function () {
      if (!arguments.length) return totalTime.call(this);
      seeking = true;
      let r; try { r = totalTime.apply(this, arguments); } finally { seeking = false; }
      draw(t);
      return r;
    };
    draw(0);
    return tl;
  };

  // HyperFrames espera las promesas de window.__hf.buildReady antes de capturar un cuadro (fuentes, imágenes).
  let n = 0;
  OM.ready = (promise) => {
    window.__hf = window.__hf || {};
    window.__hf.buildReady = window.__hf.buildReady || {};
    window.__hf.buildReady['clip-' + (n++)] = promise;
    return promise;
  };

  // Regiones clicables del Studio de huashu: aquí no se usan.
  OM.region = () => OM;
})();
