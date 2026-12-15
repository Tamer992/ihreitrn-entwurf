/* Ihre IT Rhein-Neckar: Interaktion
   Kein Framework, keine externen Abhängigkeiten.
   Alles hier ist Komfort: die Seite funktioniert auch ohne JavaScript. */

(function () {
  'use strict';

  /* --- Portraet: die Gegenfassung vorladen -------------------------------
     Das Portraet liegt zweimal vor, auf hellem und auf dunklem Grund, weil
     der Bildhintergrund exakt die Seitenfarbe traegt. Beim Umschalten tauscht
     das Stylesheet die Datei. Ist die andere noch nicht geladen, zeigt der
     Browser kurz weiter die alte: dann steht ein dunkles Rechteck auf heller
     Seite, sichtbar als Kante unter der Person. Vorladen behebt das.

     Die Adresse wird aus dem Stylesheet abgeleitet statt hier wiederholt,
     damit Versionsstempel und Groesse nicht doppelt gepflegt werden muessen. */
  (function () {
    var portraet = document.querySelector('.portraet-hg');
    if (!portraet) return;

    function vorladen() {
      var bg = window.getComputedStyle(portraet).backgroundImage || '';
      var treffer = bg.match(/url\(["']?([^"')]+)["']?\)/);
      if (!treffer) return;
      var jetzt = treffer[1];
      var andere = jetzt.indexOf('portrait-hell') !== -1
        ? jetzt.replace('portrait-hell', 'portrait-dunkel')
        : jetzt.replace('portrait-dunkel', 'portrait-hell');
      if (andere === jetzt) return;
      var bild = new Image();
      if ('fetchPriority' in bild) { bild.fetchPriority = 'low'; }
      bild.decoding = 'async';
      bild.src = andere;
    }

    /* Sofort anstossen, nicht erst im Leerlauf: wer gleich nach dem Laden
       umschaltet, saehe sonst weiter die alte Fassung. Niedrige Prioritaet,
       damit der uebrige Seitenaufbau Vorrang behaelt. */
    vorladen();
  })();

  /* --- Hell / Dunkel umschalten ----------------------------------------- */
  /* Der Ausgangszustand wird bereits im <head> gesetzt (siehe Inline-Skript),
     damit beim Laden nichts aufblitzt. Hier kommt nur die Bedienung dazu. */

  var STORAGE_KEY = 'iirn-theme';
  var toggle = document.querySelector('.theme-toggle');
  var wechselZeit = 0;

  function systemPrefersDark() {
    return window.matchMedia('(prefers-color-scheme: dark)').matches;
  }

  function currentTheme() {
    var set = document.documentElement.getAttribute('data-theme');
    if (set === 'dark' || set === 'light') return set;
    return systemPrefersDark() ? 'dark' : 'light';
  }

  function describeToggle() {
    if (!toggle) return;
    var next = currentTheme() === 'dark' ? 'hellen' : 'dunklen';
    toggle.setAttribute('aria-label', 'Zur ' + next + ' Darstellung wechseln');
    toggle.setAttribute('title', 'Zur ' + next + ' Darstellung wechseln');
  }

  if (toggle) {
    describeToggle();

    toggle.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      // Alle Farben wechseln gemeinsam (siehe .thema-wechsel in style.css)
      var root = document.documentElement;
      root.classList.add('thema-wechsel');
      window.clearTimeout(wechselZeit);
      wechselZeit = window.setTimeout(function () { root.classList.remove('thema-wechsel'); }, 250);
      root.setAttribute('data-theme', next);
      try { localStorage.setItem(STORAGE_KEY, next); } catch (e) { /* Privatmodus */ }
      faerbeLeiste();
      describeToggle();
    });

    // Seit 25.09.2026 setzt das Skript im <head> immer data-theme (Standard
    // seit 18.10.2026 hell). Dieser Teil greift nur noch, falls das einmal fehlt.
    var scheme = window.matchMedia('(prefers-color-scheme: dark)');
    var onScheme = function () {
      var stored = null;
      try { stored = localStorage.getItem(STORAGE_KEY); } catch (e) { /* egal */ }
      if (!stored) describeToggle();
    };

    if (typeof scheme.addEventListener === 'function') {
      scheme.addEventListener('change', onScheme);
    } else if (typeof scheme.addListener === 'function') {
      scheme.addListener(onScheme);
    }
  }

  /* --- Browserleiste auf dem Handy ------------------------------------- */

  /* Die Statusleiste des Handys folgt theme-color. Seit die Kopfzeile aus
     Glas ist (23.10.2026), sieht man durch sie den Navy-Footer, sobald er
     darunter liegt. Damit die Statusleiste dann nicht als heller Streifen
     über der Kopfzeile steht, bekommt sie dort den Farbton des Glases über
     Navy. Im dunklen Modus ist der Unterschied zu klein, dort bleibt sie. */
  var leiste = document.querySelector('meta[name="theme-color"]');
  var kopf = document.querySelector('.header');
  var fuss = document.querySelector('.footer');

  function faerbeLeiste() {
    if (!leiste) return;
    var farbe = currentTheme() === 'dark' ? '#0b111b' : '#fbfaf7';
    if (farbe === '#fbfaf7' && kopf && fuss &&
        fuss.getBoundingClientRect().top < kopf.getBoundingClientRect().bottom) {
      farbe = '#7d8999';
    }
    if (leiste.getAttribute('content') !== farbe) leiste.setAttribute('content', farbe);
  }

  window.addEventListener('scroll', faerbeLeiste, { passive: true });
  window.addEventListener('resize', faerbeLeiste);
  faerbeLeiste();

  /* Glas erst einschalten, wenn die Seite gezeichnet ist (siehe .glas-bereit
     in style.css). Zwei Bilder warten, damit der Hintergrund sicher steht. */
  function glasAn() {
    var setzen = function () { document.documentElement.classList.add('glas-bereit'); };
    window.requestAnimationFrame(function () { window.requestAnimationFrame(setzen); });
    window.setTimeout(setzen, 400); // falls der Browser keine Bilder zeichnet
  }
  if (document.readyState === 'complete') glasAn();
  else window.addEventListener('load', glasAn);

  /* --- Mobile-Menü ------------------------------------------------------ */

  var burger = document.querySelector('.burger');
  var mobileNav = document.getElementById('mobile-nav');

  /* Alles, was neben der Schublade liegt, wird ausgeblendet, solange sie offen
     ist: sonst wandert der Tabulator hinter die abgedunkelte Flaeche und der
     Screenreader liest die verdeckte Seite weiter vor. Der Burger-Knopf bleibt
     ausdruecklich bedienbar, er ist zugleich der Schliessknopf. Ebenso der
     Hell/Dunkel-Schalter (Wunsch vom 06.10.2026). */
  var nebenan = null;

  function nebenanAusblenden(offen) {
    if (!nebenan) {
      nebenan = [
        document.querySelector('.skip-link'),
        document.querySelector('.header .brand'),
        document.querySelector('.header .nav'),
        document.querySelector('.header__cta'),
        document.getElementById('main'),
        document.querySelector('.footer'),
        document.querySelector('.callbar')
      ].filter(Boolean);
    }
    nebenan.forEach(function (el) {
      if (offen) { el.setAttribute('inert', ''); } else { el.removeAttribute('inert'); }
    });
  }

  var FOKUSSIERBAR = 'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';

  /* Reihenfolge der Fokusfalle: erst der Burger, dann der Inhalt der
     Schublade. Von hinten springt der Tabulator wieder auf den Burger. */
  function fokusKette() {
    var kette = [burger];
    // Hell/Dunkel bleibt auch bei offenem Menue bedienbar.
    var schalter = document.querySelector('.header .theme-toggle');
    if (schalter && schalter.offsetWidth) kette.push(schalter);
    Array.prototype.push.apply(kette, mobileNav.querySelectorAll(FOKUSSIERBAR));
    return kette;
  }

  /* Breite der Scrollbar messen und als --sb hinterlegen. Muss vor dem Sperren
     geschehen, danach ist die Scrollbar weg und die Messung ergaebe 0. Ohne
     diesen Ausgleich rutscht die Seite beim Oeffnen um die Scrollbarbreite zur
     Seite, siehe den Kommentar zu body.is-locked in style.css. */
  function setzeMenue(offen) {
    if (!burger || !mobileNav) return;
    if (offen) {
      var breite = window.innerWidth - document.documentElement.clientWidth;
      document.documentElement.style.setProperty('--sb', breite + 'px');
    }
    burger.setAttribute('aria-expanded', String(offen));
    mobileNav.classList.toggle('is-open', offen);
    document.body.classList.toggle('is-locked', offen);
    nebenanAusblenden(offen);
    if (!offen) document.documentElement.style.removeProperty('--sb');

    if (offen) {
      var erster = mobileNav.querySelector(FOKUSSIERBAR);
      if (erster) erster.focus();
    }
  }

  function closeMenu() {
    setzeMenue(false);
  }

  if (burger && mobileNav) {
    burger.addEventListener('click', function () {
      setzeMenue(burger.getAttribute('aria-expanded') !== 'true');
    });

    mobileNav.addEventListener('click', function (event) {
      // Ein Link schließt das Menü, ein Klick auf die abgedunkelte Fläche
      // neben der Schublade ebenfalls. Die Fläche ist das Element selbst,
      // die Abdunkelung liegt in seinem ::before.
      if (event.target === mobileNav || event.target.closest('a')) closeMenu();
    });

    document.addEventListener('keydown', function (event) {
      if (burger.getAttribute('aria-expanded') !== 'true') return;

      if (event.key === 'Escape') {
        closeMenu();
        burger.focus();
        return;
      }

      /* inert haelt den Fokus schon in aller Regel fest. Die Falle hier faengt
         den Rest ab: aeltere Browser ohne inert und den Sprung ueber das Ende
         der Kette hinaus in die Adresszeile des Browsers. */
      if (event.key !== 'Tab') return;

      var kette = fokusKette();
      if (!kette.length) return;

      var erster = kette[0];
      var letzter = kette[kette.length - 1];
      var aktiv = document.activeElement;
      var drinnen = aktiv === burger || mobileNav.contains(aktiv);

      if (!drinnen) {
        (event.shiftKey ? letzter : erster).focus();
        event.preventDefault();
      } else if (event.shiftKey && aktiv === erster) {
        letzter.focus();
        event.preventDefault();
      } else if (!event.shiftKey && aktiv === letzter) {
        erster.focus();
        event.preventDefault();
      }
    });

    // Beim Wechsel auf Desktop-Breite darf kein gesperrter Body zurückbleiben.
    /* 84em, genau wie in style.css. Vorher stand hier 70em, dadurch schloss
       sich das Menue beim Aufziehen des Fensters schon bei 1120px, obwohl
       der Burger-Knopf bis 1344px in Gebrauch bleibt. */
    var desktop = window.matchMedia('(min-width: 84em)');
    var onBreakpoint = function (event) { if (event.matches) closeMenu(); };

    if (typeof desktop.addEventListener === 'function') {
      desktop.addEventListener('change', onBreakpoint);
    } else if (typeof desktop.addListener === 'function') {
      desktop.addListener(onBreakpoint);
    }
  }

  /* --- Kopfzeile verdichtet sich beim Scrollen -------------------------- */

  var header = document.querySelector('.header');

  if (header) {
    var ticking = false;

    var updateHeader = function () {
      header.classList.toggle('is-stuck', window.scrollY > 40);
      ticking = false;
    };

    window.addEventListener('scroll', function () {
      if (!ticking) {
        window.requestAnimationFrame(updateHeader);
        ticking = true;
      }
    }, { passive: true });

    updateHeader();
  }

  /* --- Karte Einzugsgebiet: Ort auswaehlen ------------------------------
     Zeigen mit der Maus hebt die Zone schon per CSS hervor. Auf dem Handy
     gibt es kein Zeigen, deshalb waehlt Antippen, Klicken oder Enter einen
     Ort (oder einen Legendeneintrag) aus: seine Zone bleibt hervorgehoben,
     unter der Karte steht, was die Anfahrt kostet. Nochmal antippen oder
     daneben tippen hebt die Auswahl auf. */
  Array.prototype.forEach.call(document.querySelectorAll('.karte'), function (karte) {
    var info = karte.querySelector('.karte__info');
    var aktiv = null;

    function waehle(el) {
      if (aktiv) {
        aktiv.classList.remove('ist-aktiv');
        aktiv.setAttribute('aria-pressed', 'false');
      }
      if (!el || el === aktiv) {
        aktiv = null;
        karte.removeAttribute('data-aktiv');
        if (info) info.textContent = info.getAttribute('data-standard');
        return;
      }
      aktiv = el;
      el.classList.add('ist-aktiv');
      el.setAttribute('aria-pressed', 'true');
      karte.setAttribute('data-aktiv', el.getAttribute('data-zone'));
      if (info) info.textContent = el.getAttribute('data-info');
    }

    karte.addEventListener('click', function (event) {
      waehle(event.target.closest('[data-info]'));
    });

    karte.addEventListener('keydown', function (event) {
      if (event.key !== 'Enter' && event.key !== ' ') return;
      var el = event.target.closest('[data-info]');
      if (!el) return;
      event.preventDefault();
      waehle(el);
    });
  });

  /* --- Sanftes Einblenden beim Scrollen --------------------------------- */

  var revealTargets = document.querySelectorAll('.reveal');
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (!revealTargets.length) return;

  if (reduceMotion || !('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(revealTargets, function (element) {
      element.classList.add('is-visible');
    });
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.06 });

  Array.prototype.forEach.call(revealTargets, function (element) {
    observer.observe(element);
  });
})();
