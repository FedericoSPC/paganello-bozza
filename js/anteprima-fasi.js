// ANTEPRIMA · NON FA PARTE DEL SITO · DA TOGLIERE AL LANCIO (insieme al blocco che lo carica in fondo a js/phase.js).
// Selettore delle fasi per la bozza su GitHub Pages e in locale: serve al team per condividere e verificare
// ogni stato dell'edizione. Usa i parametri di anteprima di phase.js (?phase, ?lista, ?schedule, ?classifica),
// che restano attivi navigando tra le pagine. Nel prototipo (dentro il banco di prova) non compare.
(() => {
  const P = window.PAGA;
  if (!P || document.getElementById('pg-fasi')) return;
  const q = new URLSearchParams(location.search);
  const PH = [
    ['save', '1 · Save the date'], ['pre', '2 · Pre-iscrizioni aperte'], ['closed', '3 · Chiuse, selezione e pagamenti'],
    ['conf', '4 · Squadre confermate'], ['near', '5 · A ridosso (7 giorni prima)'], ['live', '6 · Torneo'], ['post', '7 · Post-torneo'],
  ];
  const SW = { conf: ['lista', 'Lista squadre pubblicata'], near: ['schedule', 'Schedule attivo'], post: ['classifica', 'Classifica finale pubblicata'] };
  const forced = q.has('phase');
  const name = (k) => (PH.find((p) => p[0] === k) || [, k])[1];

  const go = (phase, extra) => {
    const u = new URL(location.href);
    ['phase', 'lista', 'schedule', 'classifica', 'oggi'].forEach((k) => u.searchParams.delete(k));
    if (phase) u.searchParams.set('phase', phase);
    if (extra) u.searchParams.set(extra, '1');
    location.href = u.toString();
  };

  const host = document.createElement('div');
  host.id = 'pg-fasi';
  document.body.appendChild(host);
  const root = host.attachShadow({ mode: 'open' });
  const sw = SW[P.phase];
  const on = sw && q.get(sw[0]) === '1';
  root.innerHTML = `<style>
  :host { all: initial; }
  * { box-sizing: border-box; font-family: "Hanken Grotesk", system-ui, sans-serif; }
  .fab { position: fixed; right: 16px; bottom: calc(16px + env(safe-area-inset-bottom)); z-index: 2147482000; display: flex; align-items: center; gap: 8px;
    min-height: 48px; padding: 0 16px; border: 2px dashed #FFDE6B; border-radius: 999px; background: #0B2A3C; color: #fff;
    font-size: 14px; font-weight: 700; cursor: pointer; box-shadow: 0 8px 24px rgba(11, 42, 60, .3); }
  .fab small { font-weight: 500; opacity: .75; }
  .panel { position: fixed; right: 16px; bottom: calc(80px + env(safe-area-inset-bottom)); z-index: 2147482000; width: min(344px, calc(100vw - 32px));
    max-height: calc(100vh - 120px); overflow: auto; padding: 16px; border-radius: 20px; background: #0B2A3C; color: #fff;
    box-shadow: 0 24px 48px rgba(11, 42, 60, .35); display: grid; gap: 12px; }
  .panel[hidden] { display: none; }
  .tag { justify-self: start; padding: 4px 8px; border-radius: 999px; background: #FFDE6B; color: #0B2A3C; font-size: 12px; font-weight: 700; }
  p { margin: 0; font-size: 13px; line-height: 1.4; color: #C9D6DC; }
  ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; }
  button.ph { width: 100%; min-height: 40px; padding: 0 12px; border: 1px solid rgba(255, 255, 255, .2); border-radius: 12px; background: none;
    color: #fff; font-size: 14px; text-align: left; cursor: pointer; }
  button.ph:hover { background: rgba(255, 255, 255, .08); }
  button.ph[aria-current] { background: #fff; color: #0B2A3C; font-weight: 700; }
  .row { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 8px 12px; border-radius: 12px; background: rgba(255, 255, 255, .08); font-size: 14px; }
  .tog { min-width: 56px; min-height: 32px; border: 0; border-radius: 999px; background: rgba(255, 255, 255, .2); color: #fff; font-weight: 700; cursor: pointer; }
  .tog[aria-pressed="true"] { background: #FFDE6B; color: #0B2A3C; }
  .acts { display: flex; flex-wrap: wrap; gap: 8px; }
  .act { min-height: 40px; padding: 0 16px; border: 1px solid rgba(255, 255, 255, .4); border-radius: 999px; background: none; color: #fff; font-size: 13px; font-weight: 700; cursor: pointer; }
  .act:hover { background: rgba(255, 255, 255, .1); }
  button:focus-visible { outline: 2px solid #5CCEFF; outline-offset: 2px; }
  @media (max-width: 680px) { .fab { bottom: calc(96px + env(safe-area-inset-bottom)); } .panel { bottom: calc(160px + env(safe-area-inset-bottom)); max-height: calc(100vh - 240px); } }
  </style>
  <div class="panel" id="p" role="dialog" aria-label="Fase dell'anteprima" hidden>
    <span class="tag">Solo anteprima · non fa parte del sito</span>
    <p>${forced ? 'Fase simulata: resta attiva cambiando pagina. Il link copiato apre la stessa fase.' : 'Ora il sito segue la data di oggi. Scegli una fase per simularla.'}</p>
    <ul>${PH.map(([k, n]) => `<li><button type="button" class="ph" data-k="${k}"${k === P.phase ? ' aria-current="true"' : ''}>${n}</button></li>`).join('')}</ul>
    ${sw ? `<div class="row"><span>${sw[1]}</span><button type="button" class="tog" aria-pressed="${on}" data-sw="${sw[0]}">${on ? 'Sì' : 'No'}</button></div>` : ''}
    <div class="acts">
      <button type="button" class="act" data-a="copy">Copia link</button>
      ${forced ? '<button type="button" class="act" data-a="real">Torna alla data di oggi</button>' : ''}
    </div>
  </div>
  <button type="button" class="fab" aria-expanded="false" aria-controls="p">Fase: ${name(P.phase)}${forced ? '' : ' <small>(oggi)</small>'}</button>`;

  const fab = root.querySelector('.fab'), panel = root.getElementById('p');
  const toggle = (open) => { panel.hidden = !open; fab.setAttribute('aria-expanded', String(open)); };
  fab.addEventListener('click', () => toggle(panel.hidden));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') toggle(false); });
  root.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.k) go(b.dataset.k);
    else if (b.dataset.sw) go(P.phase, on ? null : b.dataset.sw);
    else if (b.dataset.a === 'real') go(null);
    else if (b.dataset.a === 'copy') {
      const u = new URL(location.href);
      if (!u.searchParams.has('phase')) u.searchParams.set('phase', P.phase);
      navigator.clipboard?.writeText(u.toString()).then(() => { b.textContent = 'Link copiato'; setTimeout(() => { b.textContent = 'Copia link'; }, 1800); });
    }
  });
})();
