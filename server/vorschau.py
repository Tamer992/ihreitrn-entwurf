# ===========================================================================
# Vorschauserver fuer die lokale Ansicht
#
# Warum nicht "python -m http.server": die Seite verlinkt intern auf kurze
# Adressen ohne .html (/leistungen statt /leistungen.html). Der eingebaute
# Server kennt die nicht und antwortet mit 404, die Navigation ist damit
# unbrauchbar. Dieser hier macht dasselbe wie nginx auf dem Server:
# gibt es die angefragte Datei nicht, wird "<name>.html" versucht.
#
# Aufruf (Port ist optional, Standard 8790):
#   python server/vorschau.py
#   python server/vorschau.py 4173
#
# Beenden mit Strg+C. Diese Datei wird nicht hochgeladen, sie steht ueber
# "server/" in der Ausschlussliste.
# ===========================================================================

import http.server
import os
import sys

# Port: Argument hat Vorrang, dann die Umgebungsvariable PORT (die setzt das
# Vorschau-Werkzeug der Entwicklungsumgebung), sonst 8790.
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", 8790))
ORDNER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    # Windows kennt AVIF und WebP in seiner Registrierung meist nicht. Ohne
    # diese beiden Zeilen gingen die Bilder als application/octet-stream raus
    # und der Browser zeigte in der Vorschau nichts an, obwohl auf dem Server
    # alles stimmt. nginx liefert die Typen aus seiner eigenen mime.types.
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".avif": "image/avif",
        ".webp": "image/webp",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ORDNER, **kwargs)

    # Vorschau soll nie aus dem Browser-Cache kommen, sonst sieht man nach einer Änderung den alten Stand.
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def translate_path(self, path):
        ziel = super().translate_path(path)
        if not os.path.exists(ziel) and not path.endswith("/"):
            mit_endung = ziel + ".html"
            if os.path.isfile(mit_endung):
                return mit_endung
        return ziel


if __name__ == "__main__":
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as srv:
        print("Vorschau laeuft auf http://127.0.0.1:%d" % PORT)
        print("Ordner: %s" % ORDNER)
        print("Beenden mit Strg+C")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("Beendet.")
