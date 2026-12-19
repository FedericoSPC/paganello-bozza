// Pagina Teams: in ogni anno una divisione alla volta (capsule), ricerca per squadra o nazione su tutte
// le divisioni dell'anno, e su telefono la classifica dell'archivio compressa al podio (+ SOTG) con "Vedi tutta".
// Si può aprire direttamente un anno con teams.html#y2026.
(() => {
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  document.querySelectorAll('[data-teamlist]').forEach((box) => {
    const pills = [...box.querySelectorAll('[data-pick]')];
    const blocks = [...box.querySelectorAll('[data-block]')];
    const search = box.querySelector('[data-team-search]');
    const none = box.querySelector('[data-team-none]');
    if (!pills.length) return;
    let div = pills[0].dataset.pick;
    const apply = () => {
      const q = norm(search.value.trim());
      box.classList.toggle('is-search', !!q);
      let shown = 0;
      blocks.forEach((b) => {
        let rows = 0;
        b.querySelectorAll('[data-row]').forEach((li) => {
          const nat = li.querySelector('.tm-nat');
          const name = li.querySelector('.tm-row__team')?.textContent || '';
          const ok = !q || norm(name).includes(q) || norm(nat?.textContent || '') === q || norm(nat?.title || '').includes(q);
          li.hidden = !ok;
          if (ok) rows++;
        });
        b.hidden = q ? rows === 0 : b.dataset.block !== div;
        if (!b.hidden) shown++;
      });
      if (none) none.hidden = shown > 0;
    };
    const bar = box.querySelector('.tm-tools');
    pills.forEach((p) => p.addEventListener('click', () => {
      div = p.dataset.pick;
      // Se le capsule sono ferme sotto la nav, la nuova divisione si legge dall'inizio
      if (bar?.classList.contains('is-stuck')) box.querySelector('.tm-cols')?.scrollIntoView({ block: 'start' });
      pills.forEach((x) => x.setAttribute('aria-pressed', String(x === p)));
      if (search.value) search.value = '';
      apply();
    }));
    search?.addEventListener('input', apply);
    box.querySelectorAll('[data-more]').forEach((btn) => {
      const more = btn.textContent;
      btn.addEventListener('click', () => {
        const block = btn.closest('[data-block]');
        const open = block.classList.toggle('is-open');
        btn.setAttribute('aria-expanded', String(open));
        btn.textContent = open ? btn.dataset.less : more;
      });
    });
    apply();
  });

  // Capsule delle divisioni: quando restano ferme sotto la nav diventano una capsula, come in 2027 e About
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
