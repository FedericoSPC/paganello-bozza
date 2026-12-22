document.documentElement.classList.add('js');
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
// Testi generati dallo script, nelle due lingue del sito
const IT = document.documentElement.lang === 'it';
const T = IT
  ? { pause: 'Metti in pausa il video', play: 'Riproduci il video', video: 'Video del Paganello' }
  : { pause: 'Pause the video', play: 'Play the video', video: 'Paganello video' };

// Menu
const menuBtn = document.querySelector('[data-menu]');
const menu = document.getElementById('menu');
menuBtn?.addEventListener('click', () => {
  const open = menuBtn.getAttribute('aria-expanded') === 'true';
  menuBtn.setAttribute('aria-expanded', String(!open));
  menu.hidden = open;
});

const hero = document.querySelector('[data-hero]');

// Video Vimeo in modalità background: comandi via postMessage
const VIMEO = 'https://player.vimeo.com';
const VIDEO_ID = '1253878552';
const video = document.querySelector('[data-video]');
const frame = video?.querySelector('iframe');
const toggle = document.querySelector('[data-video-toggle]');
const label = document.querySelector('[data-video-label]');
let paused = false;
const send = (method, value) => frame?.contentWindow.postMessage(JSON.stringify(value === undefined ? { method } : { method, value }), VIMEO);
const setPaused = (p) => {
  paused = p;
  send(p ? 'pause' : 'play');
  toggle.setAttribute('aria-pressed', String(p));
  label.textContent = p ? T.play : T.pause;
};
if (video && frame && toggle) {
  window.addEventListener('message', (e) => {
    if (e.origin !== VIMEO || e.source !== frame.contentWindow) return;
    let data; try { data = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch { return; }
    if (data.event === 'ready') {
      send('addEventListener', 'play');
      if (reduce) { setPaused(true); video.classList.add('is-ready'); }
    }
    if (data.event === 'play') video.classList.add('is-ready');
  });
  frame.addEventListener('load', () => setTimeout(() => video.classList.add('is-ready'), 1500));
  toggle.addEventListener('click', () => setPaused(!paused));
}

// Lightbox: lo stesso video a tutto schermo, con audio e comandi, senza scritte
const lightbox = document.querySelector('[data-lightbox]');
const lbFrame = document.querySelector('[data-lightbox-frame]');
const lbOpen = document.querySelector('[data-lightbox-open]');
let resumeHero = false;
lbOpen?.addEventListener('click', () => {
  resumeHero = !paused;
  if (resumeHero) setPaused(true);
  lbFrame.innerHTML = `<iframe src="${VIMEO}/video/${VIDEO_ID}?autoplay=1&dnt=1&title=0&byline=0&portrait=0" title="${T.video}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>`;
  lightbox.showModal();
});
document.querySelector('[data-lightbox-close]')?.addEventListener('click', () => lightbox.close());
lightbox?.addEventListener('click', (e) => { if (e.target === lightbox || e.target === lbFrame) lightbox.close(); });
lightbox?.addEventListener('close', () => {
  lbFrame.innerHTML = '';
  if (resumeHero) setPaused(false);
  lbOpen.focus();
});

// Divisioni: le righe non sono link. Col mouse la riga in hover si evidenzia e la foto cambia;
// sul telefono (niente hover) foto e riga cambiano da sole, come uno slideshow.
const divs = document.querySelector('[data-divisions]');
if (divs) {
  const rows = [...divs.querySelectorAll('[data-dv]')];
  const photos = [...divs.querySelectorAll('[data-dv-photo]')];
  const show = (i) => {
    rows.forEach((r) => r.classList.toggle('is-on', r.dataset.dv === i));
    photos.forEach((p) => p.classList.toggle('is-on', p.dataset.dvPhoto === (i ?? '0')));
  };
  const list = divs.querySelector('.dvlist');
  const hover = matchMedia('(hover: hover) and (pointer: fine)');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let timer = null, cur = 0, seen = false;
  const stop = () => { clearInterval(timer); timer = null; };
  const play = () => {
    if (timer || hover.matches || calm.matches || !seen) return;
    photos.forEach((p) => { p.loading = 'eager'; });
    show(String(cur));
    timer = setInterval(() => { cur = (cur + 1) % rows.length; show(String(cur)); }, 3000);
  };
  rows.forEach((r) => r.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') show(r.dataset.dv); }));
  list.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') show(null); });
  // Precarica le foto dopo il primo hover, così il cambio è immediato
  list.addEventListener('pointerenter', () => photos.forEach((p) => { p.loading = 'eager'; }), { once: true });
  // Lo slideshow gira solo quando la sezione è sullo schermo
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; seen ? play() : stop(); }, { threshold: .25 }).observe(divs);
  hover.addEventListener('change', () => { if (hover.matches) { stop(); show(null); } else play(); });
}

// Partner: il nastro scorre da solo; si ferma in hover, al focus e al tocco.
// È un contenitore scrollabile, quindi da telefono si trascina col dito e riparte poco dopo.
const ribbonBox = document.querySelector('[data-ribbon]');
const ribbon = ribbonBox?.querySelector('.ribbon__list');
if (ribbon) {
  const copy = ribbon.cloneNode(true);
  copy.setAttribute('aria-hidden', 'true');
  copy.inert = true;
  ribbon.after(copy);
}
if (ribbonBox && !reduce) {
  const SPEED = 40; // px al secondo
  let pos = ribbonBox.scrollLeft, last = 0, hover = false, touch = false, focus = false, resumeAt = 0;
  const half = () => ribbonBox.scrollWidth / 2;
  const tick = (t) => {
    const dt = last ? Math.min(t - last, 100) / 1000 : 0;
    last = t;
    if (!hover && !touch && !focus && t > resumeAt) {
      pos += SPEED * dt;
      if (pos >= half()) pos -= half();
      ribbonBox.scrollLeft = pos;
    }
    requestAnimationFrame(tick);
  };
  // Se l'utente scorre a mano, si riparte da dove l'ha lasciato (e il giro resta continuo)
  ribbonBox.addEventListener('scroll', () => {
    if (Math.abs(ribbonBox.scrollLeft - pos) > 2) {
      pos = ribbonBox.scrollLeft;
      if (pos >= half()) { pos -= half(); ribbonBox.scrollLeft = pos; }
      resumeAt = performance.now() + 2500;
    }
  }, { passive: true });
  ribbonBox.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') hover = true; });
  ribbonBox.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') hover = false; });
  ribbonBox.addEventListener('touchstart', () => { touch = true; }, { passive: true });
  const release = () => { touch = false; resumeAt = performance.now() + 2500; };
  ribbonBox.addEventListener('touchend', release, { passive: true });
  ribbonBox.addEventListener('touchcancel', release, { passive: true });
  ribbonBox.addEventListener('focusin', () => { focus = true; });
  ribbonBox.addEventListener('focusout', () => { focus = false; });
  requestAnimationFrame(tick);
}

// Barra d'iscrizione su mobile dopo l'hero
const dock = document.querySelector('[data-dock]');
if (dock && hero && 'IntersectionObserver' in window) {
  new IntersectionObserver(([e]) => dock.classList.toggle('is-on', !e.isIntersecting), { threshold: 0 }).observe(hero);
}
