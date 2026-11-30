// Ayudas de animación compartidas (requieren el global M = Motion.film(...)).
// Pistas de claves: una sola llamada M.kf por elemento y propiedad.
const K = {};
function P(sel, prop, v0, opts) { K[sel + '|' + prop] = { sel, prop, keys: [[0, v0]], opts: opts || {} }; }
function last(sel, prop) { const k = K[sel + '|' + prop]; if (!k) throw new Error('sin pista ' + sel + ' ' + prop); return k.keys[k.keys.length - 1]; }
function to(sel, prop, f, val, ease) { const l = last(sel, prop); if (f < l[0]) throw new Error('orden ' + sel + ' ' + prop + ' ' + f + '<' + l[0]);
  K[sel + '|' + prop].keys.push(ease ? [f, val, ease] : [f, val]); }
function hold(sel, prop, f) { to(sel, prop, f, last(sel, prop)[1]); }
function step(sel, prop, f, val) { hold(sel, prop, f); to(sel, prop, f, val); }
function flush() { for (const id in K) { const k = K[id]; if (k.keys.length > 1) M.kf(k.sel, k.prop, k.keys, k.opts); } }

// Personaje: crea el HTML del caminante con envolturas (x, profundidad, salto, inclinación, rebote, aplastado).
function walkerHTML(c, extra) {
  return '<div id="' + c + '-walker" class="walker"><div id="' + c + '-depth" class="fill"><div class="gshadow" id="' + c + '-gsh"></div>' +
    '<div id="' + c + '-hop" class="fill"><div id="' + c + '-lean" class="fill lean"><div id="' + c + '-bob" class="fill"><div id="' + c + '-squash" class="fill squash">' +
    '<div id="' + c + '-host" class="fill"></div>' + (extra || '') + '</div></div></div></div></div></div>';
}
function mountCharacter(c, tipo, tapeLen) {
  document.getElementById(c + '-host').innerHTML = personajeSVG({ tipo: tipo, tapeLen: tapeLen || 70 }).replace(/id="p-/g, 'id="' + c + '-');
}
function rig(c, o) {
  o = o || {};
  const s = n => '#' + c + '-' + n;
  gsap.set(s('legL'), { svgOrigin: '169 470' }); gsap.set(s('legR'), { svgOrigin: '231 470' });
  gsap.set(s('armL'), { svgOrigin: '128 312' }); gsap.set(s('armR'), { svgOrigin: '272 312' });
  gsap.set(s('head'), { svgOrigin: '200 312' }); gsap.set(s('eyes'), { svgOrigin: '200 196' });
  gsap.set(s('strip'), { svgOrigin: '372 467' }); gsap.set(s('shadow'), { opacity: 0 });
  if (document.querySelector(s('pony'))) { gsap.set(s('pony'), { svgOrigin: '270 120' }); P(s('pony'), 'rotation', 0); }
  P(s('walker'), 'x', o.x || 0); P(s('depth'), 'y', o.depth || 0); P(s('hop'), 'y', o.hop || 0); P(s('lean'), 'rotation', 0); P(s('bob'), 'y', 0);
  P(s('squash'), 'scaleY', 1); P(s('gsh'), 'scale', 1);
  ['legL', 'legR', 'armL', 'armR', 'head'].forEach(n => P(s(n), 'rotation', 0));
  P(s('pupL'), 'x', o.pup || 0); P(s('pupR'), 'x', o.pup || 0); P(s('pupL'), 'y', o.pupY || 0); P(s('pupR'), 'y', o.pupY || 0);
  P(s('brows'), 'y', 0); P(s('eyes'), 'scaleY', 1); P(s('mouth'), 'opacity', 1); P(s('mouthO'), 'opacity', 0); P(s('strip'), 'scaleX', o.strip || 0);
  return s;
}
function limbs(s, f, L, ease) { for (const n in L) to(s(n), 'rotation', f, L[n], ease); }
function runCycle(s, a, b, o) {
  o = Object.assign({ period: 12, leg: 24, arm: 24, armR: 12, bob: 14 }, o || {});
  const h = o.period / 2; let k = 1;
  for (let f = a + h; f <= b; f += h) {
    limbs(s, f, { legL: o.leg * k, legR: -o.leg * k, armL: o.arm * k, armR: -o.armR * k }, 'softInOut');
    to(s('bob'), 'y', f - h / 2, -o.bob, 'softLand'); to(s('bob'), 'y', f, 0, 'gentleIn');
    if (o.pony) to(s('pony'), 'rotation', f, 7 * k, 'softInOut');
    k = -k;
  }
}
function hop(s, t0, apex, t1, height, dTo) {
  to(s('squash'), 'scaleY', t0 - 2, 1); to(s('squash'), 'scaleY', t0, .86, 'softLand'); to(s('squash'), 'scaleY', t0 + 3, 1.06, 'whip');
  to(s('squash'), 'scaleY', apex, 1, 'softInOut'); to(s('squash'), 'scaleY', t1, 1.03); to(s('squash'), 'scaleY', t1 + 2, .84, 'whip');
  to(s('squash'), 'scaleY', t1 + 6, 1, 'softLand');
  hold(s('hop'), 'y', t0); to(s('hop'), 'y', apex, -height, 'softLand'); to(s('hop'), 'y', t1, 0, 'gentleIn');
  if (dTo != null) { hold(s('depth'), 'y', t0); to(s('depth'), 'y', t1, dTo, 'softInOut'); }
  limbs(s, t0, { legL: 0, legR: 0, armL: 0, armR: 0 }, 'softInOut');
  limbs(s, t0 + 4, { legL: 26, legR: -30, armL: 62, armR: -34 }, 'whip');
  limbs(s, t1 - 2, { legL: 20, legR: -22, armL: 48, armR: -26 }, 'softInOut');
  limbs(s, t1 + 2, { legL: 0, legR: 0, armL: 12, armR: -6 }, 'softLand');
  hold(s('bob'), 'y', t0);
  hold(s('gsh'), 'scale', t0); to(s('gsh'), 'scale', apex, .62, 'softLand'); to(s('gsh'), 'scale', t1, 1, 'gentleIn');
}
const TALK = [4, 3, 5, 4, 3, 6, 4, 5, 3, 4];
function talk(s, a, b) { let f = a, i = 0, open = true;
  while (f < b - 2) { step(s('mouth'), 'opacity', f, open ? 0 : 1); step(s('mouthO'), 'opacity', f, open ? 1 : 0); f += TALK[i++ % TALK.length]; open = !open; }
  step(s('mouth'), 'opacity', b, 1); step(s('mouthO'), 'opacity', b, 0); }
function blink(s, f) { hold(s('eyes'), 'scaleY', f); to(s('eyes'), 'scaleY', f + 2, .1); to(s('eyes'), 'scaleY', f + 4, 1); }
function look(s, f, x, y, ease) { ['pupL', 'pupR'].forEach(n => { to(s(n), 'x', f, x, ease || 'softLand'); to(s(n), 'y', f, y, ease || 'softLand'); }); }
function breathe(s, a, b) { for (let f = a + 20, k = 1; f <= b; f += 20, k = -k) to(s('squash'), 'scaleY', f, k > 0 ? 1.018 : 1, 'softInOut'); }
function wave(s, a, b, arm) { arm = arm || 'armL'; const hi = arm === 'armL' ? 150 : -150, lo = arm === 'armL' ? 118 : -118;
  limbs(s, a, { [arm]: hi }, 'whip'); for (let f = a + 8, k = -1; f <= b; f += 8, k = -k) limbs(s, f, { [arm]: k > 0 ? hi : lo }, 'softInOut'); }

// Globo de diálogo: entra con rebote desde la cola y sale rápido.
function bubble(id, a, b, ox) {
  gsap.set(id, { transformOrigin: ox + 'px 120%' });
  M.enter(id, { at: a, frames: 10, ease: 'snapSettle', from: { scale: .4, y: 30 } });
  if (b != null) M.exit(id, { at: b, frames: 6, ease: 'accelExit', to: { scale: .7, y: 20 }, hide: true });
}
function bubbleHTML(id, text, left, top, tail, cls) {
  return '<div id="' + id + '" class="bub ' + (cls || '') + '" style="left:' + left + 'px;top:' + top + 'px">' + text +
    '<svg class="tail" style="left:' + tail + 'px"><polygon points="0,0 56,0 6,44"/></svg></div>';
}
// Pasos de la calle: velocidad por cuadro -> desplazamiento acumulado.
function trackFromSpeed(N, v) { const TX = [0]; for (let f = 1; f <= N; f++) TX[f] = TX[f - 1] - v(f - 1); return TX; }
