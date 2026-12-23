/* Shared helpers for the interactive pictures: tile geometry and SVG drawing. */
const TAU = (1 + Math.sqrt(5)) / 2, S36 = Math.sin(Math.PI / 5), STEP = TAU + 2;
const mod = (a, n) => ((a % n) + n) % n;
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const dir = k => [Math.cos(Math.PI * k / 5), Math.sin(Math.PI * k / 5)];
const add = (p, q, t = 1) => [p[0] + t * q[0], p[1] + t * q[1]];
const cross = (u, v) => u[0] * v[1] - u[1] * v[0];
const BOWTIE = [0, 3, 2, 5, 8, 7], BOBBIN = [0, 3, 4, 5, 8, 9];

/* Tile with its first side starting at z in direction d. Options 0-2: bowtie, 3-5: bobbin. */
function tile(option, d, z) {
  const w = option < 3 ? BOWTIE : BOBBIN, r = option % 3, pts = [z], dirs = [];
  for (let i = 0; i < 6; i++) {
    dirs.push(mod(d + w[(i + r) % 6] - w[r], 10));
    if (i < 5) pts.push(add(pts[i], dir(dirs[i])));
  }
  const at = k => pts[mod(k - r, 6)];
  const parts = option < 3 ? [[at(0), at(1), at(2), at(5)], [at(5), at(2), at(3), at(4)]] : [pts];
  return { kind: option < 3 ? 'bowtie' : 'bobbin', pts, dirs, parts };
}
function decagon(c) {
  const pts = [...Array(10).keys()].map(k => add(c, dir(k), TAU));
  return { kind: 'decagon', pts, parts: [pts] };
}
/* Decagons and connectors of a ring, from its headings (decagon 0 at the origin). */
function ring(headings) {
  const centers = [[0, 0]];
  headings.forEach(j => centers.push(add(centers[centers.length - 1], dir(j), STEP)));
  const end = centers.pop(), decagons = centers.map(decagon);
  const connectors = headings.map((j, i) => {
    const t = tile(0, j, [0, 0]), shift = add(add(centers[i], dir(j), TAU), t.pts[5], -1);
    return tile(0, j, shift);
  });
  return { centers, end, decagons, connectors, closes: Math.hypot(...end) < 1e-6 };
}
function headings(code) {
  const j = [0];
  for (let i = 1; i < code.length; i++) j.push(mod(j[i - 1] + 3 - code[i], 10));
  return j;
}
/* Area common to two convex polygons, by clipping one with the sides of the other. */
function clipArea(P, Q) {
  let out = P;
  for (let i = 0; i < Q.length && out.length; i++) {
    const a = Q[i], e = add(Q[(i + 1) % Q.length], a, -1), side = p => cross(e, add(p, a, -1)), next = [];
    for (let k = 0; k < out.length; k++) {
      const p = out[k], q = out[(k + 1) % out.length], sp = side(p), sq = side(q);
      if (sp >= 0) next.push(p);
      if (sp * sq < 0) next.push(add(p, add(q, p, -1), sp / (sp - sq)));
    }
    out = next;
  }
  return Math.abs(shoelace(out));
}
function shoelace(p) {
  let s = 0;
  for (let i = 0; i < p.length; i++) s += cross(p[i], p[(i + 1) % p.length]);
  return s / 2;
}
const overlap = (a, b) => {
  let s = 0;
  for (const p of a.parts) for (const q of b.parts) s += clipArea(p, q);
  return s;
};

/* ---- drawing: coordinates have y pointing up ---- */
const $ = id => document.getElementById(id);
const query = new URLSearchParams(location.search);
class Stage {
  constructor(svg, x0, x1, y0, y1) { this.svg = svg; this.view(x0, x1, y0, y1); }
  view(x0, x1, y0, y1) {
    this.unit = Math.max(x1 - x0, y1 - y0) / 100;
    this.svg.setAttribute('viewBox', `${x0} ${-y1} ${x1 - x0} ${y1 - y0}`);
  }
  clear() { this.svg.replaceChildren(); }
  el(name, attrs, parent = this.svg) {
    const e = document.createElementNS('http://www.w3.org/2000/svg', name);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    parent.append(e);
    return e;
  }
  poly(pts, fill = 'none', stroke = 'var(--ink)', w = 0.3, more = {}) {
    return this.el('polygon', { points: pts.map(p => `${p[0]},${-p[1]}`).join(' '), fill, stroke, 'stroke-width': w * this.unit, 'stroke-linejoin': 'round', ...more });
  }
  line(a, b, stroke = 'var(--ink)', w = 0.3, more = {}) {
    return this.el('line', { x1: a[0], y1: -a[1], x2: b[0], y2: -b[1], stroke, 'stroke-width': w * this.unit, 'stroke-linecap': 'round', ...more });
  }
  arrow(a, b, stroke = 'var(--ink)', w = 0.5) {
    const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (len < 1e-9) return;
    const u = [(b[0] - a[0]) / len, (b[1] - a[1]) / len], h = Math.min(3 * this.unit, len * 0.4), m = add(b, u, -h), v = [-u[1], u[0]];
    this.line(a, m, stroke, w);
    this.poly([b, add(m, v, h * 0.4), add(m, v, -h * 0.4)], stroke, 'none');
  }
  dot(p, fill = 'var(--ink)', r = 1, more = {}) {
    return this.el('circle', { cx: p[0], cy: -p[1], r: r * this.unit, fill, ...more });
  }
  text(p, t, size = 3.4, fill = 'var(--ink)', more = {}) {
    const e = this.el('text', { x: p[0], y: -p[1], fill, 'font-size': size * this.unit, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'pointer-events': 'none', ...more });
    e.textContent = t;
    return e;
  }
  axes(r) {
    this.line([-r, 0], [r, 0], 'var(--line)', 0.2);
    this.line([0, -r], [0, r], 'var(--line)', 0.2);
  }
  point(ev) {
    const p = new DOMPoint(ev.clientX, ev.clientY).matrixTransform(this.svg.getScreenCTM().inverse());
    return [p.x, -p.y];
  }
  /* A point that can be dragged, or moved with the arrow keys. */
  handle(p, fill, name, move) {
    const c = this.dot(p, fill, 2, { class: 'handle', tabindex: 0, role: 'slider', 'aria-label': name, 'aria-valuetext': `${p[0].toFixed(2)}, ${p[1].toFixed(2)}`, 'aria-valuenow': p[0].toFixed(2), stroke: 'white', 'stroke-width': 0.5 * this.unit });
    c.dataset.name = name;
    c.addEventListener('pointerdown', ev => {
      ev.preventDefault();
      const go = e => move(this.point(e)), stop = () => { removeEventListener('pointermove', go); removeEventListener('pointerup', stop); removeEventListener('pointercancel', stop); };
      addEventListener('pointermove', go); addEventListener('pointerup', stop); addEventListener('pointercancel', stop);
    });
    c.addEventListener('keydown', ev => {
      const d = { ArrowLeft: [-0.1, 0], ArrowRight: [0.1, 0], ArrowUp: [0, 0.1], ArrowDown: [0, -0.1] }[ev.key];
      if (!d) return;
      ev.preventDefault();
      move(add(p, d));
      this.svg.querySelector(`[data-name="${name}"]`)?.focus();
    });
    return c;
  }
  piece(t, more = {}) {
    return this.poly(t.pts, `var(--${{ bowtie: 'bow', bobbin: 'bob', decagon: 'dec' }[t.kind]})`, 'var(--ink)', 0.25, more);
  }
}
function bounds(polys, pad) {
  const x = polys.flat().map(p => p[0]), y = polys.flat().map(p => p[1]);
  return [Math.min(...x) - pad, Math.max(...x) + pad, Math.min(...y) - pad, Math.max(...y) + pad];
}
const num = (x, d = 2) => (Math.abs(x) < 0.5 * 10 ** -d ? 0 : x).toFixed(d).replace('-', '−');
const verdict = (e, ok, text) => { e.className = 'msg ' + (ok ? 'ok' : 'no'); e.textContent = text; };
const golden = (p, q) => q === 0 ? num(p, 0) : (p ? num(p, 0) + (q < 0 ? ' − ' : ' + ') : (q < 0 ? '−' : '')) + (Math.abs(q) === 1 ? '' : Math.abs(q)) + 'τ';
