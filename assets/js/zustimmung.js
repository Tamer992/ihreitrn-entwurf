// Cookie-Banner für Google Analytics 4 (18.12.2026). Google lädt erst nach „Akzeptieren“.
// Eigene Datei, weil die CSP keine Inline-Skripte erlaubt.
(function () {
  // shortcut: Mess-ID fehlt noch. Tamer legt die GA4-Property an und trägt G-... hier ein, bis dahin lädt nichts von Google.
  var GA_ID = '';
  var KEY = 'ihreitrn-zustimmung';
  var leiste;

  function wahl() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function merken(w) { try { localStorage.setItem(KEY, w); } catch (e) {} }

  function laden() {
    if (!/^G-[A-Z0-9]+$/.test(GA_ID) || window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }

  // Widerruf: Google-Cookies auf allen möglichen Domain-Varianten löschen
  function loeschen() {
    var d = location.hostname.replace(/^www\./, '');
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (n.indexOf('_ga') !== 0) return;
      ['', '; domain=' + d, '; domain=.' + d].forEach(function (x) {
        document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + x;
      });
    });
  }

  function zeigen(fokus) {
    if (!leiste) {
      leiste = document.createElement('section');
      leiste.className = 'zustimmung';
      leiste.setAttribute('aria-label', 'Cookie-Einstellungen');
      // Link aus dem Fuß übernehmen, damit ein Pfad-Präfix (GitHub-Vorschau) erhalten bleibt
      var ziel = document.querySelector('[data-zustimmung-oeffnen]');
      var href = ziel ? ziel.getAttribute('href') : '/datenschutz#cookies';
      leiste.innerHTML = '<p>Darf ich mit Google Analytics zählen, welche Seiten gelesen werden? Dafür setzt Google Cookies. Ohne Ihre Zustimmung lädt die Seite nichts von Google. <a href="' + href + '">Mehr dazu</a></p>'
        + '<div class="zustimmung__knoepfe">'
        + '<button type="button" class="knopf knopf--rand" data-wahl="nein"><span>Ablehnen</span></button>'
        + '<button type="button" class="knopf knopf--rand" data-wahl="ja"><span>Akzeptieren</span></button>'
        + '</div>';
      leiste.addEventListener('click', function (e) {
        var b = e.target.closest('[data-wahl]');
        if (!b) return;
        var w = b.getAttribute('data-wahl'), vorher = wahl();
        merken(w);
        leiste.hidden = true;
        document.documentElement.classList.remove('mit-zustimmung');
        if (w === 'ja') laden();
        else { loeschen(); if (vorher === 'ja') location.reload(); }
      });
      document.body.appendChild(leiste);
    }
    leiste.hidden = false;
    document.documentElement.classList.add('mit-zustimmung');
    if (fokus) leiste.querySelector('button').focus();
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-zustimmung-oeffnen]');
    if (!a) return;
    e.preventDefault();
    zeigen(true);
  });

  var w = wahl();
  if (w === 'ja') laden();
  else if (w !== 'nein') zeigen(false);
})();
