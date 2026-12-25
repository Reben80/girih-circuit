/* Reminders: words and symbols that are explained elsewhere in the book get a dotted line at their
   first use on a page. Hover, tap or press Enter to see a short meaning. To add one, add a line below,
   and if a picture helps, a line in PICTURES under the same pattern.

   This file is the page's html.js.extra (see project.ptx). It runs at the end of the page, before
   MathJax draws the formulas, so formulas can still be read as TeX. It also loads the calculator,
   because PreTeXt accepts only one extra script. */
(function () {
  'use strict';

  /* Pages, by file name without .html. A name ending in * stands for all pages that begin that way. */
  const PAPER = ['paper', 'paper-section-*', 'deeper', 'deeper-*', 'deep-*', 'practice'];
  const POINTS = ['deep-thm3', 'deep-single-side', 'practice'];

  /* pattern | meaning (HTML) | page that explains it | where the reminder appears */
  const WORDS = [
    ['decagons?', '<b>Decagon:</b> the regular ten-sided tile. All sides are 1, all corners are 144°.', 'sec-three-tiles.html#def-tiles',
      ['les-angles', 'golden', 'vectors', 'sec-roots', 'sec-symmetry', 'sec-rings', 'sec-tilings', 'paper-section-1', 'deep-lemma1', 'practice']],
    ['bowties?', '<b>Bowtie:</b> a tile with six sides of length 1, pinched in the middle. Its corners are 72° and 216°.', 'sec-three-tiles.html#def-tiles',
      ['les-angles', 'sec-irrational', 'exercises-golden', 'les-area', 'sec-ten', 'sec-symmetry', 'sec-zzeta', 'sec-tilings', 'paper-section-1', 'deep-thm3', 'practice']],
    ['bobbins?', '<b>Bobbin:</b> a tile with six sides of length 1, bulging outward. Its corners are 72° and 144°.', 'sec-three-tiles.html#def-tiles',
      ['sec-irrational', 'exercises-golden', 'les-area', 'sec-ten', 'exercises-complex', 'sec-symmetry', 'sec-tilings', 'paper-section-1', 'deep-thm3', 'practice']],
    ['rings? of (?:\\d+ )?decagons', '<b>Ring of decagons:</b> a closed chain of decagons, each joined to the next by a bowtie.', 'paper-section-2.html',
      ['les-angles', 'vectors', 'sec-rings', 'sec-tilings', 'deeper', 'deep-single-side']],
    ['rings?', '<b>Ring:</b> here, a closed chain of decagons, each joined to the next by a bowtie. (In Chapter 6, a ring is something else.)', 'paper-section-2.html',
      ['sec-symmetry', 'exercises-groups', 'exercises-golden', 'exercises-complex']],
    ['voids?', '<b>Void:</b> the empty region inside a ring of decagons.', 'paper-section-1.html',
      ['sec-irrational', ...PAPER]],
    ['fillings?', '<b>Filling:</b> bowties and bobbins that cover the void exactly, without gaps or overlaps.', 'sec-tilings.html#def-tiling', PAPER],
    ['connectors?', '<b>Connector:</b> a bowtie that joins two neighboring decagons of the ring.', 'paper-section-2.html',
      ['exercises-vectors', 'paper-section-3', 'paper-section-5', 'deep-lemma1', 'deep-thm3', 'deep-area', 'deeper-*', 'practice']],
    ['clean', '<b>Clean:</b> no two pieces of the ring overlap, and they touch only where they are joined on purpose.', 'paper-section-2.html', PAPER],
    ['wall', '<b>Wall:</b> all the fixed pieces of the ring, decagons and connectors together.', 'paper-section-2.html',
      ['paper-section-4', 'paper-section-6', 'paper-section-7', 'paper-section-8', 'deep-*', 'deeper-*', 'practice']],
    ['gap codes?', '<b>Gap code:</b> the list of gaps, one digit for each decagon. A gap is the number of sides of a decagon that face the void.', 'paper-section-2.html#paper-section-2-1',
      ['groups', 'sec-symmetry', 'exercises-groups', ...PAPER]],
    ['headings?', '<b>Heading:</b> the digit from 0 to 9 of the direction in which a step goes. One digit is a turn of 36°.', 'sec-ten.html#def-zeta',
      ['les-clock', 'sec-iso', 'paper-section-*', 'deep-*', 'deeper-*', 'practice']],
    ['narrow passage|passage', '<b>Passage:</b> the narrow space between decagons 0 and 7 of the ring of 14. It is about 0.363 high.', 'paper-section-4.html',
      ['paper-section-5', 'deep-*', 'deeper-*', 'practice']],
    ['certificates?', '<b>Certificate:</b> a written record of a search. Anyone can check it without repeating the search.', 'sec-search.html', PAPER],
    ['nodes?', '<b>Node:</b> one situation in a search. It shows which tiles have been placed so far.', 'sec-search.html',
      ['exercises-tilings', 'paper-section-7', 'deeper-*', 'practice']],
    ['apothems?', '<b>Apothem:</b> the distance from the center of a regular polygon to the middle of a side. For the decagon it is ρ ≈ 1.539.', 'les-trig.html#prop-decagon', ['les-trig', 'practice']],
    ['convex', '<b>Convex:</b> without dents. The segment between any two points of the shape stays inside it.', 'les-convex.html#def-convex',
      ['sec-three-tiles', 'sec-ten', 'deep-thm3', 'deeper-exact-arithmetic']],
    ['modulus', '<b>Modulus:</b> |<i>z</i>|, the length of the arrow <i>z</i>.', 'sec-complex-def.html#def-conj', ['les-complex', 'exercises-complex']],
    ['conjugates?', '<b>Conjugate:</b> <i>x</i> − <i>iy</i> for <i>x</i> + <i>iy</i>, the mirror image in the horizontal axis.', 'sec-complex-def.html#def-conj', ['les-complex', 'exercises-complex']],
    ['norms?', '<b>Norm:</b> <i>x</i> times its conjugate. For <i>p</i> + <i>q</i>τ it is <i>p</i>² + <i>pq</i> − <i>q</i>², a whole number.', 'sec-ztau.html#def-norm', ['exercises-rings']],
    ['golden integers?', '<b>Golden integers:</b> the numbers <i>p</i> + <i>q</i>τ with whole numbers <i>p</i> and <i>q</i>.', 'sec-ztau.html', ['sec-fields', 'exercises-rings', ...PAPER]],
    ['cosets?', '<b>Coset:</b> all products <i>a</i> ∗ <i>h</i>, where <i>a</i> is fixed and <i>h</i> runs through the subgroup.', 'sec-subgroups.html#thm-lagrange', ['sec-symmetry', 'exercises-groups']],
    ['orbits?', '<b>Orbit:</b> all places to which the group can move a thing.', 'sec-symmetry.html', ['exercises-groups']],
    ['stabilizers?', '<b>Stabilizer:</b> the moves in the group that leave a thing where it is.', 'sec-symmetry.html', ['exercises-groups']],
    ['roots? of unity', '<b>Root of unity:</b> a complex number with a power equal to 1. As arrows, these numbers point to the corners of a regular polygon.', 'sec-roots.html#def-root',
      ['sec-iso', 'sec-rings', 'sec-ztau', 'sec-zzeta', 'exercises-rings']],
    ['cross products?', '<b>Cross product:</b> <i>u</i>₁<i>v</i>₂ − <i>u</i>₂<i>v</i>₁. It is positive if <i>v</i> points to the left of <i>u</i>.', 'sec-products.html#def-dot',
      ['sec-zzeta', 'rings', 'sec-ztau', ...PAPER]],
    ['median formula', '<b>Median formula:</b> it gives the distance from a point <i>X</i> to the midpoint of <i>UV</i> from the three lengths <i>XU</i>, <i>XV</i> and <i>UV</i>.', 'sec-median.html#cor-median',
      ['paper-section-3', 'deep-lemma1', 'practice']]
  ];

  /* symbol in TeX | meaning | page that explains it | where. A formula shows a reminder for each of its symbols. */
  const SYMBOLS = [
    ['\\tau', '<b>τ</b> (tau) is the golden ratio, (1 + √5)/2 ≈ 1.618. It satisfies τ² = τ + 1.', 'les-golden.html#def-tau',
      ['les-trig', 'exercises-golden', 'les-area', 'exercises-vectors', 'sec-roots', 'sec-ten', 'exercises-complex', 'rings', 'sec-fields', 'sec-ztau', 'sec-zzeta', 'exercises-rings', 'sec-tilings', 'exercises-tilings', ...PAPER]],
    ['s', '<b><i>s</i></b> = sin 36° ≈ 0.588, the height of a side of length 1 that rises at 36°.', 'les-trig.html#cor-trig',
      ['exercises-golden', 'les-area', 'exercises-vectors', 'sec-ten', 'sec-zzeta', ...PAPER]],
    ['c', '<b><i>c</i></b> = cos 72° ≈ 0.309, the width of a side of length 1 that rises at 72°.', 'les-trig.html#cor-trig', ['exercises-vectors', 'paper-section-2']],
    ['\\z', '<b>ζ</b> (zeta) is the arrow of length 1 at 36°. Its power ζ<sup><i>k</i></sup> is the arrow at <i>k</i> · 36°.', 'sec-ten.html#def-zeta',
      ['exercises-complex', 'sec-iso', 'sec-fields', 'sec-zzeta', 'exercises-rings', ...PAPER]],
    ['\\rho', '<b>ρ</b> (rho) is the apothem of the decagon, the distance from its center to the middle of a side: about 1.539.', 'les-trig.html#prop-decagon', PAPER],
    ['L', '<b><i>L</i></b> = τ + 2 ≈ 3.618, the distance between the centers of neighboring decagons.', 'paper-section-2.html', ['deep-*', 'practice']],
    ['d', '<b><i>d</i></b> = √(20 − 5τ) ≈ 3.451. If all centers are at least this far apart, the ring is clean.', 'paper-section-3.html', ['paper-section-5', 'deep-*', 'practice']],
    ['R', '<b><i>R</i></b> ≈ 1.0745, the radius of a disk that contains a bowtie.', 'paper-section-3.html', ['deep-lemma1']],
    ['a', '<b><i>a</i></b> = <i>s</i>/τ ≈ 0.363, the height of the narrow passage.', 'paper-section-4.html', ['deep-single-side', 'practice']],
    ['\\delta', '<b>δ</b> (delta) ≈ 0.264, how far decagon 7 is shifted sideways above decagon 0.', 'paper-section-4.html', ['deep-single-side', 'practice']],
    ['Q', '<b><i>Q</i></b> is the point on side <i>CD</i> straight above the middle of side <i>AB</i>.', 'paper-section-4.html', POINTS],
    ['AB', '<b><i>AB</i></b> is the top side of decagon 0. It lies below the narrow passage.', 'paper-section-4.html', POINTS],
    ['CD', '<b><i>CD</i></b> is the bottom side of decagon 7. It lies above the narrow passage.', 'paper-section-4.html', POINTS],
    ['g_i', '<b><i>g<sub>i</sub></i></b> is a gap: the number of sides of decagon <i>i</i> that face the void.', 'paper-section-2.html#paper-section-2-1', ['deep-area', 'practice']],
    ['n', '<b><i>n</i></b> is the number of decagons in the ring.', 'paper-section-2.html', ['paper-section-6', 'paper-section-8', 'deep-single-side', 'deep-area', 'deeper-*', 'practice']],
    ['\\HE', '<b><i>H</i>.<i>E</i></b> is the ring of 14 decagons that cannot be filled.', 'paper-section-3.html#paper-section-3-1', ['deep-*', 'practice']],
    ['\\HO', '<b><i>H</i>.<i>O</i></b> is the ring of 15 decagons made in the same way as the ring of 14.', 'paper-section-3.html#paper-section-3-1', ['deep-*', 'practice']],
    ['A_c', '<b><i>A<sub>c</sub></i></b> is the area of the polygon through the centers of the decagons.', 'deep-area.html', ['practice']]
  ];

  /* ---- small pictures in the box, drawn to scale. Lengths are in sides of a tile, y points up. ---- */
  const TAU = (1 + Math.sqrt(5)) / 2, S36 = Math.sin(Math.PI / 5), RHO = TAU * TAU * S36;
  const FILL = { bowtie: '#f6b44b', bobbin: '#4fbfae', decagon: '#cfe4f7', connector: '#8397a8', void: '#d5efd8', pale: '#e8f1f8' };
  const dir = (k, r = 1) => [r * Math.cos(Math.PI * k / 5), r * Math.sin(Math.PI * k / 5)];
  const plus = (p, q) => [p[0] + q[0], p[1] + q[1]];
  const walk = (digits, turn = 0, start = [0, 0]) => digits.reduce((p, d) => [...p, plus(p[p.length - 1], dir(d + turn))], [start]).slice(0, -1);
  const BOWTIE = [0, 3, 2, 5, 8, 7], BOBBIN = [0, 3, 4, 5, 8, 9];
  const decagon = (c, turn = 0) => [...Array(10).keys()].map(k => plus(c, dir(k + turn, TAU)));
  const joint = (c, d) => { const p = walk(BOWTIE, d), t = plus(c, dir(d, TAU)); return p.map(q => plus(q, [t[0] - p[5][0], t[1] - p[5][1]])); };
  const xy = p => p[0].toFixed(3) + ',' + (-p[1]).toFixed(3);

  /* A picture with the corners (x0, y0) and (x1, y1), so many pixels wide. */
  function picture(x0, x1, y0, y1, px, draw) {
    const u = (x1 - x0) / px, out = [];
    draw({
      poly: (p, fill, stroke = '#1f2d3a', w = 1.2) => out.push(`<polygon points="${p.map(xy).join(' ')}" fill="${fill}" stroke="${stroke}" stroke-width="${w * u}" stroke-linejoin="round"/>`),
      line: (a, b, color = 'currentColor', w = 1.4, dash = '') => out.push(`<polyline points="${xy(a)} ${xy(b)}" fill="none" stroke="${color}" stroke-width="${w * u}" stroke-linecap="round"${dash && ` stroke-dasharray="${3 * u} ${3 * u}"`}/>`),
      arc: (c, r, a, b, color = 'currentColor') => out.push(`<polyline points="${[...Array(17).keys()].map(k => { const t = (a + (b - a) * k / 16) * Math.PI / 180; return xy(plus(c, [r * Math.cos(t), r * Math.sin(t)])); }).join(' ')}" fill="none" stroke="${color}" stroke-width="${1.2 * u}"/>`),
      dot: (p, color = 'currentColor', r = 2.4) => out.push(`<circle cx="${p[0]}" cy="${-p[1]}" r="${r * u}" fill="${color}"/>`),
      text: (p, t, color = 'currentColor', size = 12) => out.push(`<text x="${p[0]}" y="${-p[1]}" fill="${color}" font-size="${size * u}" text-anchor="middle" dominant-baseline="central">${t}</text>`)
    });
    return `<svg viewBox="${x0} ${-y1} ${x1 - x0} ${y1 - y0}" width="${px}" height="${Math.round((y1 - y0) / u)}" aria-hidden="true">${out.join('')}</svg>`;
  }
  const DARK = '#1f2d3a', RED = 'var(--gc-red)', GREEN = '#1c8a3c';
  const bowtie = () => picture(-0.3, 1.3, -0.32, 2.22, 78, g => {
    g.poly(walk(BOWTIE), FILL.bowtie);
    g.text([0.27, 0.17], '72°', DARK, 11); g.text([0.5, 0.95], '216°', DARK, 9); g.text([0.5, -0.19], '1');
  });
  const bobbin = () => picture(-1.45, 1.5, -1.0, 0.72, 116, g => {
    const p = walk(BOBBIN, 6, [-0.5, S36]);
    g.poly(p, FILL.bobbin); g.text([-0.78, 0], '72°', DARK, 11); g.text([-0.28, -0.38], '144°', DARK, 11); g.text([0, -0.8], '1');
  });
  const tenSides = () => picture(-1.8, 1.8, -2.02, 1.65, 96, g => { g.poly(decagon([0, 0]), FILL.decagon); g.text([-0.36, 1.22], '144°', DARK, 11); g.text([0, -1.8], '1'); });
  /* The smallest ring: five decagons. */
  const ring = part => () => picture(-5.5, 5.5, -5.2, 5.0, 112, g => {
    const c = [...Array(5).keys()].map(k => dir(2 * k + 0.5, (TAU + 2) / (2 * S36))), on = name => !part || part === name;
    if (part !== 'connector') g.poly(c, part === 'void' ? '#7fcf92' : FILL.void, 'none');
    c.forEach((p, k) => g.poly(joint(p, 2 * k + 4), on('connector') ? FILL.connector : '#d3dae0', DARK, 0.8));
    c.forEach(p => g.poly(decagon(p), on('decagon') ? FILL.decagon : '#eef3f7', DARK, 0.8));
  });
  const apothem = () => picture(-1.8, 1.8, -1.72, 1.65, 96, g => { g.poly(decagon([0, 0]), FILL.decagon); g.line([0, 0], [0, RHO], '#c8242b', 2.4); g.dot([0, 0], DARK); g.text([0.25, 0.72], 'ρ', '#c8242b', 14); });
  /* A right triangle with long side 1. */
  const right = (degrees, name, tall) => () => {
    const t = degrees * Math.PI / 180, x = Math.cos(t), y = Math.sin(t);
    return picture(-0.12, x + 0.28, -0.2, y + 0.1, tall ? 62 : 108, g => {
      g.poly([[0, 0], [x, 0], [x, y]], FILL.pale); g.arc([0, 0], 0.27, 0, degrees, DARK);
      if (tall) { g.text([0.17, 0.11], degrees + '°', DARK, 9); g.line([0, 0], [x, 0], RED, 3); g.text([x / 2, -0.12], name, RED, 13); }
      else { g.text([0.42, 0.13], degrees + '°', DARK, 11); g.line([x, 0], [x, y], RED, 3); g.text([x + 0.12, y / 2], name, RED, 14); }
      g.text(tall ? [0.02, 0.55] : [x / 2 - 0.07, y / 2 + 0.11], '1');
    });
  };
  const goldenTriangle = () => picture(-0.35, 1.35, -0.3, 1.62, 78, g => { g.poly([[0, 0], [1, 0], dir(2, TAU)], FILL.pale); g.text([0.5, 0.95], '36°', DARK, 9); g.text([0.5, -0.17], '1'); g.text([0.08, 0.85], 'τ', RED, 15); });
  const arrow = (g, a, b, color) => { const d = Math.atan2(b[1] - a[1], b[0] - a[0]), h = 0.13, back = t => plus(b, [-h * Math.cos(d + t), -h * Math.sin(d + t)]); g.line(a, b, color, 2); g.line(b, back(0.45), color, 2); g.line(b, back(-0.45), color, 2); };
  const zeta = () => picture(-0.1, 1.3, -0.15, 0.85, 104, g => { g.line([0, 0], [1.1, 0]); g.arc([0, 0], 0.35, 0, 36); arrow(g, [0, 0], dir(1), RED); g.text([0.52, 0.15], '36°', 'currentColor', 11); g.text([0.98, 0.68], 'ζ', RED, 15); });
  const directions = () => picture(-1.35, 1.35, -1.3, 1.3, 104, g => { for (let k = 0; k < 10; k++) { arrow(g, [0, 0], dir(k), 'currentColor'); g.text(dir(k, 1.2), k, RED, 12); } });
  const centers = () => picture(-1.8, 5.4, -1.75, 1.75, 150, g => { const b = [TAU + 2, 0]; g.poly(joint([0, 0], 0), FILL.connector); g.poly(decagon([0, 0]), FILL.decagon); g.poly(decagon(b), FILL.decagon); g.line([0, 0], b, '#c8242b', 2); g.dot([0, 0], DARK); g.dot(b, DARK); g.text([0.75, 0.42], 'L', '#c8242b', 13); });
  const mirror = () => picture(-0.2, 1.7, -0.95, 0.95, 90, g => { g.line([-0.1, 0], [1.6, 0], 'currentColor', 1); arrow(g, [0, 0], [1.2, 0.7], 'currentColor'); arrow(g, [0, 0], [1.2, -0.7], RED); g.text([1.42, 0.75], 'z'); g.text([1.42, -0.75], 'z̄', RED); });
  const passage = show => () => picture(-0.95, 1.25, -0.42, 0.78, 130, g => {
    const h = S36 / TAU, d = (7 - 4 * TAU) / 2, low = '#cfe4f7';
    g.poly([[-0.95, -0.42], [1.25, -0.42], [1.25, 0.78], [-0.95, 0.78]], FILL.void, 'none');
    g.poly([[-0.5, 0], [0.5, 0], plus([0.5, 0], dir(9)), plus([-0.5, 0], dir(6))], low); g.poly([[d - 0.5, h], [d + 0.5, h], plus([d + 0.5, h], dir(1)), plus([d - 0.5, h], dir(4))], low);
    const red = '#c8242b', bold = (a, b) => g.line(a, b, red, 3);
    if (show === 'AB') bold([-0.5, 0], [0.5, 0]);
    if (show === 'CD') bold([d - 0.5, h], [d + 0.5, h]);
    if (show === 'a' || show === 'Q') g.line([0, 0], [0, h], red, 2);
    if (show === 'a') g.text([0.12, h / 2], 'a', red, 13);
    if (show === 'Q') { g.dot([0, h], red, 3.4); g.text([0, h + 0.14], 'Q', red, 12); }
    if (show === 'δ') { g.line([-0.5, 0], [-0.5, h], DARK, 1, true); g.line([-0.5, h], [d - 0.5, h], red, 3); g.text([-0.5 + d / 2, h - 0.14], 'δ', red, 13); }
    if (show !== 'δ' && show !== 'a') { g.text([-0.6, 0.05], 'A', DARK, 11); g.text([0.6, 0.05], 'B', DARK, 11); g.text([d - 0.6, h - 0.05], 'C', DARK, 11); g.text([d + 0.6, h - 0.05], 'D', DARK, 11); }
  });
  /* One decagon with its two connectors: the green sides face the void. */
  const gap = () => picture(-2.7, 2.7, -1.75, 2.6, 112, g => {
    g.poly(joint([0, 0], 5), FILL.connector); g.poly(joint([0, 0], 1), FILL.connector); g.poly(decagon([0, 0]), FILL.decagon);
    [2, 3].forEach(k => { g.line(dir(k, TAU), dir(k + 1, TAU), GREEN, 4); g.text(dir(k + 0.5, 1.22), 4 - k, DARK, 11); });
  });

  const PICTURES = {
    'decagons?': tenSides, 'bowties?': bowtie, 'bobbins?': bobbin, 'rings? of (?:\\d+ )?decagons': ring(), 'rings?': ring(), 'voids?': ring('void'), 'connectors?': ring('connector'),
    'gap codes?': gap, 'g_i': gap, 'headings?': directions, 'apothems?': apothem, '\\rho': apothem, 'conjugates?': mirror, 'narrow passage|passage': passage(''),
    '\\tau': goldenTriangle, 's': right(36, 's'), 'c': right(72, 'c', true), '\\z': zeta, 'L': centers,
    'a': passage('a'), '\\delta': passage('δ'), 'Q': passage('Q'), 'AB': passage('AB'), 'CD': passage('CD')
  };

  // the introduction of a chapter is on a page such as golden-2.html
  const page = location.pathname.split('/').pop().replace(/\.html$/, '').replace(/^([a-z]+)-2$/, '$1');
  const here = list => list.some(p => p.endsWith('*') ? page.startsWith(p.slice(0, -1)) : p === page);
  const SKIP = 'a, button, h1, h2, h3, h4, h5, h6, .heading, .title, .codenumber, dfn, code, svg, script, .runestone, .gc-reminder, .toc, .process-math';

  /* The text of closed hints, solutions and stories comes last, so that the visible first use is marked. */
  const inOrder = nodes => [...nodes.filter(n => !n.parentElement.closest('details')), ...nodes.filter(n => n.parentElement.closest('details'))];

  const all = [];
  function mark(el, items) {
    el.classList.add('gc-reminder');
    el.tabIndex = 0;
    el.setAttribute('role', 'button');
    el.setAttribute('aria-expanded', 'false');
    el.dataset.reminder = all.push(items) - 1;   // a number survives when PreTeXt copies a figure into its enlarged view
  }

  function markWords(root) {
    for (const [pattern, meaning, link, pages] of WORDS) {
      if (!here(pages)) continue;
      const re = new RegExp('(?<![\\w-])(?:' + pattern + ')(?![\\w-])', 'i');
      const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      const texts = [];
      while (walker.nextNode()) if (re.test(walker.currentNode.data) && !walker.currentNode.parentElement.closest(SKIP)) texts.push(walker.currentNode);
      const first = inOrder(texts)[0];
      if (!first) continue;
      const m = re.exec(first.data), word = first.splitText(m.index);
      word.splitText(m[0].length);
      const span = document.createElement('span');
      word.replaceWith(span);
      span.append(word);
      mark(span, [[meaning, link, PICTURES[pattern]]]);
    }
  }

  function markSymbols(root) {
    const active = SYMBOLS.filter(s => here(s[3])).map(([symbol, meaning, link]) => ({
      meaning, link, draw: PICTURES[symbol], greek: symbol[0] === '\\',
      re: symbol[0] === '\\' ? new RegExp('\\' + symbol + '(?![a-zA-Z])') : new RegExp('(?<![A-Za-z_])' + symbol + '(?![A-Za-z_])')
    }));
    const formulas = inOrder([...root.querySelectorAll('.process-math')].filter(f => /^\s*\\\(/.test(f.textContent) && !f.parentElement.closest(SKIP)));
    for (const f of formulas) {
      const tex = f.textContent.replace(/\\(text|mathrm|mathbb)\s*(\{[^}]*\}|\w)/g, ' '), letters = tex.replace(/\\[a-zA-Z]+/g, ' ');
      const found = active.filter(s => s.re.test(s.greek ? tex : letters));
      if (!found.length) continue;
      found.forEach(s => active.splice(active.indexOf(s), 1));
      mark(f, found.map(s => [s.meaning, s.link, s.draw]));
    }
  }

  /* ---- the small box ---- */
  let box, owner = null, pinned = false, timer;

  function show(el, pin) {
    clearTimeout(timer);
    if (owner !== el) {
      hide();
      owner = el;
      box.innerHTML = all[el.dataset.reminder].map(([meaning, link, draw]) =>
        '<div>' + (draw ? draw() : '') + '<p>' + meaning + (link.split(".html")[0] === page && !link.includes('#') ? '' : ' <a href="' + link + '">Read more</a>') + '</p></div>').join('');
      (el.closest('dialog') || document.body).append(box);
      box.hidden = false;
      el.setAttribute('aria-expanded', 'true');
      el.setAttribute('aria-describedby', box.id);
      const r = el.getClientRects()[0] || el.getBoundingClientRect();
      const width = document.documentElement.clientWidth;
      box.style.left = Math.max(8, Math.min(r.left + r.width / 2 - box.offsetWidth / 2, width - box.offsetWidth - 8)) + scrollX + 'px';
      // above the word, unless that leaves the screen or hides a heading and there is room below
      const above = r.top - box.offsetHeight - 6, below = r.bottom + 6, b = box.getBoundingClientRect();
      const hides = [...root.querySelectorAll('.heading')].some(h => { const q = h.getBoundingClientRect(); return q.height && q.left < b.right && q.right > b.left && q.top < r.top - 6 && q.bottom > above; });
      const fits = below + box.offsetHeight < innerHeight - (width < 800 ? 50 : 0);
      box.style.top = (above > 44 && !(hides && fits) ? above : below) + scrollY + 'px';
    }
    pinned = pin || pinned;
  }
  function hide() {
    clearTimeout(timer);
    if (!owner) return;
    owner.setAttribute('aria-expanded', 'false');
    owner.removeAttribute('aria-describedby');
    owner = null;
    pinned = false;
    box.hidden = true;
  }
  const hideSoon = () => { clearTimeout(timer); if (!pinned) timer = setTimeout(hide, 250); };
  const target = e => e.target.closest && e.target.closest('.gc-reminder');

  function listen() {
    box = document.createElement('div');
    box.id = 'gc-reminder-box';
    box.setAttribute('role', 'tooltip');
    box.hidden = true;
    document.body.append(box);
    document.addEventListener('pointerover', e => {
      if (e.pointerType !== 'mouse') return;
      if (target(e)) { if (!pinned) show(target(e), false); } else if (box.contains(e.target)) clearTimeout(timer); else hideSoon();
    });
    document.addEventListener('click', e => {
      const el = target(e);
      if (el) { if (owner === el && pinned) hide(); else { if (owner !== el) hide(); show(el, true); } } else if (!box.contains(e.target)) hide();
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape') hide();
      else if ((e.key === 'Enter' || e.key === ' ') && e.target.classList && e.target.classList.contains('gc-reminder')) {
        e.preventDefault();
        if (owner === e.target && pinned) hide(); else show(e.target, true);
      }
    });
    addEventListener('resize', hide);
  }

  const root = document.querySelector('.ptx-content');
  if (root) {
    markWords(root);
    markSymbols(root);
    if (root.querySelector('.gc-reminder')) listen();
  }

  const calculator = document.createElement('script');
  calculator.src = 'external/calculator/calculator.js?v=1';
  document.body.append(calculator);
})();
