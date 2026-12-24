/* A small calculator for the website. A button in the top bar opens it; until then it is hidden.
   Angles are in degrees. When a result has the form p + qτ with fractions p and q, that exact
   form is shown too. Loaded on every page through html.js.extra in project.ptx. */
(function () {
  'use strict';
  const TAU = (1 + Math.sqrt(5)) / 2;

  /* ---- numbers: v is the decimal value, e the exact form [a, b, c] = (a + bτ)/c, or null ---- */
  const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
  const LIMIT = 10n ** 40n;   // beyond this, only the decimal value is kept
  function exact(a, b, c) {
    [a, b, c] = [a, b, c].map(BigInt);
    if (!c || [a, b, c].some(x => x > LIMIT || x < -LIMIT)) return null;
    const g = gcd(gcd(a, b), c) * (c < 0n ? -1n : 1n);
    return [a / g, b / g, c / g];
  }
  function value([a, b, c]) {
    if (a * b >= 0n) return (Number(a) + Number(b) * TAU) / Number(c);
    // a and bτ nearly cancel: use (a + bτ)(a + b - bτ) = a² + ab - b², which is a whole number
    return Number(a * a + a * b - b * b) / (Number(a + b) - Number(b) * TAU) / Number(c);
  }
  const make = (v, e = null) => ({ v: e ? value(e) : v, e });
  const both = (x, y, f) => x.e && y.e ? f(...x.e, ...y.e) : null;
  const add = (x, y) => make(x.v + y.v, both(x, y, (a, b, c, p, q, r) => exact(a * r + p * c, b * r + q * c, c * r)));
  const neg = x => make(-x.v, x.e && exact(-x.e[0], -x.e[1], x.e[2]));
  const mul = (x, y) => make(x.v * y.v, both(x, y, (a, b, c, p, q, r) => exact(a * p + b * q, a * q + b * p + b * q, c * r)));
  function div(x, y) {
    if (y.v === 0) throw Error('Division by 0');
    // 1/(p + qτ) = (p + q - qτ) / (p² + pq - q²)
    const inv = y.e && exact((y.e[0] + y.e[1]) * y.e[2], -y.e[1] * y.e[2], y.e[0] * y.e[0] + y.e[0] * y.e[1] - y.e[1] * y.e[1]);
    return inv ? mul(x, make(0, inv)) : make(x.v / y.v);
  }
  function pow(x, y) {
    if (y.e && y.e[1] === 0n && y.e[2] === 1n && Math.abs(y.v) <= 200 && x.e) {
      let r = make(0, exact(1, 0, 1));
      for (let i = 0; i < Math.abs(y.v); i++) r = mul(r, x);
      if (r.e) return y.v < 0 ? div(make(0, exact(1, 0, 1)), r) : r;
    }
    if (x.v === 0 && y.v < 0) throw Error('Division by 0');
    return make(x.v ** y.v);
  }
  function modulo(x, y) {
    if (y.v === 0) throw Error('Division by 0');
    const v = x.v - y.v * Math.floor(x.v / y.v), whole = Number.isSafeInteger(x.v) && Number.isSafeInteger(y.v);
    return make(v, whole ? exact(v, 0, 1) : null);
  }
  function factorial(x) {
    if (!Number.isInteger(x.v) || x.v < 0) throw Error('n! needs a whole number');
    let r = 1;
    for (let i = 2; i <= Math.min(x.v, 171); i++) r *= i;
    return make(r, Number.isSafeInteger(r) ? exact(r, 0, 1) : null);
  }

  /* ---- functions; cosines of multiples of 36° are exact ---- */
  const COS = [[1, 0, 1], [0, 1, 2], [-1, 1, 2], [1, -1, 2], [0, -1, 2], [-1, 0, 1]].map(t => exact(...t));
  function cos(x) {
    const k = x.v / 36, m = ((k % 10) + 10) % 10;
    if (Number.isInteger(k)) return make(0, COS[Math.min(m, 10 - m)]);
    const d = ((x.v % 360) + 360) % 360;
    if (d === 60 || d === 300) return make(0, exact(1, 0, 2));
    if (d === 120 || d === 240) return make(0, exact(-1, 0, 2));
    if (d === 90 || d === 270) return make(0, exact(0, 0, 1));
    return make(Math.cos(d * Math.PI / 180));
  }
  const sin = x => { const c = cos(add(x, make(0, exact(-90, 0, 1)))); return c.e ? c : make(Math.sin((x.v % 360) * Math.PI / 180)); };
  function sqrt(x) {
    if (x.v < 0) throw Error('No real square root');
    if (x.e && x.e[1] === 0n) {
      const [a, , c] = x.e, m = Number(a * c), r = Math.round(Math.sqrt(m)), f = Math.round(Math.sqrt(m / 5));
      if (Number.isSafeInteger(m) && r * r === m) return make(0, exact(r, 0, c));
      if (Number.isSafeInteger(m) && 5 * f * f === m) return make(0, exact(-f, 2 * f, c));
    }
    return make(Math.sqrt(x.v));
  }
  const inDomain = (f, ok, message) => x => { if (!ok(x.v)) throw Error(message); return make(f(x.v)); };
  const deg = f => v => f(v) * 180 / Math.PI, unit = v => Math.abs(v) <= 1;
  const FUN = {
    sqrt, sin, cos,
    tan: x => { const c = cos(x); if (c.v === 0) throw Error('tan is not defined here'); return div(sin(x), c); },
    asin: inDomain(deg(Math.asin), unit, 'asin needs a number from −1 to 1'),
    acos: inDomain(deg(Math.acos), unit, 'acos needs a number from −1 to 1'),
    atan: x => make(deg(Math.atan)(x.v)),
    abs: x => x.v < 0 ? neg(x) : x,
    ln: inDomain(Math.log, v => v > 0, 'ln needs a positive number'),
    log: inDomain(Math.log10, v => v > 0, 'log needs a positive number'),
  };
  let ans = make(0, exact(0, 0, 1));
  const CONST = { tau: () => make(0, exact(0, 1, 1)), pi: () => make(Math.PI), e: () => make(Math.E), ans: () => ans };

  /* ---- reading an expression ---- */
  function tokens(text) {
    const t = text.toLowerCase().replace(/τ|φ/g, ' tau ').replace(/π/g, ' pi ').replace(/√/g, ' sqrt ').replace(/[×·]/g, '*').replace(/[÷:]/g, '/').replace(/[−–]/g, '-').replace(/°/g, ' ');
    const out = [], re = /\s*(?:(\d+\.?\d*(?:e[+-]?\d+)?|\.\d+)|(asin|acos|atan|sqrt|sin|cos|tan|abs|log|ln|mod|tau|ans|pi|e)|([-+*/^()!]))/y;
    const end = t.trimEnd().length;
    while (re.lastIndex < end) {
      const from = re.lastIndex, m = re.exec(t);
      if (!m) throw Error(`I cannot read “${t.slice(from).trim()}”`);
      out.push(m[1] !== undefined ? { n: m[1] } : { s: m[2] || m[3] });
    }
    return out;
  }
  function number(s) {
    const m = /^(\d*)\.?(\d*)$/.exec(s);
    return make(Number(s), m && m[2].length < 16 ? exact(m[1] + m[2], 0, 10n ** BigInt(m[2].length)) : null);
  }
  function evaluate(text) {
    const T = tokens(text);
    let i = 0;
    const is = s => i < T.length && T[i].s === s, take = s => is(s) && ++i > 0;
    const starts = () => i < T.length && (T[i].n !== undefined || T[i].s === '(' || T[i].s in FUN || T[i].s in CONST);
    function sum() {
      let x = product();
      for (;;) if (take('+')) x = add(x, product()); else if (take('-')) x = add(x, neg(product())); else return x;
    }
    function product() {
      let x = signed();
      for (;;) if (take('*')) x = mul(x, signed()); else if (take('/')) x = div(x, signed()); else if (take('mod')) x = modulo(x, signed()); else if (starts()) x = mul(x, power()); else return x;
    }
    function signed() { return take('-') ? neg(signed()) : take('+') ? signed() : power(); }
    function power() {
      let x = atom();
      while (take('!')) x = factorial(x);
      return take('^') ? pow(x, signed()) : x;
    }
    function atom() {
      const t = T[i++];
      if (!t) throw Error('Something is missing at the end');
      if (t.n !== undefined) return number(t.n);
      if (t.s === '(') { const x = sum(); if (!take(')') && i < T.length) throw Error('A bracket does not match'); return x; }
      if (t.s in CONST) return CONST[t.s]();
      if (t.s in FUN) return FUN[t.s](is('(') ? atom() : signed());
      throw Error(`“${t.s}” is in the wrong place`);
    }
    const x = sum();
    if (i < T.length) throw Error('A bracket does not match');
    if (!Number.isFinite(x.v)) throw Error('The result is too large, or not defined');
    return x;
  }

  /* ---- writing a result ---- */
  function decimal(v) {
    if (v !== 0 && (Math.abs(v) >= 1e12 || Math.abs(v) < 1e-6)) return v.toExponential(8).replace(/\.?0+e/, 'e').replace('e+', 'e').replace(/-/g, '−');
    return String(Number(v.toPrecision(12))).replace('-', '−');
  }
  function exactText(x) {
    if (!x.e || (x.e[1] === 0n && x.e[2] === 1n) || x.e.some(k => String(k).length > 16)) return '';
    const [a, b, c] = x.e, n = b < 0n ? -b : b, m = n === 1n ? '' : n;
    const top = b === 0n ? String(a) : a === 0n ? (b < 0n ? '-' : '') + m + 'τ' : `${a} ${b < 0n ? '−' : '+'} ${m}τ`;
    return (c === 1n ? top : a && b ? `(${top})/${c}` : `${top}/${c}`).replace(/-/g, '−');
  }
  const api = { evaluate, decimal, exactText };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }

  /* ---- the panel ---- */
  const KEYS = [
    ['τ', 'τ'], ['√', '√('], ['x^y', '^', 'power'], ['mod', ' mod '], ['⌫', null, 'delete'],
    ['sin', 'sin('], ['cos', 'cos('], ['tan', 'tan('], ['(', '('], [')', ')'],
    ['7', '7'], ['8', '8'], ['9', '9'], ['÷', '÷', 'divided by'], ['C', null, 'clear'],
    ['4', '4'], ['5', '5'], ['6', '6'], ['×', '×', 'times'], ['π', 'π'],
    ['1', '1'], ['2', '2'], ['3', '3'], ['−', '−', 'minus'], ['ans', 'ans', 'last result'],
    ['0', '0'], ['.', '.', 'decimal point'], ['!', '!', 'factorial'], ['+', '+', 'plus'], ['=', null, 'equals'],
  ];
  function build() {
    const bar = document.querySelector('.ptx-navbar-contents');
    if (!bar) return;
    const el = (tag, attrs, ...kids) => { const n = document.createElement(tag); for (const k in attrs) n.setAttribute(k, attrs[k]); n.append(...kids); return n; };
    const open = el('button', { type: 'button', id: 'calc-open', class: 'button calc-open', title: 'Calculator', 'aria-label': 'Calculator', 'aria-expanded': 'false', 'aria-controls': 'calc' });
    open.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8.5 7.5h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16.5h.01M12 16.5h.01M15.5 16.5h.01" stroke-linecap="round"/></svg>';
    const input = el('input', { type: 'text', id: 'calc-in', 'aria-label': 'Calculation', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', placeholder: 'for example 2cos(36) + τ^2' });
    const out = el('output', { id: 'calc-out', for: 'calc-in' }), log = el('ul', { id: 'calc-log', 'aria-label': 'Earlier results' });
    const close = el('button', { type: 'button', class: 'calc-close', 'aria-label': 'Close calculator' }, '×');
    const keys = el('div', { class: 'calc-keys' });
    const panel = el('section', { id: 'calc', role: 'dialog', 'aria-label': 'Calculator', hidden: '' }, el('div', { class: 'calc-head' }, el('strong', {}, 'Calculator'), el('span', {}, 'angles in degrees'), close), log, input, out, keys);
    if (matchMedia('(pointer: coarse)').matches) input.setAttribute('inputmode', 'none');   // the panel has its own keys

    const line = x => { const e = exactText(x); return decimal(x.v) + (e ? '  =  ' + e : ''); };
    function preview() {
      out.className = '';
      try { out.textContent = input.value.trim() ? '= ' + line(evaluate(input.value)) : ''; } catch { out.textContent = ''; }
    }
    function run() {
      if (!input.value.trim()) return;
      try {
        const x = evaluate(input.value), said = input.value.trim(), li = el('li', {}), again = el('button', { type: 'button', title: 'Use this calculation again' }, said);
        again.onclick = () => { input.value = said; preview(); input.focus(); };
        li.append(again, el('span', {}, '= ' + line(x))); log.append(li);
        while (log.children.length > 20) log.firstChild.remove();
        log.scrollTop = log.scrollHeight; ans = x; input.value = ''; out.textContent = '';
      } catch (e) { out.className = 'calc-error'; out.textContent = e.message; }
    }
    function type(s) {
      const a = input.selectionStart ?? input.value.length, b = input.selectionEnd ?? a;
      input.setRangeText(s, a, b, 'end'); preview(); input.scrollLeft = input.scrollWidth;
    }
    for (const [label, text, name] of KEYS) {
      const k = el('button', { type: 'button', class: /^[\d.]$/.test(label) ? 'num' : label === '=' ? 'eq' : 'op', ...(name ? { 'aria-label': name } : {}) });
      if (label === 'x^y') k.innerHTML = 'x<sup>y</sup>'; else k.textContent = label;
      k.onpointerdown = e => e.preventDefault();   // keep the cursor in the input
      k.onclick = () => {
        if (label === '=') run();
        else if (label === 'C') { input.value = ''; preview(); }
        else if (label === '⌫') { const a = input.selectionStart, b = input.selectionEnd; if (a !== b) type(''); else if (a) { input.setSelectionRange(a - 1, a); type(''); } }
        else type(text);
      };
      keys.append(k);
    }
    const show = on => { panel.hidden = !on; open.setAttribute('aria-expanded', on); (on ? input : open).focus({ preventScroll: true }); };
    open.onclick = () => show(panel.hidden);
    close.onclick = () => show(false);
    input.oninput = preview;
    panel.onkeyup = panel.onkeypress = e => e.stopPropagation();
    panel.onkeydown = e => {
      e.stopPropagation();   // the page has its own keyboard shortcuts
      if (e.key === 'Escape') show(false);
      if (e.key === 'Enter' && e.target === input) { e.preventDefault(); run(); }
    };
    (bar.querySelector('.nav-other-controls') || bar).prepend(open);
    document.body.append(panel);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build); else build();
})();
