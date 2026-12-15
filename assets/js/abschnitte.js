/* Leistungs-Auswahl: Sprungmarken (#netzwerk, #wartung ...) wählen die passende Gruppe vor dem Scrollen.
   Dazu der Bernstein-Strich: seine Lage und Höhe folgen dem gewählten Reiter (CSS in bewegung.css). */
(function () {
  var auswahlen = document.querySelectorAll('.sel');

  function strich() {
    Array.prototype.forEach.call(auswahlen, function (sel) {
      var tab = sel.querySelector('.sel__radio:checked + .sel__tab');
      if (!tab) return;
      sel.style.setProperty('--strich-y', tab.offsetTop + 'px');
      sel.style.setProperty('--strich-h', tab.offsetHeight);
      sel.classList.add('hat-strich');
    });
  }

  function zeige() {
    var ziel = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    var panel = ziel && ziel.closest('.sel__panel');
    if (panel) {
      var radio = document.getElementById(panel.getAttribute('data-sel'));
      if (radio && !radio.checked) radio.checked = true;
      ziel.scrollIntoView();
    }
    strich();
  }

  // Reiter selbst schalten statt per Label: kein Fokus auf das Radio-Feld (sonst scrollt der Browser, mit
  // scroll-behavior:smooth sogar sichtbar nach oben) und der Reiter bleibt an derselben Bildschirmstelle,
  // auch wenn das alte Panel über ihm zuklappt.
  document.addEventListener('click', function (e) {
    var tab = e.target.closest && e.target.closest('.sel__tab');
    var radio = tab && document.getElementById(tab.getAttribute('for'));
    if (!radio) return;
    e.preventDefault();
    if (radio.checked) return;
    var wurzel = document.documentElement;
    var vorher = tab.getBoundingClientRect().top;
    var alt = wurzel.style.scrollBehavior;
    wurzel.style.scrollBehavior = 'auto';
    radio.checked = true;
    var diff = tab.getBoundingClientRect().top - vorher;
    if (Math.abs(diff) > 1) window.scrollBy(0, diff);
    wurzel.style.scrollBehavior = alt;
    strich();
  });

  document.addEventListener('change', strich);
  window.addEventListener('resize', strich);
  window.addEventListener('hashchange', zeige);
  window.addEventListener('load', zeige);
  strich();
})();
