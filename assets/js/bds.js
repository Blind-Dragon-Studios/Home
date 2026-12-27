(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const thrifty = navigator.connection && navigator.connection.saveData;
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  const bar = document.querySelector('.bar');
  const tint = () => bar.classList.toggle('solid', scrollY > innerHeight * .7);
  addEventListener('scroll', tint, { passive: true }); tint();

  /* background footage plays only while it is on screen, and can be stopped */
  const hush = document.querySelector('.hush');
  let stopped = still || thrifty, busy = false;
  const seen = new Set(), loops = $$('video[data-src]');
  const roll = v => {
    if (seen.has(v) && !stopped && !busy) {
      if (!v.src) { v.src = v.dataset.src; v.addEventListener('playing', () => v.classList.add('on'), { once: true }); }
      v.play().catch(() => {});
    } else if (v.src) v.pause();
  };
  const all = () => { loops.forEach(roll); if (hush) hush.textContent = stopped ? 'Play the film' : 'Pause the film'; };
  const io = new IntersectionObserver(es => es.forEach(e => { seen[e.isIntersecting ? 'add' : 'delete'](e.target); roll(e.target); }));
  loops.forEach(v => io.observe(v));
  if (hush) hush.addEventListener('click', () => { stopped = !stopped; all(); });
  all();

  /* trailer and making-of open over the page; without this script the links go to the files */
  const films = $$('a.film');
  if (films.length && window.HTMLDialogElement) {
    const d = document.createElement('dialog');
    d.className = 'cinema';
    d.innerHTML = '<form method="dialog"><button>Close</button></form><video controls playsinline></video>';
    document.body.append(d);
    const v = d.querySelector('video');
    films.forEach(a => a.addEventListener('click', e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      v.innerHTML = a.dataset.cc ? `<track kind="captions" src="${a.dataset.cc}" srclang="en" label="English">` : '';
      v.src = a.href; d.setAttribute('aria-label', a.dataset.name);
      busy = true; all(); d.showModal(); v.play().catch(() => {});
    }));
    d.addEventListener('close', () => { v.pause(); v.removeAttribute('src'); v.load(); busy = false; all(); });
    d.addEventListener('click', e => { if (e.target === d) d.close(); });
  }

  /* chapters: the list on the left picks the picture on the right */
  const ch = $$('.chapters li');
  const pick = li => ch.forEach(x => { const on = x === li; x.classList.toggle('on', on); x.querySelector('button').setAttribute('aria-pressed', on); });
  ch.forEach(li => { const b = li.querySelector('button'); b.addEventListener('click', () => pick(li)); b.addEventListener('focus', () => pick(li)); });
  if (ch.length) pick(ch[0]);

  /* the monthly studio update goes out on the 5th */
  const next = document.getElementById('next');
  if (next) {
    const d = new Date(); if (d.getDate() > 5) d.setMonth(d.getMonth() + 1, 5); else d.setDate(5);
    next.textContent = d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long' });
  }

  /* ring the bell */
  const bell = document.getElementById('ring');
  if (bell) {
    let toll, n = 0;
    bell.addEventListener('click', () => {
      toll = toll || new Audio(bell.dataset.toll); toll.currentTime = 0; toll.play().catch(() => {});
      document.getElementById('rung').textContent = ['It carries a long way out here.', 'Something under the floor has stopped to listen.', 'You should not have rung it three times.'][Math.min(n++, 2)];
      if (!still) document.querySelector('#bell img').animate([{ transform: 'none' }, { transform: 'scale(1.02) rotate(.4deg)' }, { transform: 'scale(1.01) rotate(-.3deg)' }, { transform: 'none' }], { duration: 900, easing: 'ease-out' });
    });
  }
})();
