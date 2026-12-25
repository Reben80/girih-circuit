/* Reminders: words and symbols that are explained elsewhere in the book get a dotted line at their
   first use on a page. Hover, tap or press Enter to see a short meaning. To add one, add a line below.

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
    ['s', '<b><i>s</i></b> = sin 36° ≈ 0.588', 'les-trig.html#cor-trig',
      ['exercises-golden', 'les-area', 'exercises-vectors', 'sec-ten', 'sec-zzeta', ...PAPER]],
    ['c', '<b><i>c</i></b> = cos 72° ≈ 0.309', 'les-trig.html#cor-trig', ['exercises-vectors', 'paper-section-2']],
    ['\\z', '<b>ζ</b> (zeta) is the arrow of length 1 at 36°. Its power ζ<sup><i>k</i></sup> is the arrow at <i>k</i> · 36°.', 'sec-ten.html#def-zeta',
      ['exercises-complex', 'sec-iso', 'sec-fields', 'sec-zzeta', 'exercises-rings', ...PAPER]],
    ['\\rho', '<b>ρ</b> (rho) is the apothem of the decagon, the distance from its center to the middle of a side: about 1.539.', 'les-trig.html#prop-decagon', PAPER],
    ['L', '<b><i>L</i></b> = τ + 2 ≈ 3.618, the distance between the centers of neighboring decagons.', 'paper-section-2.html', ['deep-*', 'practice']],
    ['d', '<b><i>d</i></b> = √(20 − 5τ) ≈ 3.451. If all centers are at least this far apart, the ring is clean.', 'paper-section-3.html', ['paper-section-5', 'deep-*', 'practice']],
    ['R', '<b><i>R</i></b> ≈ 1.075, the radius of a disk that contains a bowtie.', 'paper-section-3.html', ['deep-lemma1']],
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
      mark(span, [[meaning, link]]);
    }
  }

  function markSymbols(root) {
    const active = SYMBOLS.filter(s => here(s[3])).map(([symbol, meaning, link]) => ({
      meaning, link, greek: symbol[0] === '\\',
      re: symbol[0] === '\\' ? new RegExp('\\' + symbol + '(?![a-zA-Z])') : new RegExp('(?<![A-Za-z_])' + symbol + '(?![A-Za-z_])')
    }));
    const formulas = inOrder([...root.querySelectorAll('.process-math')].filter(f => /^\s*\\\(/.test(f.textContent) && !f.parentElement.closest(SKIP)));
    for (const f of formulas) {
      const tex = f.textContent.replace(/\\(text|mathrm|mathbb)\s*(\{[^}]*\}|\w)/g, ' '), letters = tex.replace(/\\[a-zA-Z]+/g, ' ');
      const found = active.filter(s => s.re.test(s.greek ? tex : letters));
      if (!found.length) continue;
      found.forEach(s => active.splice(active.indexOf(s), 1));
      mark(f, found.map(s => [s.meaning, s.link]));
    }
  }

  /* ---- the small box ---- */
  let box, owner = null, pinned = false, timer;

  function show(el, pin) {
    clearTimeout(timer);
    if (owner !== el) {
      hide();
      owner = el;
      box.innerHTML = all[el.dataset.reminder].map(([meaning, link]) =>
        '<p>' + meaning + (link.split(".html")[0] === page && !link.includes('#') ? '' : ' <a href="' + link + '">Read more</a>') + '</p>').join('');
      (el.closest('dialog') || document.body).append(box);
      box.hidden = false;
      el.setAttribute('aria-expanded', 'true');
      el.setAttribute('aria-describedby', box.id);
      const r = el.getClientRects()[0] || el.getBoundingClientRect();
      const width = document.documentElement.clientWidth;
      box.style.left = Math.max(8, Math.min(r.left + r.width / 2 - box.offsetWidth / 2, width - box.offsetWidth - 8)) + scrollX + 'px';
      const above = r.top - box.offsetHeight - 6;
      box.style.top = (above > 44 ? above : r.bottom + 6) + scrollY + 'px';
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
