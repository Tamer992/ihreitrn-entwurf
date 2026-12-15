# ===========================================================================
# Erzeugt zu jedem eingebundenen Foto die AVIF- und die WebP-Fassung
#
# Warum: im HTML steht um jedes Foto ein <picture>-Block, der dem Browser
# drei Formate anbietet. Er nimmt das erste, das er versteht. AVIF ist bei
# gleicher Bildqualitaet rund 60 % kleiner als JPEG, das JPEG bleibt als
# Rueckfalllinie fuer alte Browser liegen.
#
# Wer ein Foto austauscht, muss dieses Skript danach laufen lassen, sonst
# zeigen aktuelle Browser weiter das alte Motiv aus der AVIF-Datei.
#
# Einmalig vorbereiten:
#   py -m pip install --user pillow
#
# Aufruf (im Projektordner):
#   py server/bilder-umwandeln.py
#
# Kommt ein weiteres Foto dazu, gehoert sein Dateiname unten in FOTOS.
#
# Nicht dabei ist das Portraet auf "Ueber mich". Es liegt als Hintergrundbild
# im Stylesheet, nicht als <img>, und sein Bildhintergrund traegt exakt die
# Seitenfarbe. Jede Umkodierung verschiebt die um ein bis zwei Stufen, und
# genau dort waere eine Kante sichtbar. Siehe README, "Fotos austauschen".
#
# Diese Datei wird nicht hochgeladen, sie steht ueber "server/" in der
# Ausschlussliste.
# ===========================================================================

import os
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow fehlt. Erst installieren:  py -m pip install --user pillow")

FOTOS = [
    "vor-ort-800.jpg",
    "vor-ort-1600.jpg",
    "geschaefts-800.jpg",
    "geschaefts-1600.jpg",
]

# Qualitaetsstufen. Am 07.09.2026 nachgemessen: PSNR 38 bis 40 dB gegenueber
# dem JPEG, also kein sichtbarer Unterschied, bei rund 60 % weniger Daten.
AVIF_QUALITAET = 58
WEBP_QUALITAET = 80

ORDNER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img"
)


def main():
    os.chdir(ORDNER)
    alt = neu = 0
    print("%-24s %9s %9s %9s" % ("Datei", "JPEG", "AVIF", "WebP"))

    for name in FOTOS:
        if not os.path.isfile(name):
            print("  fehlt, uebersprungen: %s" % name)
            continue

        stamm = os.path.splitext(name)[0]
        bild = Image.open(name).convert("RGB")
        bild.save(stamm + ".avif", format="AVIF", quality=AVIF_QUALITAET, speed=4)
        bild.save(stamm + ".webp", format="WEBP", quality=WEBP_QUALITAET, method=6)

        a = os.path.getsize(name)
        b = os.path.getsize(stamm + ".avif")
        c = os.path.getsize(stamm + ".webp")
        alt += a
        neu += b
        print("%-24s %8.0fk %8.0fk %8.0fk" % (name, a / 1024, b / 1024, c / 1024))

    if alt:
        print("\nJPEG gesamt %.0f kB, AVIF gesamt %.0f kB, gespart %.0f %%"
              % (alt / 1024, neu / 1024, round(100 - neu * 100.0 / alt)))
    print("Fertig. Ordner: %s" % ORDNER)


if __name__ == "__main__":
    main()
