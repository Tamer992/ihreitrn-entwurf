(() => {
  const ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  const zaehlen = (el) => {
    const ziel = +el.dataset.zahl, start = performance.now();
    const schritt = (t) => {
      const p = Math.max(0, Math.min((t - start) / 1000, 1));
      el.textContent = Math.round(ziel * (1 - (1 - p) ** 3));
      if (p < 1) requestAnimationFrame(schritt);
    };
    requestAnimationFrame(schritt);
  };
  const sicht = new IntersectionObserver((liste) => liste.forEach((e) => {
    if (!e.isIntersecting) return;
    sicht.unobserve(e.target);
    e.target.classList.add('da');
    if (!ruhig) e.target.querySelectorAll('[data-zahl]').forEach(zaehlen);
  }), { rootMargin: '0px 0px -5% 0px' });
  document.querySelectorAll('[data-a]').forEach((el) => sicht.observe(el));

  // Zahlen im Startbereich laufen beim Laden hoch; die Breite wird vorher festgehalten, sonst wandern die Spalten
  if (!ruhig) document.fonts.ready.then(() => document.querySelectorAll('.start [data-zahl]').forEach((el) => {
    el.style.display = 'inline-block';
    el.style.minWidth = `${el.offsetWidth}px`;
    el.textContent = '0';
    setTimeout(() => zaehlen(el), 320);
  }));

  const kopf = document.querySelector('.kopf');
  const glas = () => kopf?.classList.toggle('ist-glas', scrollY > 8);
  addEventListener('scroll', glas, { passive: true });
  glas();

  const burger = document.querySelector('.burger');
  const nav = document.getElementById('nav');
  const menue = (auf) => { nav.classList.toggle('offen', auf); burger.setAttribute('aria-expanded', auf); };
  burger.addEventListener('click', () => menue(!nav.classList.contains('offen')));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) menue(false); });
  addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && nav.classList.contains('offen')) { menue(false); burger.focus(); }
  });

  // Leistungen und Einsatzorte im Handymenue: erst Antippen klappt die Liste auf
  const schmal = matchMedia('(max-width:1180px)');
  document.querySelectorAll('.nav__dd--mega').forEach((mega) => {
    const megaLink = mega.querySelector(':scope > .nav__link');
    const klappe = (auf) => {
      mega.classList.toggle('auf', auf);
      if (schmal.matches) megaLink.setAttribute('aria-expanded', auf);
      else megaLink.removeAttribute('aria-expanded');
    };
    klappe(false);
    schmal.addEventListener('change', () => klappe(false));
    megaLink.addEventListener('click', (e) => {
      if (!schmal.matches) return;
      e.preventDefault();
      e.stopPropagation();
      const auf = !mega.classList.contains('auf');
      if (auf) document.querySelectorAll('.nav__dd--mega.auf').forEach((m) => m !== mega && m.querySelector(':scope > .nav__link').click());
      klappe(auf);
    });
  });

  // Hintergrundfotos: erst kurz bevor sie sichtbar werden
  const nah = new IntersectionObserver((liste) => liste.forEach((e) => {
    if (!e.isIntersecting) return;
    nah.unobserve(e.target);
    e.target.classList.add('nah');
  }), { rootMargin: '600px 0px' });
  document.querySelectorAll('[data-hg]').forEach((el) => nah.observe(el));

  // Karussell: alle 5 s ein Feld weiter, Pause bei Maus oder Fokus, nach der ersten Beruehrung ganz aus
  document.querySelectorAll('[data-karussell]').forEach((k) => {
    const spur = k.querySelector('.spur');
    const felder = [...spur.children];
    const punkte = k.dataset.punkte === 'nein' ? null : k.appendChild(Object.assign(document.createElement('div'), { className: 'punkte' }));
    let i = 0, halt = false, fertig = false, zug = null, gezogen = false;
    const sichtbar = () => +getComputedStyle(k).getPropertyValue('--n');
    const zeigen = (n) => {
      const breit = sichtbar(), max = felder.length - breit;
      i = n > max ? 0 : n < 0 ? max : n;
      spur.style.transform = `translateX(${-i * 100 / breit}%)`;
      felder.forEach((f, j) => { f.inert = j < i || j >= i + breit; });
      if (!punkte) return;
      if (punkte.children.length !== max + 1) {
        punkte.replaceChildren(...Array.from({ length: max + 1 }, (_, j) => {
          const b = Object.assign(document.createElement('button'), { type: 'button' });
          b.setAttribute('aria-label', `Position ${j + 1}`);
          b.onclick = () => zeigen(j);
          return b;
        }));
      }
      [...punkte.children].forEach((b, j) => b.setAttribute('aria-current', j === i));
    };
    ['pointerenter', 'focusin'].forEach((t) => k.addEventListener(t, () => { halt = true; }));
    ['pointerleave', 'focusout'].forEach((t) => k.addEventListener(t, () => { halt = false; }));
    // Ziehen: die Spur folgt dem Finger, am Rand mit Widerstand, beim Loslassen zaehlt der Schwung
    k.addEventListener('pointerdown', (e) => {
      fertig = true;
      gezogen = false;
      if (e.isPrimary && e.button === 0 && !e.target.closest('.punkte')) zug = { x: e.clientX, y: e.clientY, spur: [[e.clientX, e.timeStamp]] };
    });
    k.addEventListener('pointermove', (e) => {
      if (!zug) return;
      if (e.pointerType === 'mouse' && !(e.buttons & 1)) { loslassen(e); return; }
      let dx = e.clientX - zug.x;
      if (!gezogen) {
        if (Math.abs(dx) < 10 || Math.abs(dx) < Math.abs(e.clientY - zug.y)) return;
        gezogen = true;
        k.setPointerCapture(e.pointerId);
        k.classList.add('zieht');
      }
      zug.spur = [...zug.spur.slice(-3), [e.clientX, e.timeStamp]];
      if ((i === 0 && dx > 0) || (i === felder.length - sichtbar() && dx < 0)) dx *= .35;
      spur.style.transform = `translateX(calc(${-i * 100 / sichtbar()}% + ${dx}px))`;
    });
    const loslassen = (e) => {
      if (!zug) return;
      if (gezogen) {
        const [x0, t0] = zug.spur[0], dx = e.clientX - zug.x;
        const weg = e.type === 'pointercancel' ? 0 : dx + (e.clientX - x0) / Math.max(1, e.timeStamp - t0) * 200;
        const feld = k.clientWidth / sichtbar();
        const schritte = Math.abs(weg) > 40 ? -Math.sign(weg) * Math.min(sichtbar(), Math.max(1, Math.round(Math.abs(weg) / feld))) : 0;
        k.classList.remove('zieht');
        zeigen(Math.max(0, Math.min(i + schritte, felder.length - sichtbar())));
      }
      zug = null;
    };
    ['pointerup', 'pointercancel'].forEach((t) => k.addEventListener(t, loslassen));
    k.addEventListener('dragstart', (e) => e.preventDefault());
    k.addEventListener('click', (e) => { if (gezogen) { e.preventDefault(); e.stopPropagation(); gezogen = false; } }, true);
    if (!ruhig && k.dataset.auto !== 'nein') setInterval(() => { if (!halt && !fertig && !document.hidden) zeigen(i + 1); }, 5000);
    addEventListener('resize', () => zeigen(i));
    zeigen(0);
  });

  // Kontaktleiste am Handy: erst nach dem Startbereich, weg bei Formular und Fuss
  const schnell = document.querySelector('[data-schnell]');
  const kopfBereich = document.querySelector('main > section');
  const stoerer = [document.getElementById('anfrage'), document.querySelector('.fuss__raster')].filter(Boolean);
  const da = new Map();
  if (schnell && kopfBereich) {
  const io = new IntersectionObserver((liste) => {
    liste.forEach((e) => da.set(e.target, e.isIntersecting));
    schnell.classList.toggle('ist-da', da.get(kopfBereich) === false && !stoerer.some((el) => da.get(el)));
  });
  [kopfBereich, ...stoerer].forEach((el) => io.observe(el));
  }

  // Folge Industrieboden: der gelesene Schritt zeigt sein Bild
  const folge = new IntersectionObserver((liste) => liste.forEach((e) => {
    if (!e.isIntersecting) return;
    document.querySelectorAll('[data-bild]').forEach((f) => f.classList.toggle('ist-aktiv', f.dataset.bild === e.target.dataset.schritt));
  }), { rootMargin: '-45% 0px -45% 0px' });
  document.querySelectorAll('[data-schritt]').forEach((li) => folge.observe(li));

  // Galerie: Pfeile blaettern um ein Foto
  const reihe = document.querySelector('[data-galerie]');
  if (reihe) [['[data-galerie-vor]', 1], ['[data-galerie-zurueck]', -1]].forEach(([wahl, r]) => {
    document.querySelector(wahl)?.addEventListener('click', () => reihe.scrollBy({ left: r * reihe.firstElementChild.offsetWidth, behavior: ruhig ? 'auto' : 'smooth' }));
  });

  // Karte: Google wird erst nach dem Klick geladen
  document.querySelectorAll('[data-karte]').forEach((knopf) => knopf.addEventListener('click', () => {
    const feld = knopf.closest('.lageplan'), bild = document.createElement('iframe');
    bild.src = 'https://www.google.com/maps?q=Hemsbach&z=13&output=embed';
    bild.title = feld.getAttribute('aria-label');
    feld.replaceChildren(bild);
    feld.classList.add('ist-geladen');
    bild.focus();
  }));

  const formular = document.querySelector('[data-formular]');
  const regeln = [
    ['f-name', (v) => v.trim().length > 1],
    ['f-tel', (v) => v.replace(/\D/g, '').length >= 6],
    ['f-mail', (v) => v === '' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)],
  ];
  formular?.addEventListener('submit', (e) => {
    e.preventDefault();
    let erstes = null;
    regeln.forEach(([id, ok]) => {
      const feld = document.getElementById(id), gut = ok(feld.value);
      feld.setAttribute('aria-invalid', !gut);
      document.getElementById(`${id}-fehler`).hidden = gut;
      if (!gut) erstes ||= feld;
    });
    formular.querySelector('[data-erfolg]').hidden = !!erstes;
    erstes?.focus();
  });
})();
