# Bild- und Schriftnachweis

Diese Datei hält fest, woher Fotos, Schriften und Grafiken der Website stammen und
unter welcher Lizenz sie genutzt werden dürfen.

**Sie gehört nicht auf den Webserver.** Wie `README.md` bleibt sie hier im Ordner
und wird nicht hochgeladen.

Warum es sie gibt: Nutzungsrechte lassen sich nur nachweisen, solange man weiß,
woher etwas kommt. In zwei Jahren erinnert sich niemand mehr, und dann steht man
bei einer Nachfrage ohne Beleg da.

---

## 1. Fotos

Alle vier Motive stammen von [Unsplash](https://unsplash.com).

### Die Lizenz

Die **Unsplash-Lizenz** erlaubt das Herunterladen, Bearbeiten und Verwenden der
Fotos kostenlos, ausdrücklich auch **gewerblich**, und **ohne Pflicht zur
Namensnennung**. Die Lizenz ist **unwiderruflich**: Was einmal heruntergeladen
wurde, darf dauerhaft weiterverwendet werden, auch wenn das Foto später von
Unsplash verschwindet.

Nicht erlaubt ist, die Fotos unverändert weiterzuverkaufen oder damit einen
Konkurrenzdienst zu Unsplash aufzubauen. Beides ist hier nicht der Fall.

Lizenztext: <https://unsplash.com/de/lizenz>

### Was Unsplash *nicht* abdeckt

Unsplash sichert **keine Persönlichkeits- und Markenrechte** zu. Sind auf einem
Foto erkennbare Personen, fremde Logos oder Markenprodukte zu sehen, können diese
trotz gültiger Unsplash-Lizenz Ansprüche geltend machen, gerade bei werblicher
Nutzung.

**Für die hier verwendeten Motive ist das unkritisch**: Es sind ausschließlich
Technikaufnahmen ohne Gesichter und ohne erkennbare Marken.

### Die vier Motive

Jedes Motiv liegt in zwei Größen vor: `-800.jpg` für Handys, `-1600.jpg` für große
Bildschirme.

| Datei | Motiv | Verwendet auf | Fotograf | Unsplash-Adresse |
|---|---|---|---|---|
| `vor-ort-800/1600` (`.avif`, `.webp`, `.jpg`) | Laptop mit geöffnetem Gehäuse, Hände mit Schraubendreher (Hochformat-Original, auf 3:2 zugeschnitten) | Startseite, Abschnitt „Vor Ort oder per Fernwartung“ | Samsung Memory (@samsungmemory), Unsplash-Foto „Eine Person arbeitet an einem Stück Elektronik“, <https://unsplash.com/photos/fxKvHGDICcQ>, heruntergeladen am 01.11.2026 (ersetzt am selben Tag das Foto ohne bekannte Quelle, Sicherung in `_sicherung/vor-ort-foto-2026-11-01/`). Auf dem Foto ist an der SSD der Schriftzug „Samsung“ klein erkennbar. |
| `werkstatt-800.jpg`<br>`werkstatt-1600.jpg` | Arbeit im Inneren eines geöffneten Computers | Leistungen, Gruppe „Reparatur & Hardware“ | _(unbekannt, siehe unten)_ | _(unbekannt, siehe unten)_ |
| `netzwerk-800.jpg`<br>`netzwerk-1600.jpg` | WLAN-Router mit mehreren Antennen | Leistungen, Gruppe „Probleme lösen“ | _(unbekannt, siehe unten)_ | _(unbekannt, siehe unten)_ |
| `geschaefts-800.jpg`<br>`geschaefts-1600.jpg` | Aufgeräumter Büroarbeitsplatz mit Monitor und Notebook | Nicht mehr verwendet, am 05.10.2026 ersetzt durch `buero-*` (siehe unten) | _(unbekannt, siehe unten)_ | _(unbekannt, siehe unten)_ |

### Warum die Quellen fehlen

**Die Fotos hat nicht Tamer Kumaru ausgesucht, sondern Claude beim Bau der Website
am 20. August 2026.** Die Auswahl erfolgte bei Unsplash, die Adressen der einzelnen
Fotos wurden damals aber nicht mitgeschrieben. Am 27. August wurde danach gesucht:
im Sitzungsordner, in den Protokollen, im Browser-Cache und in den Bilddateien
selbst. Die Dateien enthalten keinerlei Metadaten, weder EXIF noch IPTC noch XMP.
Die Adressen sind damit nicht mehr rekonstruierbar.

**Was das praktisch bedeutet:** wenig. Die Unsplash-Lizenz verlangt keine
Namensnennung und ist unwiderruflich. Ein fehlender Nachweis ist kein Rechtsmangel,
sondern nur eine Lücke in der eigenen Dokumentation. Wer trotzdem Gewissheit will,
hat zwei Möglichkeiten:

1. **Rückwärtssuche.** Die Bilder liegen öffentlich auf `ihreitrn.de`. Bei
   [TinEye](https://tineye.com) oder [Google Bilder](https://images.google.com)
   lässt sich die Adresse eines Bildes einfügen, statt es hochzuladen. Findet die
   Suche die Unsplash-Seite, hier eintragen.
2. **Austauschen.** Vier neue Fotos bei Unsplash aussuchen und die Adresse
   **beim Herunterladen sofort** notieren. Dateinamen und Größen beibehalten, dann
   muss an den HTML-Dateien nichts geändert werden.

**Am besten wären eigene Fotos.** Ein Bild vom eigenen Arbeitsplatz oder von einem
echten Einsatz wirkt bei einem Dienstleister aus der Nachbarschaft deutlich stärker
als ein Stockfoto, und die Rechtefrage stellt sich gar nicht erst. Besonders ein
Porträtfoto auf „Über mich“ schafft mehr Vertrauen als jedes gekaufte Bild.

---


### Startseiten-Foto (Entwurf 05.10.2026)

Ersetzt die animierte Grafik oben auf der Startseite. Tamers Wahl aus 15 Vorschlägen (Nr. 9).

| Dateien | Motiv | Fotograf | Unsplash-Adresse |
|---|---|---|---|
| `arbeitsplatz-720/1200/1800` (`.webp`, `.jpg`) | Eingerichteter Arbeitsplatz: Laptop, Bildschirm und Maus auf einem Holzschreibtisch | Justin Morgan | <https://unsplash.com/photos/macbook-pro-on-brown-wooden-table-bVoUMGH5gBY> |
| `buero-800/1600` (`.avif`, `.webp`, `.jpg`) | Kleines Büro mit mehreren Arbeitsplätzen, Bildschirmen und Pflanzen. Verwendet auf der Startseite (Gewerbe-Abschnitt) und auf Geschäftskunden („Für wen“), ersetzt `geschaefts-*` | Rodeo Project Management Software | <https://unsplash.com/photos/35QMoCd46HA> |

Heruntergeladen am 05.10.2026 in 2600 px Breite. Keine Personen, kein sichtbares Herstellerlogo. Auf dem Laptop-Bildschirm ist unscharf ein Webseiten-Editor zu sehen.

---

## 2. Schriften

Alle vier Schriften stehen unter der **SIL Open Font License 1.1** (OFL). Das ist
die freizügigste verbreitete Schriftlizenz:

- kostenlos, auch für gewerbliche Nutzung
- Einbettung als Webfont ausdrücklich erlaubt
- keine Namensnennung auf der Website nötig
- nicht erlaubt: die Schriftdatei selbst zu verkaufen oder eine abgewandelte
  Fassung unter demselben Namen zu verbreiten

| Datei in `assets/fonts/` | Schrift | Urheber | Lizenz |
|---|---|---|---|
| `space-grotesk-latin-wght-normal.woff2` | Space Grotesk | Florian Karsten | SIL OFL 1.1 |
| `schibsted-grotesk-latin-wght-normal.woff2` | Schibsted Grotesk (Überschriften, seit Design B) | Bakken & Bæck, Henrik Kongsvoll (Schibsted) | SIL OFL 1.1, Quelle: github.com/google/fonts/tree/main/ofl/schibstedgrotesk |
| `ibm-plex-mono-latin-600-normal.woff2` | IBM Plex Mono | IBM Corp. | SIL OFL 1.1 |
| `inter-latin-wght-normal.woff2`<br>`inter-latin-ext-wght-normal.woff2` | Inter | Rasmus Andersson | SIL OFL 1.1 |

Lizenztext: <https://openfontlicense.org>

Die Dateien liegen **lokal** auf dem eigenen Server, nicht bei Google Fonts. Das ist
nicht nur schneller, sondern auch der Grund, warum die Datenschutzerklärung ohne
Einwilligungsbanner auskommt: Es gehen keine Besucherdaten an Dritte.

### Falls Sie den vollen Lizenztext mitliefern möchten

Streng genommen sieht die OFL vor, dass der Lizenztext die Schriftdateien begleitet.
In der Praxis macht das bei Webfonts kaum jemand, und ein Risiko besteht hier nicht.
Wer es sauber will, lädt den Text unter <https://openfontlicense.org> herunter und
legt ihn als `assets/fonts/OFL.txt` ab. Hochgeladen werden muss er nicht.

---

## 3. Porträtfoto

| Datei | Größe | Verwendung |
|---|---|---|
| `assets/img/portraet-800.jpg` | 800 × 1200 | „Über mich“, Handys und kleine Bildschirme |
| `assets/img/portraet-1024.jpg` | 1024 × 1536 | „Über mich“, große Bildschirme |
| `assets/img/profilbild-tamer.jpg` | 720 × 720 | quadratisch, für Google-Unternehmensprofil und WhatsApp Business |

Alle drei stammen aus derselben Vorlage: `tamerbildhomepage.png` (1024 × 1535), Ihrem
eigenen Zuschnitt. Beim Erzeugen wurden **sämtliche Metadaten entfernt** — in den
veröffentlichten Dateien stehen weder Aufnahmeort noch Kamera oder Datum.

Die Originale liegen unter `C:\Users\TK\Downloads\tamerbild1.jpg` bis
`tamerbild3.jpg` (je 4157 × 6232). **Sichern Sie die woanders**, im Download-Ordner
sind sie schnell verloren. Aus ihnen lässt sich jederzeit ein anderer Zuschnitt
erzeugen.

### Wer hat das Foto gemacht?

| | |
|---|---|
| Fotograf / Studio | Tamer Kumaru, eigenes Foto (Angabe von Tamer am 01.11.2026; falls eine andere Person ausgelöst hat: deren Erlaubnis einholen) |
| Nutzungsrechte vereinbart am | nicht nötig bei eigenem Foto |

**Das ist kein Formalkram.** Bei einem Studiofoto liegt das Urheberrecht beim
Fotografen, nicht bei der abgebildeten Person. Für die Nutzung auf einer
gewerblichen Website brauchen Sie dessen Erlaubnis. In den meisten
Bewerbungsfoto-Paketen ist sie enthalten, aber eben nicht in allen. Wenn Sie sich
nicht sicher sind: einmal kurz nachfragen und die Antwort hier notieren.

Ihr eigenes Recht am Bild ist unproblematisch, Sie veröffentlichen sich selbst.

---

## 4. Eigene Grafiken

Diese Dateien sind aus Ihrer Logovorlage entstanden. Die Rechte liegen bei Ihnen,
es sind keine fremden Lizenzen im Spiel.

| Datei | Was es ist |
|---|---|
| `assets/img/logo.svg` | Logo für helle Hintergründe, aus der PDF-Vorlage nachgebaut |
| `assets/img/logo-invers.svg` | dasselbe für dunkle Hintergründe |
| `assets/img/logo-800.png`, `logo-2400.png` | Logo als PNG, transparent, heller Hintergrund |
| `assets/img/logo-invers-800.png`, `logo-invers-2400.png` | dasselbe für dunklen Hintergrund |
| `assets/img/favicon.svg` | Schild-Zeichen fürs Browser-Tab |
| `favicon.ico` | dasselbe für ältere Browser (16, 32 und 48 Pixel) |
| `assets/img/apple-touch-icon.png` | Symbol auf dem iPhone-Startbildschirm |
| `assets/img/icon-192.png`, `icon-512.png` | Symbole für Android |
| `assets/img/icon-maskable-512.png` | dasselbe mit Rand, für runde Symbole |
| `assets/img/og-image-2026-10.jpg` | Vorschaubild beim Teilen per WhatsApp und Facebook |
| `assets/img/og-image.png` | dasselbe Motiv unter dem alten Namen, siehe unten |
| `assets/img/profilbild-navy.png`, `profilbild-weiss.png` | Schild-Zeichen auf Navy bzw. Weiß, 1000 × 1000, für WhatsApp Business |
| `flyer/qr-ihreitrn.svg` | QR-Code auf `https://ihreitrn.de` |

Das Schild-Zeichen in der Kopfzeile und in der Fußzeile steckt zusätzlich direkt
als Code in den HTML-Dateien, damit es sich dem hellen und dunklen Modus anpasst.

---

## 5. Wenn Sie etwas austauschen

1. Neue Datei **exakt gleich benennen** wie die alte, dann muss am HTML nichts
   geändert werden
2. Beide Größen liefern (`-800.jpg` und `-1600.jpg`), sonst wird auf großen
   Bildschirmen unscharf oder auf Handys unnötig viel geladen
3. Den **Alternativtext** in der HTML-Datei anpassen, er beschreibt das Bild für
   Screenreader und Suchmaschinen
4. Hier in dieser Datei die **Quelle eintragen**, bevor Sie es vergessen

## Fotos für den Ankatec-Entwurf der Startseite (15.12.2026)

Alle von Unsplash (Unsplash-Lizenz, kostenlos), Dateien in `assets/img/`. Fotograf laut Fotoseite. Mischung aus Personen und Technik.

| Datei | Unsplash-Foto | Fotograf |
|---|---|---|
| team-laptop (Startbild) | Of_m3hMsoAA | judmackrill |
| paar-laptop | WpiWnDCu82Q | silverkblack |
| opa-enkel | OSXjbEEsz6c | silverkblack |
| buero-hell | 1777896193454-8b4863264f0b | claybanks |
| homeoffice | 1762983870490-63e5ba07105b | fazurrehman |
| team-buero | rtD_lcsN6_U | lreverchuk |
| terminkalender | FoKO4DpXamQ | erothermel |
| router-weiss | 1606904825846-647eb07f5be2 | comparefibre |
| drucker-theke | 1650094980833-7373de26feb6 | enginakyurt |
| server-gruen | 1680992044138-ce4864c2b962 | tylergm |
| laptop-oben | 1773418517565-672d9ed669f5 | 8bitspell |
| zuhause-sofa | 8HPLpr3hebU | surface |
| l-reparatur (Leistungen) | KhnRiIAgvsI | revendo |
| l-wlan (Leistungen, Optimierung und Pflege) | 0-3Pj0vXhQY | clynt |
| l-daten (Leistungen) | QP7RBa5r8HM | sasun1990 |
| l-fernwartung (Leistungen) | 8pb7Hq539Zw | dell |
| l-webseiten (Leistungen) | hGV2TfOh0ns | domenicoloia |
| l-einrichtung (Leistungen) | 2mc2B5iX6as | firmbee |
| u-arbeitsplatz (Leistungen, Unternehmen) | WTWYGDNBGts | markusspiske |
| u-netzwerk (Leistungen, Unternehmen) | eVWWr6nmDf8 | kirill2020 |
| u-sicherheit (Leistungen, Unternehmen), 15.12.2026 getauscht | iIJrUoeRoCQ | fantasyflip (Philipp Katzenberger) |
| u-betreuung (Leistungen, Unternehmen) | 7TpOlUnBMYk | silverkblack |
