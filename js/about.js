// Pagina About: FAQ con filtri per categoria e ricerca nel testo di domande e risposte.
(() => {
  const box = document.querySelector('[data-faq]');
  if (!box) return;
  const buttons = [...box.querySelectorAll('[data-cat]:is(button)')];
  const items = [...box.querySelectorAll('details[data-cat]')];
  const search = box.querySelector('[data-faq-search]');
  const none = box.querySelector('[data-faq-none]');
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  let cat = 'all';
  const apply = () => {
    const q = norm(search.value.trim());
    let shown = 0;
    items.forEach((d) => {
      const ok = (cat === 'all' || d.dataset.cat === cat) && (!q || norm(d.textContent).includes(q));
      d.hidden = !ok;
      if (ok) shown++;
    });
    none.hidden = shown > 0;
  };
  buttons.forEach((b) => b.addEventListener('click', () => {
    cat = b.dataset.cat;
    buttons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    apply();
  }));
  search.addEventListener('input', apply);
})();
