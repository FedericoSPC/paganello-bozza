// Pagina Teams: in ogni anno dell'archivio, filtro per divisione e ricerca per squadra o nazione.
// Si può aprire direttamente un anno con teams.html#y2026.
(() => {
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  document.querySelectorAll('[data-archive]').forEach((year) => {
    const buttons = [...year.querySelectorAll('button[data-div]')];
    const blocks = [...year.querySelectorAll('.tm-div')];
    const search = year.querySelector('[data-team-search]');
    const none = year.querySelector('[data-team-none]');
    if (!search) return;
    let div = 'all';
    const apply = () => {
      const q = norm(search.value.trim());
      let shown = 0;
      blocks.forEach((b) => {
        let rows = 0;
        b.querySelectorAll('tbody tr').forEach((tr) => {
          const ok = !q || norm(tr.textContent).includes(q) || norm(tr.cells[2].title || '').includes(q);
          tr.hidden = !ok;
          if (ok) rows++;
        });
        b.hidden = !(div === 'all' || b.dataset.div === div) || rows === 0;
        if (!b.hidden) shown++;
      });
      none.hidden = shown > 0;
    };
    buttons.forEach((b) => b.addEventListener('click', () => {
      div = b.dataset.div;
      buttons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      apply();
    }));
    search.addEventListener('input', apply);
  });

  // #y2026 apre quell'anno
  const tab = location.hash && document.querySelector(`[role="tab"][aria-controls="${CSS.escape(location.hash.slice(1))}"]`);
  if (tab) addEventListener('load', () => tab.click());
})();
