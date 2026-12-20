// Mehrstufiges Anfrageformular: eine Frage je Bildschirm, Kachel antippen = Antwort und weiter.
// Ohne dieses Skript bleibt es ein normales Formular mit allen Feldern (Server prüft ohnehin).
(() => {
  const form = document.querySelector('[data-mehrstufig]');
  if (!form) return;
  const stufen = [...form.querySelectorAll('.stufe')];
  const kopf = form.querySelector('.mehrstufig__kopf');
  const zurueck = form.querySelector('.mehrstufig__zurueck');
  const stand = form.querySelector('.mehrstufig__stand');
  const balken = form.querySelector('.mehrstufig__balken');
  const fehler = form.querySelector('.mehrstufig__fehler');
  let jetzt = 0, tastatur = false;
  const geladen = Date.now();

  form.classList.add('ist-stufen');
  kopf.hidden = balken.hidden = false;

  const zeige = (n, fokus = true) => {
    const alt = stufen[jetzt];
    jetzt = n;
    stufen.forEach((s, i) => {
      s.classList.toggle('aktiv', i === n);
      s.classList.toggle('vorher', i < n);
      s.inert = i !== n;
    });
    if (alt !== stufen[n]) alt.classList.add('geht');
    setTimeout(() => alt.classList.remove('geht'), 200);
    stand.textContent = `Schritt ${n + 1} von ${stufen.length}`;
    balken.style.setProperty('--anteil', (n + 1) / stufen.length);
    zurueck.disabled = n === 0;
    if (fokus) (stufen[n].querySelector('input:checked') || stufen[n].querySelector('input, textarea'))?.focus({ preventScroll: true });
  };

  const weiter = () => { if (jetzt < stufen.length - 1) zeige(jetzt + 1); };

  // Pfeiltasten wählen nur aus; weiter geht es erst mit Enter oder Leertaste
  form.addEventListener('keydown', (e) => {
    if (e.target.type !== 'radio') return;
    tastatur = e.key.startsWith('Arrow');
    if (e.key === 'Enter') { e.preventDefault(); e.target.checked = true; weiter(); }
  });
  form.addEventListener('pointerdown', () => { tastatur = false; });
  // click statt change: auch die schon gewählte Kachel nach "Zurück" führt weiter
  form.addEventListener('click', (e) => {
    if (e.target.type !== 'radio' || tastatur) return;
    setTimeout(weiter, 160);
  });
  zurueck.addEventListener('click', () => { if (jetzt > 0) zeige(jetzt - 1); });

  const zeigeFehler = (text, feld) => {
    fehler.textContent = text;
    fehler.hidden = !text;
    form.querySelectorAll('[aria-invalid]').forEach((f) => f.removeAttribute('aria-invalid'));
    if (feld) { feld.setAttribute('aria-invalid', 'true'); feld.focus(); }
  };

  const pruefen = () => {
    for (let i = 0; i < 3; i++) {
      if (!stufen[i].querySelector('input:checked')) { zeige(i); return 'Bitte wählen Sie eine Antwort aus.'; }
    }
    const f = form.elements;
    if (f.name.value.trim().length < 2) return [f.name, 'Bitte geben Sie Ihren Namen an.'];
    const k = f.kontakt.value.trim();
    const mail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(k);
    const tel = /^[0-9 +()\/-]+$/.test(k) && k.replace(/\D/g, '').length >= 6;
    if (!mail && !tel) return [f.kontakt, 'Bitte geben Sie eine Telefonnummer oder E-Mail-Adresse an, unter der ich Sie erreiche.'];
    if (!/^\d{5}$/.test(f.plz.value.trim())) return [f.plz, 'Die Postleitzahl hat fünf Ziffern, zum Beispiel 69502.'];
    return null;
  };

  form.noValidate = true;
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const p = pruefen();
    if (p) { if (Array.isArray(p)) zeigeFehler(p[1], p[0]); return; } // Auswahlfehler: zeige() springt schon zur offenen Frage
    zeigeFehler('');
    const knopf = form.querySelector('.mehrstufig__senden');
    knopf.disabled = true;
    knopf.querySelector('span').textContent = 'Wird gesendet';
    try {
      const r = await fetch(form.action, { method: 'POST', body: (() => { const p = new URLSearchParams(new FormData(form)); p.set('_t', Date.now() - geladen); return p; })(), headers: { Accept: 'application/json' } });
      const d = await r.json().catch(() => ({}));
      if (!r.ok || !d.ok) throw new Error(d.fehler || 'Die Anfrage konnte nicht gesendet werden.');
      const danke = document.createElement('div');
      danke.className = 'mehrstufig__danke';
      danke.setAttribute('role', 'status');
      danke.tabIndex = -1;
      danke.innerHTML = '<h3>Danke, Ihre Anfrage ist angekommen.</h3><p>Ich melde mich innerhalb einer Stunde. Wenn es eilt, rufen Sie an: <a href="tel:+4915207872002">01520 7872002</a>.</p>';
      form.replaceWith(danke);
      danke.focus();
    } catch (err) {
      zeigeFehler(`${err.message} Bitte rufen Sie an: 01520 7872002.`);
      knopf.disabled = false;
      knopf.querySelector('span').textContent = 'Anfrage senden';
    }
  });

  zeige(0, false);
})();
