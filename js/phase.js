// Fase dell'edizione: UNA sola variabile per tutto il sito, calcolata dalle date di "Registration & deadlines".
// Home, 2027, Teams (e il bottone giallo della nav) leggono da qui. Domani queste date verranno dal CMS/DB.
// Caricare prima degli altri script, senza defer, così la pagina non "salta" quando cambia stato.
//
// Anteprima di uno stato: aggiungi all'indirizzo ?phase=<nome> (es. teams.html?phase=live)
// oppure ?oggi=AAAA-MM-GG per simulare una data.
(() => {
  const E = {
    year: 2027,
    preOpen:  '2026-10-30',   // apre la pre-iscrizione
    preClose: '2026-12-06',   // chiude la pre-iscrizione
    selected: '2026-12-13',   // lista delle squadre selezionate (per email alle squadre, non pubblica)
    deposit:  '2026-12-27',   // scadenza caparra
    balance:  '2027-02-01',   // scadenza saldo
    list:     '2027-03-01',   // DA CONFERMARE: pubblicazione della lista ufficiale in Teams
    soon:     '2027-03-19',   // DA CONFERMARE: da qui il programma compare anche in home (7 giorni prima)
    start:    '2027-03-26',   // inizio torneo
    end:      '2027-03-29',   // fine torneo
  };
  // Fasi in ordine, ciascuna con il primo giorno in cui vale
  const day = (s, add = 0) => { const d = new Date(s + 'T00:00'); d.setDate(d.getDate() + add); return d; };
  const PHASES = [
    ['before',    null],
    ['pre',       day(E.preOpen)],
    ['selection', day(E.preClose, 1)],
    ['deposit',   day(E.selected)],
    ['balance',   day(E.deposit, 1)],
    ['ready',     day(E.balance, 1)],
    ['official',  day(E.list)],
    ['soon',      day(E.soon)],
    ['live',      day(E.start)],
    ['done',      day(E.end, 1)],
  ];
  const q = new URLSearchParams(location.search);
  const forced = PHASES.find(([n]) => n === q.get('phase'));
  let today;
  if (forced) today = forced[1] ? new Date(forced[1].getTime() + 12 * 3600e3) : day(E.preOpen, -10);
  else if (q.get('oggi')) today = new Date(q.get('oggi') + 'T12:00');
  else today = new Date();
  let phase = 'before';
  for (const [n, from] of PHASES) if (!from || today >= from) phase = n;

  const root = document.documentElement;
  root.dataset.phase = phase;
  root.dataset.registrations = phase === 'pre' ? 'open' : 'closed';   // bottone giallo: "Iscrivi la squadra" solo a pre-iscrizione aperta
  window.PAGA = { edition: E, phase, today, phases: PHASES.map(([n]) => n) };

  // Bottone giallo principale (nav, dock, hero della home): l'unica call to action che segue la fase.
  // Durante il torneo è l'unico accesso allo Schedule dal menu. [testo EN, testo IT, link]
  const FORM = 'https://forms.gle/', SCHEDULE = 'https://schedule.paganello.com/';
  const CTA = {
    before:    ['Registration opens 30 Oct', 'Iscrizioni dal 30 ottobre', '2027.html#registration'],
    pre:       ['Register your team', 'Iscrivi la squadra', FORM],
    selection: ['Selection in progress', 'Selezione in corso', '2027.html#registration'],
    deposit:   ['Pay your fees', 'Paga la quota', '2027.html#payment'],
    balance:   ['Pay your fees', 'Paga la quota', '2027.html#payment'],
    ready:     ['Paganello 2027', 'Paganello 2027', '2027.html'],
    official:  ['2027 teams', 'Le squadre 2027', 'teams.html'],
    soon:      ['Event schedule', 'Programma', '2027.html#programme'],
    live:      ['Live schedule', 'Schedule live', SCHEDULE],
    done:      ['Results & finals', 'Risultati e finali', 'teams.html'],
  };
  window.PAGA.cta = CTA[phase];

  // Blocchi che dipendono dalla fase: data-show="fase1 fase2". Nell'HTML partono nascosti.
  const apply = () => {
    document.querySelectorAll('[data-show]').forEach((el) => {
      el.hidden = !el.dataset.show.split(/\s+/).includes(phase);
    });
    const [en, it, href] = CTA[phase];
    document.querySelectorAll('[data-main-cta]').forEach((a) => {
      a.textContent = root.lang === 'it' ? it : en;
      a.href = href;
      if (href.startsWith('http') && href !== FORM) { a.target = '_blank'; a.rel = 'noopener'; }
      else { a.removeAttribute('target'); a.removeAttribute('rel'); }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply); else apply();

  // I link interni portano con sé la fase simulata, così si può navigare l'anteprima
  if (forced || q.get('oggi')) document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || a.origin !== location.origin || a.getAttribute('href').startsWith('#')) return;
    const u = new URL(a.href);
    if (forced) u.searchParams.set('phase', phase); else u.searchParams.set('oggi', q.get('oggi'));
    a.href = u.toString();
  });
})();
