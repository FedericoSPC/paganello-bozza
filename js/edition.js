// Pagina dell'edizione: fase delle iscrizioni, sotto-navigazione, copia dei dati, causale, schede "come arrivare", programma.
const ED_IT = document.documentElement.lang === 'it';
const ED_T = ED_IT ? { copy: 'Copia', copied: 'Copiato' } : { copy: 'Copy', copied: 'Copied' };

// Linea del tempo: la scadenza successiva a oggi è "ora", quelle prima sono passate.
// La data di oggi (anche simulata con ?oggi= o ?phase=) viene da phase.js.
(() => {
  const steps = [...document.querySelectorAll('[data-steps] [data-date]')];
  if (!steps.length) return;
  const today = window.PAGA?.today ?? new Date();
  const day = (s) => new Date(s + 'T23:59');
  let next = steps.findIndex((s) => day(s.dataset.date) >= today);
  if (next === -1) next = steps.length;
  steps.forEach((s, i) => { s.classList.toggle('is-past', i < next); s.classList.toggle('is-now', i === next); });
  const keys = ['before', 'pre', 'wait', 'deposit', 'balance', 'done'];
  const status = document.querySelector('[data-status]');
  const text = status?.dataset['s' + keys[next][0].toUpperCase() + keys[next].slice(1)];
  if (text) status.querySelector('[data-status-text]').textContent = text;
})();

// Sotto-navigazione: evidenzia la sezione che si sta leggendo e la tiene in vista nella riga
(() => {
  const links = [...document.querySelectorAll('[data-subnav] a')];
  const map = new Map(links.map((a) => [a.hash.slice(1), a]));
  const secs = [...map.keys()].map((id) => document.getElementById(id)).filter(Boolean);
  if (!secs.length || !('IntersectionObserver' in window)) return;
  const set = (id) => links.forEach((a) => {
    const on = a.hash === '#' + id;
    if (on) { a.setAttribute('aria-current', 'true'); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
    else a.removeAttribute('aria-current');
  });
  const io = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e) => set(e.target.id));
  }, { rootMargin: '-35% 0px -60% 0px' });
  secs.forEach((s) => io.observe(s));
})();

// Copia negli appunti
const copyText = async (btn, value) => {
  try { await navigator.clipboard.writeText(value); } catch { return; }
  const label = btn.querySelector('span');
  btn.classList.add('is-done'); label.textContent = ED_T.copied;
  setTimeout(() => { btn.classList.remove('is-done'); label.textContent = ED_T.copy; }, 2000);
};
document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', () => copyText(b, b.dataset.copy)));

// Causale: squadra – divisione – PAGANELLO 2027 – DEPOSIT / FULL FEE
(() => {
  const form = document.querySelector('[data-ref]');
  if (!form) return;
  const out = form.querySelector('[data-ref-out]');
  const team = form.elements.team;
  const make = () => `${team.value.trim() || team.placeholder} – ${form.elements.div.value} – PAGANELLO 2027 – ${form.elements.kind.value}`;
  form.addEventListener('input', () => { out.textContent = make(); });
  form.querySelector('[data-copy-ref]').addEventListener('click', (e) => copyText(e.currentTarget, make()));
})();

// Schede (come arrivare, giorni del programma) con le frecce da tastiera
document.querySelectorAll('[data-tabs]').forEach((box) => {
  const tabs = [...box.querySelectorAll('[role="tab"]')];
  const select = (t) => tabs.forEach((x) => {
    const on = x === t;
    x.setAttribute('aria-selected', String(on));
    x.tabIndex = on ? 0 : -1;
    document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
  });
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => { select(t); t.scrollIntoView({ block: 'nearest', inline: 'nearest' }); });
    t.addEventListener('keydown', (e) => {
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      const n = e.key === 'Home' ? tabs[0] : e.key === 'End' ? tabs[tabs.length - 1] : d ? tabs[(i + d + tabs.length) % tabs.length] : null;
      if (!n) return;
      e.preventDefault();
      select(n); n.focus();
    });
  });
});

// Barra delle sezioni: quando resta fissa diventa una capsula centrata, come la nav
(() => {
  const bar = document.querySelector('[data-subnav]');
  if (!bar) return;
  let ticking = false;
  const check = () => {
    ticking = false;
    const top = parseFloat(getComputedStyle(bar).top) || 0;
    bar.classList.toggle('is-stuck', window.scrollY > 0 && bar.getBoundingClientRect().top <= top + 0.5);
  };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
  window.addEventListener('resize', check);
  check();
})();

// Durante il torneo il programma si apre sul giorno di oggi (venerdì = primo giorno della scheda)
(() => {
  const P = window.PAGA;
  if (!P || P.phase !== 'live') return;
  const i = Math.floor((P.today - new Date(P.edition.start + 'T00:00')) / 864e5);
  document.getElementById('dtab-' + i)?.click();
})();
