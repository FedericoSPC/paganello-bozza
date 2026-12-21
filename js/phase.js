// Fase dell'edizione: UNA sola variabile per tutto il sito. 7 fasi (bozza del 19/12/2026, architettura aggiornata).
// Home, 2027, Teams e il bottone giallo della nav leggono da qui. Domani le date verranno dal CMS/DB,
// e le fasi cambieranno all'attivazione da parte dell'organizzazione, non a date fisse: qui le date simulano l'attivazione.
// Caricare prima degli altri script, senza defer, così la pagina non "salta" quando cambia stato.
//
// Anteprima: ?phase=<nome> forza una fase (save, pre, closed, conf, near, live, post),
// ?lista=1 nella fase conf simula la lista squadre già pubblicata, ?schedule=1 l'app Schedule già attiva,
// ?classifica=1 nella fase post la classifica finale già caricata (prima resta il seeding iniziale)
// (nella fase near il bottone passa dal countdown a "Schedule live"), ?oggi=AAAA-MM-GG simula una data.
(() => {
  const E = {
    year: 2027,
    save:     '2026-05-04',   // save the date: 4 settimane dopo la fine dell'edizione precedente
    preOpen:  '2026-10-30',   // apre la pre-iscrizione
    preClose: '2026-12-06',   // chiude la pre-iscrizione: poi selezione e pagamenti (via email)
    confirmed:'2027-02-02',   // squadre confermate (dopo il saldo)
    list:     '2027-03-01',   // DA CONFERMARE: pubblicazione della lista ufficiale in Teams
    near:     '2027-03-19',   // DA CONFERMARE: 7 giorni prima, il programma compare anche in home
    start:    '2027-03-26',   // inizio torneo (punto d'arrivo del countdown)
    end:      '2027-03-29',   // fine torneo; post-torneo per 4 settimane
  };
  const day = (s, add = 0) => { const d = new Date(s + 'T00:00'); d.setDate(d.getDate() + add); return d; };
  // Fasi in ordine, ciascuna con il primo giorno in cui vale
  const PHASES = [
    ['save',   day(E.save)],
    ['pre',    day(E.preOpen)],
    ['closed', day(E.preClose, 1)],
    ['conf',   day(E.confirmed)],
    ['near',   day(E.near)],
    ['live',   day(E.start)],
    ['post',   day(E.end, 1)],
  ];
  const q = new URLSearchParams(location.search);
  const forced = PHASES.find(([n]) => n === q.get('phase'));
  let today;
  if (forced) today = new Date(forced[1].getTime() + 12 * 3600e3);
  else if (q.get('oggi')) today = new Date(q.get('oggi') + 'T12:00');
  else today = new Date();
  let phase = 'save';
  for (const [n, from] of PHASES) if (today >= from) phase = n;
  // Lista squadre pubblica: da "list" in poi (nella fase conf si può forzare con ?lista=1)
  const listOut = phase !== 'conf' ? ['near', 'live', 'post'].includes(phase) : (q.get('lista') === '1' || (!forced && today >= day(E.list)));

  const root = document.documentElement;
  root.dataset.phase = phase;
  root.dataset.list = listOut ? 'out' : 'no';
  root.dataset.registrations = phase === 'pre' ? 'open' : 'closed';
  // Classifica finale dell'edizione: si pubblica a mano dopo il torneo (dal CMS) e sostituisce il seeding in Teams
  const rankOut = phase === 'post' && q.get('classifica') === '1';
  root.dataset.rank = rankOut ? 'out' : 'no';
  // Interruttore dell'edizione: app Schedule attiva (dal CMS). Dalla fase Torneo in poi lo è sempre.
  const scheduleOn = q.get('schedule') === '1' || ['live', 'post'].includes(phase);
  const days = Math.max(0, Math.ceil((day(E.start) - new Date(today.getFullYear(), today.getMonth(), today.getDate())) / 864e5));
  window.PAGA = { edition: E, phase, today, list: listOut, rank: rankOut, schedule: scheduleOn, days, phases: PHASES.map(([n]) => n) };

  // Bottone giallo principale (nav, dock, hero della home): dà sempre priorità alle squadre.
  // Durante il torneo è l'unico accesso allo Schedule dal menu. [testo EN, testo IT, link] · link null = disabilitato
  const FORM = 'https://forms.gle/', SCHEDULE = 'https://schedule.paganello.com/';
  // Countdown al primo giorno di torneo (in futuro anche a una data inserita a mano), nel formato
  // giorni:ore:minuti:secondi (es. 52:12:40:22), che scorre ogni secondo. In anteprima parte dal "oggi" simulato.
  const CD = '{countdown}';
  const skew = today - Date.now();
  const countdown = () => {
    let t = Math.max(0, Math.floor((day(E.start) - (Date.now() + skew)) / 1000));
    const d = Math.floor(t / 86400); t %= 86400;
    const p = (n) => String(n).padStart(2, '0');
    return { text: `${d}:${p(Math.floor(t / 3600))}:${p(Math.floor(t % 3600 / 60))}:${p(t % 60)}`, days: d };
  };
  const CTA = {
    save:   [CD, CD, '2027.html'],
    pre:    ['Register your team', 'Iscrivi la squadra', FORM],
    closed: ['Selection in progress', 'Selezione in corso', null],
    conf:   listOut ? ['See the teams', 'Vedi le squadre', 'teams.html'] : [CD, CD, '2027.html'],
    near:   scheduleOn ? ['Live schedule', 'Schedule live', SCHEDULE] : [CD, CD, '2027.html'],
    live:   ['Live schedule', 'Schedule live', SCHEDULE],
    post:   ['Results & finals', 'Risultati e finali', SCHEDULE],
  };
  window.PAGA.cta = CTA[phase];

  // Blocchi che dipendono dalla fase: data-show="fase1 fase2"; data-list="out|no" per la lista squadre,
  // data-rank="out|no" per la classifica finale.
  const apply = () => {
    document.querySelectorAll('[data-show]').forEach((el) => {
      el.hidden = !el.dataset.show.split(/\s+/).includes(phase) || (el.dataset.list && el.dataset.list !== root.dataset.list)
        || (el.dataset.rank && el.dataset.rank !== root.dataset.rank);
    });
    const [en, it, href] = CTA[phase];
    const isCount = en === CD;
    document.querySelectorAll('[data-main-cta]').forEach((a) => {
      a.classList.toggle('is-count', isCount);
      if (isCount) tick(a); else { a.textContent = root.lang === 'it' ? it : en; a.removeAttribute('aria-label'); }
      if (!href) {
        a.removeAttribute('href'); a.setAttribute('role', 'link'); a.setAttribute('aria-disabled', 'true');
        a.classList.add('is-off'); return;
      }
      a.href = href; a.removeAttribute('role'); a.removeAttribute('aria-disabled'); a.classList.remove('is-off');
      if (href.startsWith('http') && href !== FORM) { a.target = '_blank'; a.rel = 'noopener'; }
      else { a.removeAttribute('target'); a.removeAttribute('rel'); }
    });
  };
  // Il numero cambia ogni secondo; chi usa lo screen reader sente una frase stabile, in giorni
  const tick = (a) => {
    const c = countdown();
    a.textContent = c.text;
    a.setAttribute('aria-label', root.lang === 'it' ? `Paganello 2027 tra ${c.days} giorni` : `Paganello 2027 in ${c.days} days`);
  };
  setInterval(() => document.querySelectorAll('[data-main-cta].is-count').forEach(tick), 1000);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply); else apply();

  // I link interni portano con sé la fase simulata, così si può navigare l'anteprima
  if (forced || q.get('oggi')) document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || a.origin !== location.origin || a.getAttribute('href').startsWith('#')) return;
    const u = new URL(a.href);
    if (forced) { u.searchParams.set('phase', phase); for (const k of ['lista', 'schedule', 'classifica']) if (q.get(k)) u.searchParams.set(k, q.get(k)); }
    else u.searchParams.set('oggi', q.get('oggi'));
    a.href = u.toString();
  });
})();

// ANTEPRIMA · DA TOGLIERE AL LANCIO: sulla bozza (GitHub Pages) e in locale carica il selettore delle fasi
// (js/anteprima-fasi.js), che non fa parte del sito. Non compare dentro il banco di prova del prototipo.
(() => {
  const me = document.currentScript;
  if (!me || window.top !== window || !/(^|\.)github\.io$|^localhost$|^127\.0\.0\.1$/.test(location.hostname)) return;
  const add = () => { const s = document.createElement('script'); s.src = me.src.replace('phase.js', 'anteprima-fasi.js'); document.body.appendChild(s); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
})();
