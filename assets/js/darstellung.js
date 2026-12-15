/* Ihre IT Rhein-Neckar: Darstellung vor dem ersten Bildaufbau festlegen,
   damit nichts aufblitzt. Wird im <head> ohne defer geladen.

   Standard ist dunkel (seit 02.11.2026, vom 18.10. bis 01.11. hell); hell nur, wenn jemand
   es ueber den Umschalter gewaehlt hat. Ohne JavaScript gilt die Systemeinstellung.

   Liegt als eigene Datei statt direkt im Seitenkopf: Die Inhaltsrichtlinie
   des Servers (CSP) laesst Inline-Skripte nur mit passender Pruefsumme zu,
   und die aendert sich bei jeder Kleinigkeit. Eine Datei von der eigenen
   Seite ist immer erlaubt ('self'). */
(function () {
  var d = document.documentElement;
  d.className += ' js';
  var t = null;
  try { t = localStorage.getItem('iirn-theme'); } catch (e) { /* Privatmodus */ }
  if (t !== 'light') t = 'dark';
  d.setAttribute('data-theme', t);
  if (t === 'dark') {
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.content = '#0b111b';
  }
  /* Die goldene Linie unter der Kopfzeile blendet nur beim Ankommen auf der
     Seite und beim Neuladen ein, nicht bei jedem Klick innerhalb der Seite (05.10.2026).
     Dafuer genuegt die Herkunftsadresse, im Browser wird nichts gespeichert. */
  try {
    var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
    var neuGeladen = nav && nav.type === 'reload';
    if (!neuGeladen && document.referrer && new URL(document.referrer).host === location.host) d.className += ' kopf-ruhig';
  } catch (e) { /* ungueltige Herkunft: Linie blendet ein */ }
})();
