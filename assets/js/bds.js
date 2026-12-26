/* The home page is one long shot: scroll moves the film, and each game opens through its own shape. */
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const thrifty = navigator.connection && navigator.connection.saveData;
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

  /* footage loads only when it is nearly on screen, and rests when it is not */
  function roll(v, on) {
    if (still || thrifty) return;
    if (on) {
      if (!v.src) { v.src = v.dataset.src; v.addEventListener('playing', () => v.classList.add('on'), { once: true }); }
      if (v.paused) v.play().catch(() => {});
    } else if (v.src && !v.paused) v.pause();
  }
  const loose = $$('video[data-src]').filter(v => !v.closest('.stage'));
  if (loose.length) {
    const io = new IntersectionObserver(es => es.forEach(e => roll(e.target, e.isIntersecting)), { rootMargin: '30%' });
    loose.forEach(v => io.observe(v));
  }

  const CLIP = {
    // a blade's cut from one corner to the other
    slash: (p, w) => { const h = p <= 0 ? 0 : p * p * 88 + w; return `polygon(${66 - h}% 0,${66 + h}% 0,${34 + h}% 100%,${34 - h}% 100%)`; },
    // a brass porthole
    round: (p, w) => `circle(${p <= 0 ? 0 : p * p * 78 + w}vmax at 50% 52%)`
  };
  const stages = $$('.stage').map(el => ({
    el, scene: el.querySelector('.scene'), rim: el.querySelector('.rim'), clip: CLIP[el.dataset.open],
    shots: $$('.shot', el), beats: $$('.beat', el)
  }));

  function frame() {
    const vh = innerHeight;
    for (const s of stages) {
      const r = s.el.getBoundingClientRect(), seen = r.top < vh * 1.2 && r.bottom > -vh * .2;
      if (!seen) { s.shots.forEach(x => $$('video', x).forEach(v => roll(v, false))); continue; }
      const gone = -r.top / vh;                                   // screens scrolled inside this stage
      const lead = s.clip ? 1 : 0;                                // the first screen of scrolling opens the shape
      const last = r.height / vh - 2;                             // the next game begins to open here
      if (s.clip) {
        s.scene.style.setProperty('--clip', gone >= 1 ? 'none' : CLIP[s.el.dataset.open](clamp(gone), 0));
        s.rim.style.setProperty('--clip2', gone >= 1 ? CLIP[s.el.dataset.open](0, 0) : CLIP[s.el.dataset.open](clamp(gone), clamp(gone * 8) * .6));
      }
      const n = s.shots.length, at = clamp((gone - lead) / Math.max(.01, last - lead), 0, .9999) * n;
      s.shots.forEach((x, i) => {
        const o = i === 0 ? 1 : clamp((at - i) / .16 + 1);         // later shots fade in over the ones before
        x.style.setProperty('--o', o);
        x.style.setProperty('--z', (1.08 - .08 * clamp(at - i + .3, 0, 1.3) / 1.3).toFixed(4));
        const covered = i < n - 1 && at > i + 1;
        $$('video', x).forEach(v => roll(v, o > 0 && !covered || Math.abs(at - i) < .75));
      });
      s.beats.forEach((b, i) => {
        const first = i === 0 && !s.clip ? 1 : clamp((at - i) / .14 - .15), out = i === n - 1 ? 1 : clamp((i + .84 - at) / .1);
        const o = Math.min(first, out) * (s.clip && i === 0 ? clamp((gone - .75) * 4) : 1);
        b.style.setProperty('--b', o.toFixed(3));
        b.style.setProperty('--v', o > .02 ? 'visible' : 'hidden');
        b.style.setProperty('--y', ((1 - first) * 26).toFixed(1) + 'px');
      });
    }
    queued = false;
  }
  let queued = false;
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  if (stages.length && !still) { addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); frame(); }

  /* the shelf takes on the colours of the game under the pointer */
  const shelf = document.querySelector('.shelf');
  if (shelf) {
    const peek = shelf.querySelector('.peek');
    $$('li a', shelf).forEach(a => {
      const show = () => {
        shelf.style.setProperty('--flood', a.dataset.flood);
        peek.src = a.querySelector('img').currentSrc || a.querySelector('img').src;
        const h = peek.offsetHeight / 2, box = shelf.getBoundingClientRect(), r = a.getBoundingClientRect();
        peek.style.setProperty('--at', clamp(r.top - box.top + r.height / 2, h + 30, box.height - h - 30) + 'px');
        peek.classList.add('on');
      };
      a.addEventListener('pointerenter', show); a.addEventListener('focus', show);
    });
    shelf.querySelector('ul').addEventListener('pointerleave', () => { peek.classList.remove('on'); shelf.style.removeProperty('--flood'); });
  }

  /* the monthly studio update goes out on the 5th */
  const next = document.getElementById('next');
  if (next) {
    const d = new Date(); if (d.getDate() > 5) d.setMonth(d.getMonth() + 1, 5); else d.setDate(5);
    next.textContent = d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long' });
  }

  /* ring the bell */
  const bell = document.getElementById('ring');
  if (bell) {
    let toll;
    bell.addEventListener('click', () => {
      toll = toll || new Audio(bell.dataset.toll); toll.currentTime = 0; toll.play();
      const say = document.getElementById('rung'), n = Number(bell.dataset.n || 0) + 1; bell.dataset.n = n;
      say.textContent = ['It carries a long way out here.', 'Something under the floor has stopped to listen.', 'You should not have rung it three times.'][Math.min(n, 3) - 1];
      if (!still) document.querySelector('#bell img').animate([{ transform: 'none' }, { transform: 'scale(1.02) rotate(.4deg)' }, { transform: 'scale(1.01) rotate(-.3deg)' }, { transform: 'none' }], { duration: 900, easing: 'ease-out' });
    });
  }
})();
