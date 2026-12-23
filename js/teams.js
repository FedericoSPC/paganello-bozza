// Pagina Teams: in ogni anno una divisione alla volta (capsule). Un'unica ricerca, nella testata (sopra le
// annate), cerca per squadra o nazione su OGNI annata e divisione e mostra i risultati raggruppati per edizione.
// Su telefono l'archivio è compresso al podio (+ SOTG) con "Vedi tutta". Si apre un anno con teams.html#y2026.
(() => {
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');

  // --- In ogni anno: una divisione alla volta (capsule) ---
  document.querySelectorAll('[data-teamlist]').forEach((box) => {
    const pills = [...box.querySelectorAll('[data-pick]')];
    const blocks = [...box.querySelectorAll('[data-block]')];
    if (!pills.length) return;
    let div = pills[0].dataset.pick;
    const show = () => blocks.forEach((b) => { b.hidden = b.dataset.block !== div; });
    const bar = box.querySelector('.tm-tools');
    pills.forEach((p) => p.addEventListener('click', () => {
      div = p.dataset.pick;
      // Se le capsule sono ferme sotto la nav, la nuova divisione si legge dall'inizio
      if (bar?.classList.contains('is-stuck')) box.querySelector('.tm-cols')?.scrollIntoView({ block: 'start' });
      pills.forEach((x) => x.setAttribute('aria-pressed', String(x === p)));
      show();
    }));
    show();
  });

  // "Vedi tutta la classifica" (telefono, archivio)
  document.querySelectorAll('[data-more]').forEach((btn) => {
    const more = btn.textContent;
    btn.addEventListener('click', () => {
      const block = btn.closest('[data-block]');
      const open = block.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? btn.dataset.less : more;
    });
  });

  // --- Ricerca globale: squadra o nazione in ogni annata e divisione ---
  const gs = document.querySelector('[data-global-search]');
  const results = document.querySelector('[data-results]');
  if (gs && results) {
    const body = results.querySelector('[data-results-body]');
    const count = results.querySelector('[data-results-count]');
    const none = results.querySelector('[data-results-none]');
    const L_TEAMS = results.dataset.lTeams || 'teams';
    const L_ED = results.dataset.lEditions || 'editions';

    // Indice di tutte le righe: archivio (anni passati) + anno in corso quando la lista è pubblica.
    // L'anno in corso compare solo se la sua lista (.tm-cur) non è nascosta dalla fase (phase.js gira prima).
    const index = [];
    document.querySelectorAll('.tm-year').forEach((panel) => {
      const year = panel.id.replace(/^y/, '');
      if (!/^\d{4}$/.test(year)) return;
      panel.querySelectorAll('.tm-block').forEach((block) => {
        const d = block.dataset.block;
        block.querySelectorAll('[data-row]').forEach((li) => {
          const nameEl = li.querySelector('.tm-row__team');
          const natEl = li.querySelector('.tm-nat');
          index.push({
            year, div: d, li, gate: li.closest('.tm-cur'),
            name: norm(nameEl ? nameEl.textContent.trim() : ''),
            nat: norm(natEl ? natEl.textContent.trim() : ''),
            natT: norm(natEl ? (natEl.title || '') : ''),
          });
        });
      });
    });

    const render = (q) => {
      body.textContent = '';
      const groups = new Map();           // anno -> [righe clonate]
      let n = 0;
      for (const it of index) {
        if (it.gate && it.gate.hidden) continue;                 // lista dell'anno in corso non pubblica
        const ok = it.name.includes(q) || it.nat === q || (it.natT && it.natT.includes(q));
        if (!ok) continue;
        if (!groups.has(it.year)) groups.set(it.year, []);
        const li = it.li.cloneNode(true);
        li.hidden = false;
        const team = li.querySelector('.tm-row__team');
        if (team) team.insertAdjacentHTML('beforeend', `<span class="tm-row__div">${it.div}</span>`);
        groups.get(it.year).push(li);
        n++;
      }
      for (const [year, rows] of groups) {
        const sec = document.createElement('section');
        sec.className = 'tm-rgroup';
        const h = document.createElement('h3');
        h.className = 'tm-rgroup__y';
        h.textContent = year;
        const ol = document.createElement('ol');
        ol.className = 'tm-rank tm-rgroup__list';
        rows.forEach((li) => ol.appendChild(li));
        sec.append(h, ol);
        body.appendChild(sec);
      }
      none.hidden = n > 0;
      count.hidden = n === 0;
      count.textContent = `${n} ${L_TEAMS} · ${groups.size} ${L_ED}`;
    };

    const apply = () => {
      const q = norm(gs.value.trim());
      const active = q.length >= 2;       // meno di 2 caratteri: nessuna ricerca
      document.body.classList.toggle('is-gsearch', active);
      results.hidden = !active;
      if (active) render(q); else body.textContent = '';
    };
    gs.addEventListener('input', apply);
    gs.addEventListener('keydown', (e) => { if (e.key === 'Escape') { gs.value = ''; apply(); } });
    apply();
  }

  // --- Capsule delle divisioni: quando restano ferme sotto la nav diventano una capsula (come 2027 e About) ---
  const bars = [...document.querySelectorAll('.tm-tools')];
  let ticking = false;
  const check = () => {
    ticking = false;
    bars.forEach((bar) => {
      if (!bar.offsetParent) return bar.classList.remove('is-stuck');
      const top = parseFloat(getComputedStyle(bar).top) || 0;
      bar.classList.toggle('is-stuck', window.scrollY > 0 && bar.getBoundingClientRect().top <= top + 0.5);
    });
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
  addEventListener('resize', check);
  document.addEventListener('click', (e) => { if (e.target.closest('[role="tab"]')) requestAnimationFrame(check); });
  check();

  // #y2026 apre quell'anno
  const tab = location.hash && document.querySelector(`[role="tab"][aria-controls="${CSS.escape(location.hash.slice(1))}"]`);
  if (tab) addEventListener('load', () => tab.click());
})();
