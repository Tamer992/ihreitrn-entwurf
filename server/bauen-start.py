# Baut index.html im Ankatec-Aufbau mit den Texten von ihreitrn.de.
# Aufruf: python server/bauen-start.py   (liest index-original.html, schreibt index.html)
import re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
orig = os.path.join(R, 'index-original.html')
if not os.path.exists(orig):
    os.rename(os.path.join(R, 'index.html'), orig)
s = open(orig, encoding='utf-8').read()
head = s[s.index('<head>') + 6:s.index('</head>')]
head = re.sub(r'<link rel="preload"[^>]*>\s*', '', head)
head = re.sub(r'<link rel="stylesheet"[^>]*>\s*', '', head)
head = re.sub(r'<script src="assets/js/darstellung.js[^>]*></script>\s*', '', head)
head = head.replace('content="#fbfaf7"', 'content="#fbfaf7"')
head = head.replace('<link rel="icon"', '''<link rel="preload" href="/assets/fonts/lato-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/lato-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/ankatec.css?v=c5">
<link rel="stylesheet" href="/assets/css/ankatec-ihreitrn.css?v=31">
<script src="/assets/js/ankatec.js?v=1" defer></script>
<link rel="icon"''', 1)

TEL, TELF = '01520 7872002', 'tel:+4915207872002'
WA = 'https://wa.me/4915207872002?text=Guten%20Tag%2C%20ich%20br%C3%A4uchte%20Hilfe%20bei%20folgendem%20Problem%3A%20'
MAIL = 'mailto:kontakt@ihreitrn.de?subject=Anfrage%20IT-Hilfe'
PF = '<span class="knopf__pfeil" aria-hidden="true">→</span>'
def knopf(href, text, cls='', extra=''):
    return f'<a class="knopf {cls}" href="{href}"{extra}><span>{text}</span>{PF}</a>'
def ico(p): return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>'
I = {
 'phone': 'M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z',
 'eye': 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7-10-7-10-7zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
 'check': 'M20 6 9 17l-5-5',
 'book': 'M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5M9 7h6',
 'monitor': 'M3 4h18v12H3zM8 20h8M12 16v4',
 'printer': 'M7 9V3h10v6M7 18H5a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2M7 14h10v7H7z',
 'wifi': 'M2 9a15 15 0 0 1 20 0M5.5 12.6a10 10 0 0 1 13 0M9 16.2a5 5 0 0 1 6 0M12 20h.01',
 'shield': 'M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10zM9 12l2 2 4-4',
 'db': 'M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3',
 'remote': 'M3 4h18v12H3zM8 20h8M12 16v4M9 10l2 2 4-4',
 'user': 'M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z',
 'pin': 'M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12zM12 12a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
 'arrow': 'M5 12h14M13 6l6 6-6 6',
}
def kreis(k): return f'<span class="kreis">{ico(I[k])}</span>'

LOGO_MARK = '''<svg class="logo__zeichen" viewBox="13 13 214 214" aria-hidden="true" focusable="false"><path d="M120 17 215 54 215 120C215 174 174 207 120 223 66 207 25 174 25 120L25 54Z" fill="none" stroke="currentColor" stroke-width="8" stroke-linejoin="round"/><g fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"><path d="M120 72 120 118"/><path d="M82 150 120 118"/><path d="M158 150 120 118"/></g><circle cx="120" cy="72" r="10" fill="currentColor"/><circle cx="82" cy="150" r="10" fill="currentColor"/><circle cx="158" cy="150" r="10" fill="currentColor"/><circle cx="120" cy="118" r="14" fill="#e8a33d"/></svg>'''
LOGO = f'<a class="logo" href="/">{LOGO_MARK}<span class="logo__text">Ihre IT <span>Rhein-Neckar</span></span></a>'

ORTE = ['Hemsbach','Weinheim','Laudenbach','Hirschberg','Heppenheim','Viernheim','Mannheim','Heddesheim','Schriesheim','Ladenburg','Ilvesheim','Edingen-Neckarhausen','Bensheim','Birkenau','Mörlenbach','Lorsch','Einhausen','Lampertheim','Heidelberg','Rhein-Neckar-Kreis']
ORTSSEITE = {'Weinheim':'/it-service-weinheim','Mannheim':'/it-service-mannheim','Heppenheim':'/it-service-heppenheim','Viernheim':'/it-service-viernheim'}
orte_li = ''.join(f'<li><a href="{ORTSSEITE.get(o, "/kontakt#anfahrtskarte")}">{o}</a></li>' for o in ORTE)

kopf = f'''<a class="sprung" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf"><div class="kopf__innen">
{LOGO}
<nav class="nav" id="nav" aria-label="Hauptmenü"><ul class="nav__liste">
<li class="nav__dd nav__dd--mega"><a class="nav__link" href="/leistungen">Leistungen</a><div class="nav__unter mega"><div class="mega__innen">
<div class="mega__gruppe"><p class="mega__titel">Privatkunden</p><a href="/leistungen#einrichtung-und-installation">Einrichtung und Installation</a><a href="/leistungen#reparatur-und-hardware">Reparatur und Hardware</a><a href="/leistungen#optimierung-und-pflege">Optimierung und Pflege</a><a href="/leistungen#daten-und-sicherheit">Daten und Sicherheit</a><a href="/leistungen#fernwartung-und-betreuung">Fernwartung und Betreuung</a><a href="/leistungen#beratung-und-webseiten">Beratung und Webseiten</a></div>
<div class="mega__gruppe"><p class="mega__titel">Unternehmen</p><a href="/leistungen#arbeitsplatz">Arbeitsplatz</a><a href="/leistungen#netzwerk-und-cloud">Netzwerk und Cloud</a><a href="/leistungen#sicherheit-und-recht">Sicherheit und Recht</a><a href="/leistungen#betreuung">Betreuung</a><a href="/geschaeftskunden#wartungsvertrag">Wartungsvertrag</a></div>
<div class="mega__gruppe"><p class="mega__titel">Vor Ort in</p><a href="/it-service-weinheim">Weinheim</a><a href="/it-service-mannheim">Mannheim</a><a href="/it-service-heppenheim">Heppenheim</a><a href="/it-service-viernheim">Viernheim</a></div>
<a class="mega__bild" href="/leistungen"><img src="/assets/img/vor-ort-800.jpg" width="800" height="533" alt="" loading="lazy"><span>Alle Leistungen im Überblick</span></a>
</div></div></li>
<li><a class="nav__link" href="/geschaeftskunden">Unternehmen</a></li>
<li><a class="nav__link" href="/leistungen">Privatkunden</a></li>
<li><a class="nav__link" href="/preise">Preise</a></li>
<li><a class="nav__link" href="/ueber-mich">Über mich</a></li>
<li><a class="nav__link" href="/kontakt">Kontakt</a></li>
</ul>
<div class="nav__mobil"><a class="anruf" href="{TELF}" aria-label="Anrufen">{ico(I['phone'])}</a></div></nav>
<a class="knopf kopf__knopf" href="{TELF}"><span>{TEL}</span>{PF}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav"><span class="burger__a" aria-hidden="true"><i></i><i></i><i></i></span><span>Menü</span></button>
</div></header>'''

def tile(name, alt='', w=800, h=533):
    # Nimmt die vorhandene Größe (800 oder 720) und WebP nur, wenn die Datei existiert
    size = '800' if os.path.exists(os.path.join(R, 'assets/img', f'{name}-800.jpg')) else '720'
    webp = f'<source type="image/webp" srcset="/assets/img/{name}-{size}.webp">' if os.path.exists(os.path.join(R, 'assets/img', f'{name}-{size}.webp')) else ''
    return f'<picture class="tile">{webp}<img src="/assets/img/{name}-{size}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></picture>'

def tile_gross(name, alt=''):
    return f'<img src="/assets/img/{name}-800.jpg" srcset="/assets/img/{name}-800.jpg 800w, /assets/img/{name}-1600.jpg 1600w" sizes="(min-width: 64em) 50vw, 100vw" width="1600" height="1067" alt="{alt}" loading="lazy" decoding="async">'

def pic(name, alt='', cls='', lazy=True, w=1600, h=1067):
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"'
    return f'<picture><source type="image/webp" srcset="/assets/img/{name}-800.webp 800w, /assets/img/{name}-1600.webp 1600w" sizes="(min-width: 64em) 50vw, 100vw"><img{cls} src="/assets/img/{name}-800.jpg" srcset="/assets/img/{name}-800.jpg 800w, /assets/img/{name}-1600.jpg 1600w" sizes="(min-width: 64em) 50vw, 100vw" width="{w}" height="{h}" alt="{alt}"{l}></picture>'

start = f'''<section class="start">
<div class="start__text">
<p class="auge" data-lade="up" style="--d:200ms">IT-Service in Hemsbach und Umgebung</p>
<h1 data-lade="up" style="--d:300ms">Ihre IT. Sicher und einfach gelöst.</h1>
<p class="start__satz" data-lade="up" style="--d:350ms">IT-Hilfe für Zuhause und IT-Betreuung für Betriebe, in Hemsbach und Umgebung.</p>
<div class="knopfreihe" data-lade="up" style="--d:375ms">{knopf(TELF, TEL)}{knopf(WA, 'Per WhatsApp schreiben', 'knopf--rand', ' rel="noopener"')}</div>
<div class="qr" data-lade="up" style="--d:400ms"><img src="/assets/img/qr-anrufen.svg" width="92" height="92" alt="QR-Code: Mit dem Handy scannen, um {TEL} anzurufen"><p>Scannen und anrufen<br>{TEL}</p></div>
<dl class="zahlen" data-lade="in" style="--d:400ms">
<div><dd>Eine Person</dd><dt>Wer ans Telefon geht, kommt auch zu Ihnen.</dt></div>
<div><dd><span data-zahl="10">10</span>+ Jahre</dd><dt>Als gelernter IT-Systemelektroniker.</dt></div>
<div><dd>Keine Laufzeit</dd><dt>Sie melden sich, wenn Sie mich brauchen.</dt></div>
</dl>
</div>
<div class="start__bild">
<picture><source type="image/webp" srcset="/assets/img/team-laptop-800.webp 800w, /assets/img/team-laptop-1600.webp 1600w" sizes="(min-width: 64em) 50vw, 100vw"><img src="/assets/img/team-laptop-1600.jpg" srcset="/assets/img/team-laptop-800.jpg 800w, /assets/img/team-laptop-1600.jpg 1600w" sizes="(min-width: 64em) 50vw, 100vw" width="1600" height="1067" alt="Drei Kollegen und eine Kollegin schauen gemeinsam auf einen Laptop" fetchpriority="high" decoding="async"></picture>
<div class="start__glas" data-lade="right" style="--d:400ms"><h2>Rufen Sie an, ich berate Sie.</h2><p>Schildern Sie kurz Ihr Anliegen. Ich nenne Ihnen einen Termin.</p></div>
</div></section>'''

about = f'''<section class="raum about" aria-labelledby="about-titel">
<div class="geteilt"><div><p class="auge" data-a="up" style="--d:200ms">Über mich</p><h2 id="about-titel" data-a="up" style="--d:300ms">Ein Ansprechpartner für Zuhause und Betrieb</h2></div>
<p data-a="up" style="--d:350ms">Gelernter IT-Systemelektroniker, seit über 10 Jahren in der IT. Wenn Sie anrufen, sprechen Sie direkt mit mir, und ich bin es auch, der danach zu Ihnen kommt.</p></div>
<div data-a="in" style="--d:300ms">{pic('buero-hell', 'Heller Arbeitsraum mit zwei Schreibtischen und Bücherregalen', ' class="breitbild"')}</div></section>
<section class="raum haltung" aria-labelledby="haltung-titel">
<div data-a="left" style="--d:200ms"><p class="auge">So arbeite ich</p><h2 id="haltung-titel">Wer zu Ihnen kommt</h2></div>
<div data-a="right" style="--d:200ms">
<p>Ich komme zu Ihnen nach Hause oder ins Büro, auch abends und am Wochenende. Ich mache nur, was wir vorher besprochen haben, und suche in Ruhe die Ursache.</p>
<div class="zwei">
<div>{ico(I['user'])}<h3>Keine Vorkenntnisse nötig</h3><p>Ich erkläre alles verständlich und so oft Sie möchten. Ich schreibe Ihnen die wichtigsten Schritte auf.</p></div>
<div>{ico(I['eye'])}<h3>Die Ursache zu finden ist meine Aufgabe</h3><p>„Der Drucker druckt nicht mehr“ reicht völlig.</p></div>
</div></div></section>'''

def schritt(k, h, p): return f'<li>{kreis(k)}<div><h3>{h}</h3><p>{p}</p></div></li>'
ablauf = f'''<section class="ablauf" style="--foto:url(/assets/img/homeoffice-1600.webp)" aria-labelledby="ablauf-titel"><div class="ablauf__karte" data-a="right" style="--d:200ms"><h2 id="ablauf-titel">So läuft ein Termin ab</h2><ol>
{schritt('phone','Anrufen','Zwei Sätze genügen.')}{schritt('eye','Ansehen','Ich nenne Ursache und Plan.')}{schritt('check','Erledigen','Vor Ort oder per Fernwartung.')}{schritt('book','Erklären','Danach können Sie es allein.')}
</ol></div></section>'''

def pfeile(items): return '<ul class="pfeile">' + ''.join(f'<li><a href="{h}">{ico(I["arrow"])}{t}</a></li>' for h, t in items) + '</ul>'
schichten = f'''<section class="raum schichten" aria-labelledby="schichten-titel"><div class="mitte"><p class="auge" data-a="up" style="--d:200ms">Zwei Wege zu mir</p><h2 id="schichten-titel" data-a="up" style="--d:300ms">Ein Ansprechpartner für Zuhause und Betrieb</h2></div>
<div class="reihe"><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic('paar-laptop','Älteres Paar nutzt zu Hause gemeinsam einen Laptop')}</div>
<div data-a="right" style="--d:200ms"><p class="auge">Privatkunden und Senioren</p><h3 class="reihe__titel">IT, die zu Hause einfach funktioniert.</h3><p>Geräte, WLAN, Drucker.</p><p class="reihe__label">Leistungen</p>
{pfeile([('/leistungen#einrichtung-und-installation','Computer und Laptop einrichten'),('/leistungen#einrichtung-und-installation','Drucker installieren'),('/leistungen#optimierung-und-pflege','WLAN und Internet'),('/leistungen','Für Privatkunden')])}</div></div>
<div class="reihe reihe--um"><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic('team-buero','Kolleginnen und Kollegen besprechen sich im Büro am Laptop')}</div>
<div data-a="left" style="--d:200ms"><p class="auge">Unternehmen</p><h3 class="reihe__titel">IT-Betreuung für Praxis, Kanzlei und Betrieb.</h3><p>Netzwerk, Microsoft 365, Datensicherung.</p><p class="reihe__label">Leistungen</p>
{pfeile([('/geschaeftskunden#netzwerk-und-cloud','Netzwerk und WLAN'),('/geschaeftskunden#netzwerk-und-cloud','Microsoft 365 und E-Mail'),('/geschaeftskunden#sicherheit-und-recht','Datensicherung und NAS'),('/geschaeftskunden','Für Unternehmen')])}</div></div>
<div class="reihe"><div class="reihe__bild" data-a="auf" style="--d:100ms">{tile_gross('zuhause-sofa','Frau sitzt zu Hause auf dem Sofa und arbeitet lächelnd am Laptop')}</div>
<div data-a="right" style="--d:200ms"><p class="auge">Vor Ort oder per Fernwartung</p><h3 class="reihe__titel">Ich komme zu Ihnen.</h3><p>Ich komme zu Ihnen nach Hause oder in den Betrieb. Kleinere Dinge gehen auch per Fernwartung. Sie stimmen vorher zu und sehen alles mit.</p><p class="reihe__label">Schnelle Hilfe</p>
{pfeile([('/leistungen#fernwartung-und-betreuung','Schnelle Hilfe ohne Termin'),('/leistungen#fernwartung-und-betreuung','Regelmäßige Pflege'),('/leistungen#fernwartung-und-betreuung','Laufende Betreuung')])}</div></div></section>'''

aktion = f'''<section class="raum"><div class="aktion" style="background:linear-gradient(90deg,#0f1b2d 15%,rgba(15,27,45,.25) 80%),url(/assets/img/terminkalender-1600.jpg) center/cover" data-a="right"><h2>Termin vereinbaren</h2><p>Schildern Sie kurz Ihr Anliegen. Ich nenne Ihnen einen Termin.</p>{knopf(TELF, TEL, 'knopf--weiss')}</div></section>'''

def karte(k, h, p, href): return f'<li data-a="up" style="--d:0ms"><article class="karte">{kreis(k)}<h3>{h}</h3><p>{p}</p><a class="knopf" href="{href}"><span>Mehr erfahren<span class="nur-sr"> zu {h}</span></span>{PF}</a></article></li>'
angebot = f'''<section class="raum angebot" aria-labelledby="angebot-titel"><div class="mitte"><p class="auge" data-a="up" style="--d:200ms">Leistungen</p><h2 id="angebot-titel" data-a="up" style="--d:300ms">IT-Hilfe für Computer, Drucker und WLAN</h2><p class="mitte__text" data-a="up" style="--d:350ms">Ich helfe Privathaushalten und Senioren, bei Ihnen zu Hause oder per Fernwartung.</p></div>
<ul class="karten">
{karte('monitor','Computer und Laptop einrichten','Windows, Programme und Ihre Daten vom alten Gerät.','/leistungen#einrichtung-und-installation')}
{karte('printer','Drucker installieren','Im WLAN, mit Scan, auch vom Handy aus.','/leistungen#einrichtung-und-installation')}
{karte('wifi','WLAN und Internet','Router richtig eingestellt, Empfang bis ins hintere Zimmer.','/leistungen#optimierung-und-pflege')}
{karte('shield','Virenentfernung','Viren und Werbefenster weg, guter Schutz eingerichtet.','/leistungen#daten-und-sicherheit')}
{karte('db','Datensicherung einrichten','Automatisch, auf Festplatte oder in die Cloud.','/leistungen#daten-und-sicherheit')}
{karte('remote','Schnelle Hilfe ohne Termin','Einstellungen, Updates, kurze Fragen. Sie beenden die Verbindung jederzeit.','/leistungen#fernwartung-und-betreuung')}
</ul></section>'''

def grund(n, img, h, p): return f'<li data-a="steig" style="--d:{n*90}ms"><div class="grund" style="--foto:url(/assets/img/{img})"><h3>{h}</h3><p>{p}</p></div></li>'
warum = f'''<section class="raum warum" aria-labelledby="warum-titel"><div class="mitte"><p class="auge" data-a="up" style="--d:200ms">So arbeite ich</p><h2 id="warum-titel" data-a="up" style="--d:300ms">Worauf Sie sich verlassen können</h2></div><ul>
{grund(1,'router-weiss-800.jpg','Ich sage, wenn sich etwas nicht lohnt','Vor der Reparatur, nicht danach.')}
{grund(2,'opa-enkel-800.jpg','Sie bekommen ein Blatt in die Hand','Was eingerichtet ist, welche Zugänge es gibt, wohin gesichert wird.')}
{grund(3,'drucker-theke-800.jpg','Nachfragen ist inklusive','Ich erkläre es ein zweites Mal.')}
{grund(4,'server-gruen-800.jpg','Ihre Passwörter bleiben bei Ihnen','Ich schreibe sie nirgends auf.')}
</ul></section>'''

foto = f'''<section class="foto" style="--foto:url(/assets/img/laptop-oben-1600.webp)" aria-labelledby="foto-titel"><div class="foto__karte"><h2 id="foto-titel">Fernwartung: Sie sehen alles mit</h2><p>Kleinere Dinge gehen per Fernwartung, ohne Anfahrt. Sie geben die Verbindung frei, sehen alles mit und beenden sie, wann Sie möchten.</p><p><strong>Wichtig:</strong> Ich rufe nie unaufgefordert an. Meldet sich jemand so bei Ihnen, legen Sie auf.</p>{knopf(TELF, TEL, 'knopf--weiss')}</div></section>'''

gebiet = f'''<section class="raum gebiet" aria-labelledby="gebiet-titel"><div class="mitte"><p class="auge" data-a="up" style="--d:200ms">Einsatzgebiet</p><h2 id="gebiet-titel" data-a="up" style="--d:300ms">Vor Ort in Hemsbach, Weinheim und im Rhein-Neckar-Kreis</h2><p class="mitte__text" data-a="up" style="--d:350ms">Mein Standort ist Hemsbach. Von hier aus bin ich an der Bergstraße, in Viernheim, Mannheim und im Rhein-Neckar-Kreis unterwegs.</p></div>
<div class="gebiet__band" data-a="up" style="--d:200ms"><div class="karussell karussell--orte" data-karussell data-punkte="nein"><ul class="spur">{orte_li}</ul></div></div>
<p class="gebiet__mehr"><a href="/kontakt#anfahrtskarte">Anfahrt und Orte →</a></p></section>'''

def frage(q, a): return f'<details name="fragen" data-a="up" style="--d:200ms"><summary>{q}</summary><p>{a}</p></details>'
fragen = f'''<section class="raum fragen" aria-labelledby="fragen-titel"><div class="mitte"><p class="auge" data-a="up" style="--d:200ms">Fragen</p><h2 id="fragen-titel" data-a="up" style="--d:300ms">Das werde ich oft gefragt</h2></div><div class="fragen__liste">
{frage('Kommen Sie auch abends oder am Wochenende?','Ja. Termine gibt es nach Absprache, auch abends und am Wochenende, zum gleichen Preis.')}
{frage('Muss ich vorher wissen, woran es liegt?','Nein. „Der Drucker druckt nicht mehr“ reicht völlig. Die Ursache zu finden ist meine Aufgabe.')}
{frage('Was soll ich zum Termin bereithalten?','Alles, was zur Einrichtung gehört: E-Mail-Adresse und zugehöriges Passwort, den WLAN-Schlüssel, die Zugangsdaten Ihres Internetanbieters sowie Apple-ID oder Google-Konto samt Passwort. Ich notiere und speichere nichts davon.')}
{frage('Ich kenne mich mit Technik kaum aus. Ist das in Ordnung?','Ja, natürlich. Ich erkläre alles verständlich und so oft Sie möchten. Ich schreibe Ihnen die wichtigsten Schritte auf.')}
</div></section>'''

anfrage = f'''<section class="raum anfrage" id="anfrage" aria-labelledby="anfrage-titel"><div data-a="left" style="--d:200ms"><p class="auge">Kontakt</p><h2 id="anfrage-titel">IT-Hilfe anfragen in Hemsbach und Umgebung</h2><p>Am schnellsten geht es per Telefon. In zwei Minuten klären wir, worum es geht und wann ich vorbeikomme. Sie können mir auch per WhatsApp oder E-Mail schreiben.</p>
<dl class="kontaktwege">
<div><dt>Anrufen</dt><dd><a href="{TELF}">{TEL}</a><br>Der direkteste Weg. Bin ich gerade bei einem Kunden, rufe ich Sie innerhalb einer Stunde zurück.</dd></div>
<div><dt>WhatsApp</dt><dd><a href="{WA}" rel="noopener">Nachricht schreiben</a><br>Praktisch, wenn Sie mir ein Foto vom Bildschirm oder vom Gerät schicken möchten.</dd></div>
<div><dt>E-Mail</dt><dd><a href="{MAIL}">kontakt@ihreitrn.de</a><br>Für ausführlichere Anliegen. Sie bekommen innerhalb eines Tages Antwort.</dd></div>
<div><dt>Erreichbarkeit</dt><dd>Telefonisch Montag bis Sonntag von 8 bis 20 Uhr. Termine gibt es auch abends und am Wochenende.</dd></div>
</dl></div>
<div class="formkarte" data-a="right" style="--d:200ms"><h3>Halten Sie das bitte bereit</h3><p>Wenn Sie das griffbereit haben, geht der Termin schneller:</p>
<ul class="haken"><li>E-Mail-Adresse und zugehöriges Passwort</li><li>WLAN-Schlüssel, steht oft auf der Rückseite des Routers</li><li>Zugangsdaten Ihres Internetanbieters (Telekom, Vodafone, 1&amp;1 …)</li><li>Apple-ID oder Google-Konto samt Passwort</li><li>Unterlagen zu Gerät, Vertrag oder Fernsehbox</li></ul>
<p>Ich notiere und speichere nichts davon, die Daten bleiben bei Ihnen.</p>
<h3>Das hilft mir am Telefon</h3><p>Um welches Gerät geht es, seit wann ist das so, und was steht auf dem Bildschirm? Und in welchem Ort wohnen Sie? Wenn Sie nicht alles wissen, rufen Sie trotzdem an. Dafür bin ich da.</p>
<div class="knopfreihe">{knopf(TELF, TEL)}{knopf('/kontakt', 'Alle Kontaktwege', 'knopf--rand')}</div></div></section>'''

fuss = f'''<footer class="fuss">
<div class="fuss__oben">{LOGO}<div class="fuss__cta"><p>Termin vereinbaren</p>{knopf(TELF, TEL)}</div></div>
<div class="fuss__raster">
<div><h2>Kontakt</h2><p>Ihre IT Rhein-Neckar<br>Tamer Kumaru</p><ul><li><a href="{TELF}">{TEL}</a></li><li><a href="{WA}" rel="noopener">WhatsApp</a></li><li><a href="mailto:kontakt@ihreitrn.de">kontakt@ihreitrn.de</a></li></ul><p>Erreichbar Montag bis Sonntag, 8 bis 20 Uhr. Termine nach Vereinbarung.</p></div>
<div><h2>Seiten</h2><ul><li><a href="/">Start</a></li><li><a href="/geschaeftskunden">Unternehmen</a></li><li><a href="/leistungen">Privatkunden</a></li><li><a href="/preise">Preise</a></li><li><a href="/ueber-mich">Über mich</a></li><li><a href="/kontakt">Kontakt</a></li></ul></div>
<div><h2>Einsatzgebiet</h2><ul class="orte"><li><a href="/it-service-weinheim">IT-Service Weinheim</a></li><li><a href="/it-service-mannheim">IT-Service Mannheim</a></li><li><a href="/it-service-heppenheim">IT-Service Heppenheim</a></li><li><a href="/it-service-viernheim">IT-Service Viernheim</a></li></ul></div>
</div>
<div class="fuss__unten"><p>© 2026 Ihre IT Rhein-Neckar · Tamer Kumaru</p><p><a href="/impressum">Impressum</a> &nbsp; <a href="/datenschutz">Datenschutz</a></p><p>Diese Website setzt keine Cookies und verwendet keine Analyse-Werkzeuge.</p></div>
<nav class="schnell" aria-label="Schnellkontakt" data-schnell><a class="schnell__weg" href="{TELF}"><span class="schnell__art">Anrufen</span><span class="schnell__wert">{TEL}</span></a><a class="schnell__weg schnell__weg--wa" href="{WA}" rel="noopener"><span class="schnell__art">WhatsApp</span><span class="schnell__wert">Schreiben</span></a></nav>
</footer>'''

out = f'''<!DOCTYPE html>
<html lang="de">
<head>{head}</head>
<body>
{kopf}
<main id="inhalt">
{start}
{about}
{ablauf}
{schichten}
{aktion}
{angebot}
{warum}
{foto}
{gebiet}
{fragen}
{anfrage}
</main>
{fuss}
</body>
</html>
'''
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out))


# ---------- Leistungen ----------
lo = open(os.path.join(R, 'leistungen-original.html'), encoding='utf-8').read()
lhead = lo[lo.index('<head>') + 6:lo.index('</head>')]
lhead = re.sub(r'<link rel="preload"[^>]*>\s*', '', lhead)
lhead = re.sub(r'<link rel="stylesheet"[^>]*>\s*', '', lhead)
lhead = re.sub(r'<script src="assets/js/darstellung.js[^>]*></script>\s*', '', lhead)
lhead = lhead.replace('content="#fbfaf7"', 'content="#fbfaf7"')
lhead = re.sub(r'<title>.*?</title>', '<title>IT-Leistungen für Privatkunden und Unternehmen | Ihre IT Rhein-Neckar</title>', lhead, flags=re.S)
lhead = lhead.replace('<link rel="icon"', head[head.index('<link rel="preload"'):head.index('<link rel="icon"')] + '<link rel="icon"', 1)

KATS = [
 ('einrichtung-und-installation', 'Einrichtung und Installation', 'Alles, was neu ist, läuft danach so, wie Sie es brauchen.', 'l-einrichtung', 'Laptop, Tablet und Smartphone auf einem Holztisch',
  [('Computer und Laptop einrichten', 'Windows, Programme und Ihre Daten vom alten Gerät.'), ('Tablet und Smartphone einrichten', 'Kontakte, Fotos, WhatsApp, Schrift in Ihrer Größe.'), ('E-Mail einrichten', 'Auf Computer, Handy und Tablet, auch nach Anbieterwechsel.'), ('Drucker installieren', 'Im WLAN, mit Scan, auch vom Handy aus.'), ('MagentaTV, Vodafone TV und Fernsehbox', 'Receiver, Sender, Aufnahme und Mediathek.'), ('Zubehör anschließen', 'Monitor, Webcam, Festplatte, getestet mit Ihnen.')]),
 ('reparatur-und-hardware', 'Reparatur und Hardware', 'Ich suche die Ursache und sage Ihnen ehrlich, ob sich die Reparatur lohnt.', 'l-reparatur', 'Hände öffnen und reparieren einen Laptop',
  [('Computer und Handy reparieren', 'Fehlersuche, ehrliche Einschätzung, Daten vorher gesichert.'), ('Aufrüsten statt neu kaufen', 'SSD und mehr Arbeitsspeicher machen schneller.'), ('Reinigung und Wartung', 'Sauberer Lüfter, leises und schnelles Gerät.')]),
 ('optimierung-und-pflege', 'Optimierung und Pflege', 'Wenn etwas langsam ist oder nicht mehr will, bringe ich es wieder in Gang.', 'l-wlan', 'Geöffneter Laptop mit Lüfter und Reinigungspinsel',
  [('WLAN und Internet', 'Router richtig eingestellt, Empfang bis ins hintere Zimmer.'), ('Programme wieder zum Laufen bringen', 'Ursache finden, Programm wieder in Gang.'), ('Computer wieder schneller machen', 'Aufräumen, Updates nachholen, Bremsen entfernen.')]),
 ('daten-und-sicherheit', 'Daten und Sicherheit', 'Ihre Fotos, Dokumente und Zugänge sind geschützt und gesichert.', 'l-daten', 'Zahlenschloss auf einer Tastatur',
  [('Virenentfernung', 'Viren und Werbefenster weg, guter Schutz eingerichtet.'), ('Datensicherung einrichten', 'Automatisch, auf Festplatte oder in die Cloud.'), ('Passwörter ordnen', 'Passwort-Manager eingerichtet und erklärt.')]),
 ('fernwartung-und-betreuung', 'Fernwartung und Betreuung', 'Kurze Fragen klären wir per Fernwartung, ohne dass ich anreise.', 'l-fernwartung', 'Hand auf dem Laptop, daneben eine Tasse Kaffee',
  [('Schnelle Hilfe ohne Termin', 'Einstellungen, Updates, kurze Fragen. Sie beenden die Verbindung jederzeit.'), ('Regelmäßige Pflege', 'Updates, Aufräumen, Prüfung der Datensicherung.'), ('Laufende Betreuung', 'Fester Ansprechpartner, Umfang gemeinsam festgelegt.')]),
 ('beratung-und-webseiten', 'Beratung und Webseiten', 'Rat bei Kauf und Alltag, dazu Geräte und Zubehör auf Bestellung.', 'l-webseiten', 'Schreibtisch mit Laptop und Monitor, auf dem eine Webseite läuft',
  [('Kaufberatung', 'Ich berate beim Kauf und besorge das Gerät für Sie.'), ('IT-Beratung für den Alltag', 'Internetvertrag, Fotosicherung, Alltagsfragen.'), ('Professionelle Webseiten', 'Für Privatpersonen, Hobby und Verein: individuell gestaltet, schnell, ohne monatliche Gebühren.')]),
]
KATS_U = [
 ('arbeitsplatz', 'Arbeitsplatz', 'Jeder Mitarbeiter hat am ersten Tag einen Rechner, der läuft.', 'u-arbeitsplatz', 'Zwei Monitore auf einem hellen Büroschreibtisch',
  [('Arbeitsplätze einrichten', 'Rechner komplett, Zugänge sauber vergeben und beendet.'), ('Drucker und Multifunktionsgeräte', 'Scans landen direkt im richtigen Ordner.'), ('Zeiterfassung', 'Am Terminal, am Rechner oder per App.')]),
 ('netzwerk-und-cloud', 'Netzwerk und Cloud', 'Netzwerk, Postfächer und Ablage laufen, ohne dass Sie daran denken müssen.', 'u-netzwerk', 'Verkabelter Netzwerkschrank mit gelben und grünen Kabeln',
  [('Netzwerk und WLAN', 'Gästenetz, WLAN in jedem Raum, saubere Kabel.'), ('Microsoft 365 und E-Mail', 'Postfächer, Kalender und Ablage, auch beim Umzug.'), ('Professionelle Webseiten', 'Individuell gestaltet, mit Impressum, Datenschutz und Hosting zum Festpreis.')]),
 ('sicherheit-und-recht', 'Sicherheit und Recht', 'Daten gesichert, Zugriffe geregelt, Pflichten erfüllt.', 'u-sicherheit', 'Blau beleuchtete Laptop-Tastatur im Dunkeln',
  [('Datensicherung und NAS', 'Automatisch, mit gemeinsam geprüfter Wiederherstellung.'), ('IT-Sicherheit', 'Virenschutz, Updates, Passwörter und Zugriffsrechte.'), ('E-Rechnung', 'XRechnung oder ZUGFeRD, abgestimmt mit Ihrem Steuerbüro.')]),
 ('betreuung', 'Betreuung', 'Ein fester Ansprechpartner, der Ihren Betrieb kennt.', 'u-betreuung', 'Zwei Geschäftsleute geben sich die Hand',
  [('Regelmäßige Wartung', 'Einmal im Quartal, mit kurzem Bericht.'), ('Laufende Betreuung', 'Fester Ansprechpartner, Fernwartung, Termine vor Ort.'), ('Umzug und Neueröffnung', 'Internet und Netzwerk laufen vor dem ersten Arbeitstag.')]),
]
import unicodedata
def _slug(t):
    t = t.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')
_alle_items = [(k[0], t, d, k) for k in KATS + KATS_U for t, d in k[5]]
_titel_zaehler = {}
for _g, _t, _d, _k in _alle_items: _titel_zaehler[_t] = _titel_zaehler.get(_t, 0) + 1
_privat_ids = {k[0] for k in KATS}
SLUGS = {}
for _g, _t, _d, _k in _alle_items:
    sl_ = _slug(_t)
    if _titel_zaehler[_t] > 1 or sl_ in {x[0] for x in KATS + KATS_U}:
        sl_ += '-privat' if _g in _privat_ids else '-unternehmen'
    SLUGS[(_g, _t)] = sl_
def sl(g, t): return '/' + SLUGS[(g, t)]
def kat(i, k):
    id_, h, lead, img, alt, items = k
    um = ' reihe--um' if i % 2 else ''
    lis = ''.join(f'<li><h3><a href="{sl(id_, t)}">{t}</a></h3><p>{d}</p></li>' for t, d in items)
    return f'''<div class="reihe{um}" id="{id_}"><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic(img, alt)}</div>
<div data-a="{'left' if i % 2 else 'right'}" style="--d:200ms"><p class="auge">{i + 1:02d}</p><h2 class="reihe__titel">{h}</h2><p>{lead}</p><ul class="leistungsliste">{lis}</ul><div class="knopfreihe">{knopf("/" + id_, "Mehr zu " + h, "knopf--rand")}</div></div></div>'''
l_kopf = f'''<section class="raum about" aria-labelledby="l-titel">
<div class="geteilt"><div><p class="auge" data-a="up" style="--d:200ms">Für Zuhause und Betrieb</p><h1 id="l-titel" data-a="up" style="--d:300ms">IT-Leistungen für Privatkunden und Unternehmen</h1></div>
<div data-a="up" style="--d:350ms"><p>Ich helfe Privathaushalten, Senioren und Betrieben, bei Ihnen vor Ort oder per Fernwartung. Sie sagen mir, was nicht funktioniert. Den Rest klären wir am Telefon.</p><div class="knopfreihe">{knopf(TELF, TEL)}{knopf('/preise', 'Preise ansehen', 'knopf--rand')}</div></div></div>
<p class="sprungzeile" data-a="up" style="--d:450ms">Springen zu <a href="#{KATS[0][0]}">Privatkunden und Senioren</a> <a href="#{KATS_U[0][0]}">Unternehmen</a></p></section>'''
l_kats = ('<section class="raum schichten schichten--leistungen" aria-label="Leistungen für Privatkunden"><div class="mitte"><p class="auge">Für Privatkunden und Senioren</p><h2>IT, die zu Hause einfach funktioniert</h2></div>' + ''.join(kat(i, k) for i, k in enumerate(KATS)) + '</section>'
  '<section class="raum schichten schichten--leistungen" aria-label="Leistungen für Unternehmen"><div class="mitte"><p class="auge">Für Unternehmen</p><h2>IT für Betriebe ohne eigene IT-Abteilung</h2><p>Für einen einzelnen Auftrag oder als laufende Betreuung.</p></div>' + ''.join(kat(i, k) for i, k in enumerate(KATS_U)) + '</section>')
l_fragen = fragen.replace('Das werde ich oft gefragt', 'Das werde ich oft gefragt')
lout = f'''<!DOCTYPE html>
<html lang="de">
<head>{lhead}</head>
<body>
{kopf}
<main id="inhalt">
{l_kopf}
{l_kats}
{foto}
{ablauf}
{l_fragen}
{aktion}
{anfrage}
</main>
{fuss}
</body>
</html>
'''
open(os.path.join(R, 'leistungen.html'), 'w', encoding='utf-8').write(lout)
print('leistungen.html', len(lout))

# ---------------------------------------------------------------- weitere Seiten
import html as _h
def orig_head(name, titel=None):
    o = open(os.path.join(R, name + '-original.html'), encoding='utf-8').read()
    hd = o[o.index('<head>') + 6:o.index('</head>')]
    hd = re.sub(r'<link rel="preload"[^>]*>\s*', '', hd)
    hd = re.sub(r'<link rel="stylesheet"[^>]*>\s*', '', hd)
    hd = re.sub(r'<script src="assets/js/darstellung.js[^>]*></script>\s*', '', hd)
    hd = hd.replace('content="#fbfaf7"', 'content="#fbfaf7"')
    hd = hd.replace('<link rel="icon"', head[head.index('<link rel="preload"'):head.index('<link rel="icon"')] + '<link rel="icon"', 1)
    return o, hd
def sk(auge, h1, text, btns=''):
    b = f'<div class="knopfreihe">{btns}</div>' if btns else ''
    return f'''<section class="raum about seite-kopf" aria-labelledby="sk-titel"><div class="geteilt"><div><p class="auge" data-a="up" style="--d:200ms">{auge}</p><h1 id="sk-titel" data-a="up" style="--d:300ms">{h1}</h1></div><div data-a="up" style="--d:350ms"><p>{text}</p>{b}</div></div></section>'''
def faq_aus(o, titel='Das werde ich oft gefragt'):
    items = re.findall(r'<summary>(.*?)</summary>\s*<div>(.*?)</div>\s*</details>', o, re.S)
    if not items: return ''
    def ant(x):
        ps = re.findall(r'<p[^>]*>(.*?)</p>', x, re.S)
        return '</p><p>'.join(re.sub(r'\s+', ' ', p).strip() for p in ps)
    return fragen.split('<div class="fragen__liste">')[0].replace('Das werde ich oft gefragt', titel) + '<div class="fragen__liste">\n' + '\n'.join(frage(re.sub(r'\s+', ' ', q).strip(), ant(a)) for q, a in items) + '</div></section>'
def seite(name, main, titel=None, bodycls=''):
    o, hd = orig_head(name)
    out = f'''<!DOCTYPE html>
<html lang="de">
<head>{hd}</head>
<body>
{kopf}
<main id="inhalt">
{main}
</main>
{fuss}
</body>
</html>
'''
    open(os.path.join(R, name + '.html'), 'w', encoding='utf-8').write(out)
    print(name + '.html', len(out))
    return o
def sec(auge, h2, inner, extra='', cls=''):
    a = f'<p class="auge" data-a="up" style="--d:200ms">{auge}</p>' if auge else ''
    return f'<section class="raum {cls}"{extra}><div class="mitte">{a}<h2 data-a="up" style="--d:300ms">{h2}</h2></div>{inner}</section>'
def bsp(rows):  # (titel, dauer, text, preis)
    return '<ul class="beispiele">' + ''.join(f'<li data-a="up" style="--d:0ms"><div><h3>{t}</h3><p>{d}</p></div><strong>{pr}</strong></li>' for t, d, tx, pr in [(r[0], r[1], r[2], r[3]) for r in rows]) + '</ul>'
def preiskarte(label, gross, einheit, note, zeilen, id_=''):
    idx = f' id="{id_}"' if id_ else ''
    z = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in zeilen)
    return f'<article class="preiskarte"{idx} data-a="up" style="--d:100ms"><p class="auge">{label}</p><p class="preiskarte__zahl">{gross}<span>{einheit}</span></p><p>{note}</p><dl>{z}</dl></article>'
def liste_haken(items): return '<ul class="haken">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def infokarten(items): return '<ul class="infokarten">' + ''.join(f'<li data-a="up" style="--d:0ms"><h3>{t}</h3><p>{p}</p></li>' for t, p in items) + '</ul>'
def wrap(x, cls='schmal'): return f'<div class="{cls}">{x}</div>'
FERN = '<p class="hinweis" data-a="up"><strong>Wichtig zum Thema Fernwartung:</strong> Ich rufe nie unaufgefordert an. Meldet sich jemand so bei Ihnen, legen Sie auf.</p>'

# ---------- Preise
o = open(os.path.join(R, 'preise-original.html'), encoding='utf-8').read()
def beisp_aus(o):
    out = []
    for blk in re.findall(r'<li[^>]*class="[^"]*beispiel[^"]*"[^>]*>.*?</li>', o, re.S): out.append(blk)
    return out
PRIV = [('Neuen Laptop oder PC einrichten','ca. 1 bis 2 Std.','Einrichten, Daten und Fotos übernehmen, Bedienung erklären','69 bis 138 €'),
 ('Drucker anschließen und ins WLAN bringen','ca. 1 Std.','Inklusive Einrichtung auf Handy und Tablet','ab 69 €'),
 ('WLAN wieder stabil machen','ca. 1 bis 2 Std.','Signal prüfen, Router einstellen, bei Bedarf Verstärker einrichten','69 bis 138 €'),
 ('Viren entfernen und Schutz einrichten','ca. 1 bis 2 Std.','Schadsoftware entfernen, System prüfen, Schutz einrichten','69 bis 138 €'),
 ('Smartphone oder Tablet einrichten','ca. 1 Std.','Kontakte, Fotos und WhatsApp übernehmen, Bedienung anpassen','ab 69 €'),
 ('MagentaTV oder Vodafone TV einrichten','ca. 1 Std.','Box anschließen, Sender sortieren, Mediathek erklären','ab 69 €'),
 ('Kurze Hilfe per Fernwartung','Eine Einstellung, ein Update, eine Frage','','ab 17,25 €')]
BETR = [('Neuen Arbeitsplatz einrichten','ca. 1 bis 2 Std.','PC, Benutzerkonto, Postfach und Drucker einrichten, Daten übernehmen','89 bis 178 € netto'),
 ('Microsoft-365-Postfächer und Benutzer einrichten','ca. 2 bis 3 Std.','Konten anlegen, Postfächer umziehen, Geräte der Mitarbeiter verbinden','178 bis 267 € netto'),
 ('Datensicherung einrichten und testen','ca. 2 Std.','Sicherung einrichten, die Wiederherstellung einmal durchspielen','ab 178 € netto'),
 ('Firmen-WLAN und Netzwerk aufsetzen','ca. 2 bis 3 Std.','Router und Zugangspunkte einrichten, Gast-WLAN trennen','178 bis 267 € netto'),
 ('Netzwerkdrucker für mehrere Arbeitsplätze','ca. 1 bis 2 Std.','Gerät einbinden, auf allen PCs einrichten, Scan an das Postfach','89 bis 178 € netto'),
 ('Verdacht auf Schadsoftware prüfen','ca. 1 bis 2 Std.','Systeme prüfen, Schadsoftware entfernen, Schutz einrichten','89 bis 178 € netto'),
 ('Kurze Hilfe per Fernwartung','Eine Einstellung, ein Update, eine Frage','','ab 22,25 € netto')]
def bsp(rows):
    return '<ul class="beispiele">' + ''.join(f'<li><div><h3>{r[0]}</h3><p>{r[1]}' + (f' · {r[2]}' if r[2] else '') + f'</p></div><strong>{r[3]}</strong></li>' for r in rows) + '</ul>'
STUFEN = [('Hemsbach','Mein Standort, hier bin ich in wenigen Minuten','0 €'),('Bis 10 km','z. B. Weinheim, Heppenheim, Laudenbach, Hirschberg, Sulzbach','10 €'),('Bis 25 km','z. B. Bensheim, Viernheim, Mannheim, Heddesheim, Ladenburg, Schriesheim, Ilvesheim, Edingen-Neckarhausen','15 €'),('Weiter entfernt','Im übrigen Rhein-Neckar-Kreis, fragen Sie nach','nach Absprache'),('Fernwartung','Keine Anfahrt, nur die Arbeitszeit','keine Anfahrt')]
stufen = '<ul class="stufen">' + ''.join(f'<li data-a="up" style="--d:0ms"><div><h3>{a}</h3><p>{b}</p></div><strong>{c}</strong></li>' for a, b, c in STUFEN) + '</ul>'
preise_main = sk('Preise', 'Preise, die Sie vorher kennen.', 'Für Unternehmen und Privathaushalte gilt je ein fester Stundensatz, auch abends und am Wochenende. Sie investieren nur in die Zeit, die ich für Sie arbeite.', knopf(TELF, TEL) + knopf('/kontakt', 'Anfrage schreiben', 'knopf--rand')) + f'''
<section class="raum preise"><div class="preiskarten">
{preiskarte('Für Privathaushalte', '69 €', ' pro Stunde inkl. MwSt.', 'Das ist der Endpreis, er enthält 19 % MwSt.', [('Je Viertelstunde danach', '17,25 €'), ('Erstberatung am Telefon', 'kostenlos'), ('Bezahlung', 'bar oder Überweisung')])}
{preiskarte('Für Unternehmen', '89 €', ' netto pro Stunde', 'Zzgl. 19 % USt., das sind 105,91 € brutto.', [('Je Viertelstunde danach', '22,25 € netto'), ('Bestandsaufnahme vor Ort', 'kostenlos'), ('Rechnung', 'mit ausgewiesener USt.')])}
</div>
<div class="schmal preise__note" data-a="up">{liste_haken(['Vor Ort zählt die erste Stunde voll, danach rechne ich in Viertelstunden ab. Per Fernwartung zählt schon die erste Viertelstunde.', 'Abends und am Wochenende: gleicher Preis.', 'Erklären gehört zum Termin.', 'Ehrlicher Rat, ob sich eine Reparatur lohnt.'])}</div></section>
{sec('Anfahrt', 'In Hemsbach ohne Anfahrtspauschale', '<div class="schmal">' + stufen + '<p class="schmal__fuss">Für Privathaushalte sind die Beträge Endpreise inkl. MwSt., für Unternehmen netto zuzüglich MwSt.</p></div>', ' id="anfahrt"', 'sand')}
{sec('Beispiele aus dem Alltag', 'Was typische Aufträge kosten', '<div class="schmal"><p class="mitte__text" style="margin-bottom:2rem">Das sind Erfahrungswerte. Am Telefon nenne ich Ihnen eine Spanne für Ihr Anliegen.</p><h3 class="beispiele__titel">Privat, inkl. MwSt.</h3>' + bsp(PRIV) + '<h3 class="beispiele__titel">Unternehmen, netto</h3>' + bsp(BETR) + '<p class="schmal__fuss">Material wie Festplatte, Kabel oder WLAN-Verstärker besprechen wir vorher. Sie entscheiden, ob Sie es selbst besorgen. Webseiten und größere Vorhaben gibt es zum Festpreis nach Angebot.</p></div>', ' id="beispiele"')}
{faq_aus(o)}
{aktion}
'''
seite('preise', preise_main)

# ---------- Unternehmen
o = open(os.path.join(R, 'geschaeftskunden-original.html'), encoding='utf-8').read()
fakten = '<ul class="fakten">' + ''.join(f'<li data-a="up" style="--d:{i*90}ms"><strong>{a}</strong><span>{b}</span></li>' for i, (a, b) in enumerate([('Kostenlos', 'Die Bestandsaufnahme vor Ort, ein bis zwei Stunden.'), ('Schriftlich', 'Ihr Vorschlag mit Preisrahmen, unverbindlich.'), ('Keine Laufzeit', 'Ohne Vertrag auch kein Grundbetrag.')])) + '</ul>'
schritte = '<ol class="schritte3">' + ''.join(f'<li data-a="up" style="--d:{i*90}ms"><span class="schritte3__nr">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate([('Bestandsaufnahme', 'Ich sehe mir Ihre IT vor Ort an, ein bis zwei Stunden, kostenlos.'), ('Vorschlag mit Preisrahmen', 'Schriftlich, mit Preisrahmen. Kostenlos und unverbindlich.'), ('Umsetzung und danach', 'Außerhalb Ihrer Öffnungszeiten. Danach bleibe ich Ansprechpartner, ohne feste Laufzeit.')])) + '</ol>'
gk_main = sk('Für Unternehmen', 'IT-Service für Unternehmen', 'Für Praxis, Kanzlei, Handwerk, Laden und Büro: Ich übernehme Ihre IT, wenn Sie keinen eigenen IT-Mitarbeiter haben. Auch außerhalb Ihrer Öffnungszeiten.', knopf(TELF, TEL) + knopf(MAIL, 'E-Mail schreiben', 'knopf--rand')) + f'''
<section class="raum gk-fakten">{fakten}</section>
<section class="raum schichten schichten--leistungen" aria-label="Leistungen für Unternehmen"><div class="mitte"><p class="auge">Ohne eigene IT-Abteilung</p><h2>Ich übernehme die Rolle Ihrer IT-Abteilung</h2><p>Schon ab einem Arbeitsplatz. Ihr direkter Ansprechpartner, am Telefon und vor Ort. Für Praxen, Kanzleien, Handwerk, Gastronomie, Pflege, Vereine und Homeoffice.</p></div>{''.join(kat(i, k) for i, k in enumerate(KATS_U))}</section>
{sec('Beispiele aus dem Betrieb', 'Was typische Aufträge kosten', '<div class="schmal">' + bsp(BETR[:3] + BETR[-1:]) + '<p class="schmal__fuss">Für Unternehmen gelten 89 € netto pro Stunde, danach 22,25 € netto je Viertelstunde. <a href="/preise">Alle Preise und Beispiele</a></p></div>', '', 'sand')}
{sec('So läuft es ab', 'Bestandsaufnahme, Vorschlag, Umsetzung', schritte)}
<section class="raum sand" id="wartungsvertrag"><div class="mitte"><p class="auge" data-a="up">Preise und Wartungsvertrag</p><h2 data-a="up">Einzelauftrag oder feste Betreuung</h2></div><div class="preiskarten">
{preiskarte('Einzelauftrag', '89 €', ' netto pro Stunde', 'Zzgl. 19 % USt. Ohne Vertrag gibt es keine Laufzeit und keinen Grundbetrag.', [('Je Viertelstunde danach', '22,25 € netto'), ('Bestandsaufnahme vor Ort', 'kostenlos'), ('Anfahrt und Beispiele', '<a href="/preise">Preisseite</a>')])}
<article class="preiskarte" data-a="up" style="--d:100ms"><p class="auge">Wartungsvertrag</p><p class="preiskarte__zahl">ab 350 €<span> netto im Monat</span></p><p>Zzgl. 19 % USt. Drei Stunden sind inklusive. Was über die drei Stunden hinausgeht, berechne ich mit 89 € netto pro Stunde. Der Vertrag ist monatlich kündbar.</p>{liste_haken(['Einmal im Quartal ein Wartungstermin mit Updates, Virenschutz, Datensicherung, Festplatten und Reinigung, danach ein kurzer Bericht.', 'Ich behalte Datensicherung, Festplatten, Virenschutz und Zertifikate im Blick.', 'Windows, Programme, Router und Firewall halte ich aktuell.', 'Ich teste, ob sich Ihre Daten wirklich zurückholen lassen.', 'Bei Störungen kommen Vertragskunden zuerst dran.'])}</article></div>
<div class="schmal" style="margin-top:2rem"><p class="schmal__fuss"><strong>Größere Vorhaben zum Festpreis.</strong> Für ein neues Netzwerk, einen Umzug oder die Einführung von Microsoft 365 bekommen Sie ein schriftliches Festpreisangebot. Webseiten gibt es immer zum Festpreis.</p></div></section>
{sec('Datenschutz und Dokumentation', 'Auftragsverarbeitung und Dokumentation', infokarten([('Auftragsverarbeitungsvertrag', 'Wo ich mit personenbezogenen Daten in Berührung komme, schließen wir einen Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO. Sagen Sie Bescheid, bevor es losgeht.'), ('Dokumentation, die Ihnen gehört', 'Zu jedem größeren Auftrag schreibe ich auf, was wo steht, welche Zugänge es gibt und wohin gesichert wird. So wissen Sie auch ohne mich, was eingerichtet ist.')]) + FERN)}
{faq_aus(o, 'Was Unternehmen vorher wissen wollen')}
{aktion.replace('Termin vereinbaren', 'Bestandsaufnahme für Ihren Betrieb').replace('Schildern Sie kurz Ihr Anliegen. Ich nenne Ihnen einen Termin.', 'Ich sehe mir Ihre IT vor Ort an und schicke Ihnen einen schriftlichen Vorschlag. Kostenlos und unverbindlich.')}
'''
seite('geschaeftskunden', gk_main)

# ---------- Kontakt
o = open(os.path.join(R, 'kontakt-original.html'), encoding='utf-8').read()
gb = gebiet.replace('<section class="raum gebiet"', '<section id="anfahrtskarte" class="raum gebiet"')
anfrage_k = re.sub(r'<a class="knopf knopf--rand" href="/kontakt">.*?</a>', '', anfrage, flags=re.S)
k_main = anfrage_k.replace('<section class="raum anfrage" id="anfrage"', '<section class="raum anfrage seite-kopf" id="anfrage"').replace('<h2 id="anfrage-titel">', '<h1 id="anfrage-titel">').replace('Hemsbach und Umgebung</h2>', 'Hemsbach und Umgebung</h1>') + f'''
{sec('Für Unternehmen', 'Schreiben Sie kurz, worum es geht', '<div class="schmal schmal--mitte"><p>Nennen Sie, worum es geht, wie viele Arbeitsplätze es sind und wann es Ihnen gut passt. Termine lege ich außerhalb Ihrer Öffnungszeiten.</p><div class="knopfreihe">' + knopf('/geschaeftskunden', 'Mehr für Unternehmen', 'knopf--rand') + '</div></div>' + FERN)}
{gb}
{aktion}
'''
seite('kontakt', k_main)

# ---------- Über mich
o = open(os.path.join(R, 'ueber-mich-original.html'), encoding='utf-8').read()
blick = liste_haken(['Gelernter IT-Systemelektroniker, über 10 Jahre in der IT', 'Immer derselbe Ansprechpartner', 'Vor Ort und per Fernwartung', '69 € je Stunde für Privathaushalte inkl. MwSt, 89 € netto für Unternehmen', 'In Hemsbach ohne Anfahrt', 'Telefonisch Montag bis Sonntag, 8 bis 20 Uhr'])
um_main = f'''<section class="raum about portrait-kopf" aria-labelledby="sk-titel"><div class="portrait-kopf__text"><p class="auge" data-a="up" style="--d:200ms">Über mich</p><h1 id="sk-titel" data-a="up" style="--d:300ms">Tamer Kumaru</h1><p data-a="up" style="--d:350ms">Gelernter IT-Systemelektroniker, seit über 10 Jahren in der IT. Wenn Sie anrufen, sprechen Sie direkt mit mir, und ich bin es auch, der danach zu Ihnen kommt.</p><div class="knopfreihe" data-a="up" style="--d:400ms">{knopf(TELF, TEL)}{knopf('/kontakt', 'Alle Kontaktwege', 'knopf--rand')}</div></div>
<picture class="portrait-kopf__pic" data-a="up" style="--d:300ms"><source type="image/webp" srcset="/assets/img/portraet-frei-720.webp"><img class="portrait-kopf__bild" src="/assets/img/portraet-frei-720.png" width="720" height="1080" alt="Tamer Kumaru, IT-Systemelektroniker aus Hemsbach" fetchpriority="high" decoding="async"></picture></section>
<section class="raum haltung"><div data-a="right" style="--d:200ms"><p class="auge">Wer zu Ihnen kommt</p><h2>Ich komme zu Ihnen und höre erst zu.</h2><p>Ich komme zu Ihnen nach Hause oder ins Büro, auch abends und am Wochenende. Ich mache nur, was wir vorher besprochen haben, und suche in Ruhe die Ursache.</p></div>
<div class="formkarte" data-a="left" style="--d:200ms"><h3>Auf einen Blick</h3>{blick}</div></section>
{warum}
{gebiet.replace('Vor Ort in Hemsbach, Weinheim und im Rhein-Neckar-Kreis', 'Vor Ort in Hemsbach, Weinheim und im Rhein-Neckar-Kreis')}
{aktion}
'''
seite('ueber-mich', um_main)

# ---------- Ortsseiten
def ort(name):
    o = open(os.path.join(R, name + '-original.html'), encoding='utf-8').read()
    h1 = re.search(r'<h1>(.*?)</h1>', o, re.S).group(1)
    lede = re.search(r'<p class="lede">\s*(.*?)\s*</p>', o, re.S).group(1)
    teile = []
    for g in re.findall(r'<div class="lg__gruppe"[^>]*>(.*?)\n\s*</div>\s*(?=<div class="lg__gruppe"|</div>\s*</div>\s*</section>)', o, re.S):
        pass
    gruppen = re.split(r'<div class="lg__gruppe"', re.search(r'<div class="lg reveal">(.*?)</section>', o, re.S).group(1))[1:]
    for g in gruppen:
        h2 = re.search(r'<h2>(.*?)</h2>', g, re.S).group(1)
        kp = re.search(r'<div class="lg__kopf">(.*?)</div>', g, re.S)
        sub = re.search(r'<p>(.*?)</p>', kp.group(1), re.S) if kp else None
        items = re.findall(r'<li><h3>(.*?)</h3><p>(.*?)</p></li>', g, re.S)
        paras = [re.sub(r'\s+', ' ', p).strip() for p in re.findall(r'<p(?: style="[^"]*")?>(.*?)</p>', g.split('</ul>')[-1] if items else g.split('</div>', 1)[1], re.S)]
        paras = [p for p in paras if p and not (sub and p == re.sub(r'\s+', ' ', sub.group(1)).strip())]
        inner = ''
        if items: inner += infokarten([(re.sub(r'\s+', ' ', t).strip(), re.sub(r'\s+', ' ', p).strip()) for t, p in items])
        if paras: inner += '<div class="schmal">' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'
        teile.append((h2, re.sub(r'\s+', ' ', sub.group(1)).strip() if sub else '', inner))
    body = ''
    for i, (h2, sub, inner) in enumerate(teile):
        if sub: h2c = f'<h2 data-a="up">{h2}</h2><p class="mitte__text">{sub}</p>'
        else: h2c = f'<h2 data-a="up">{h2}</h2>'
        body += f'<section class="raum{" sand" if i % 2 else ""}"><div class="mitte">{h2c}</div>{inner}</section>\n'
    ortname = name.replace('it-service-', '').capitalize()
    abschluss = re.search(r'<h2>(Termin in [^<]*)</h2>', o).group(1)
    m = sk('Einsatzgebiet ' + ortname, h1, lede, knopf(TELF, TEL) + knopf('/kontakt', 'Anfrage schreiben', 'knopf--rand')) + '\n' + body + faq_aus(o) + '\n' + aktion.replace('Termin vereinbaren', abschluss).replace('Schildern Sie kurz Ihr Anliegen. Ich nenne Ihnen einen Termin.', 'Ich melde mich innerhalb einer Stunde zurück.')
    seite(name, m)
for n in ('it-service-weinheim', 'it-service-mannheim', 'it-service-heppenheim', 'it-service-viernheim'): ort(n)

# ---------- Impressum, Datenschutz, 404
def recht(name, auge):
    o = open(os.path.join(R, name + '-original.html'), encoding='utf-8').read()
    h1 = re.search(r'<h1>(.*?)</h1>', o, re.S).group(1)
    lede = re.search(r'<p class="lede">(.*?)</p>', o, re.S)
    prose = re.search(r'<div class="prose">(.*?)\n      </div>\n    </div>\n  </section>', o, re.S).group(1)
    prose = prose.replace('Space Grotesk</strong>,\n          <strong>Schibsted Grotesk</strong> und <strong>Inter</strong>, die alle', 'Lato</strong>, die')
    m = sk(auge, h1, lede.group(1).strip() if lede else '') + f'<section class="raum rechtstext"><div class="rechtstext__innen">{prose}</div></section>'
    seite(name, m)
recht('impressum', 'Rechtliches'); recht('datenschutz', 'Rechtliches')
m404 = sk('Fehler 404', 'Diese Seite gibt es nicht.', 'Wahrscheinlich ein alter Link oder ein Tippfehler in der Adresse. Hier geht es weiter:', knopf('/', 'Zur Startseite') + knopf('/geschaeftskunden', 'Für Unternehmen', 'knopf--rand') + knopf('/leistungen', 'Für Privatkunden', 'knopf--rand') + knopf(TELF, TEL, 'knopf--rand'))
seite('404', m404)

# ---------------------------------------------------------------- eine Unterseite je Leistung
ALLE = [(k, True) for k in KATS] + [(k, False) for k in KATS_U]
ZUSATZ_P = 'Vor Ort in Hemsbach, Weinheim und Umgebung oder per Fernwartung.'
ZUSATZ_U = 'Für Praxen, Kanzleien, Handwerk und Büros, auch außerhalb Ihrer Öffnungszeiten.'
def knoepfe(): return knopf(TELF, TEL) + knopf('/preise', 'Preise ansehen', 'knopf--rand')
def eyebrow(privat): return 'Privatkunden und Senioren' if privat else 'Unternehmen'
def zus(privat): return ZUSATZ_P if privat else ZUSATZ_U
def num(i): return f'{i + 1:02d}'
def bsp_sek(idx_priv=(), idx_betr=(), titel='Was typische Aufträge kosten'):
    rows = [PRIV[i] for i in idx_priv] + [BETR[i] for i in idx_betr]
    if not rows: return ''
    note = 'Das sind Erfahrungswerte. Am Telefon nenne ich Ihnen eine Spanne für Ihr Anliegen. Privat inkl. MwSt., Unternehmen netto.'
    return sec('Beispiele', titel, '<div class="schmal"><p class="mitte__text" style="margin-bottom:1.5rem">' + note + '</p>' + bsp(rows) + '<p class="schmal__fuss"><a href="/preise">Alle Preise und Beispiele</a></p></div>', '', 'sand')
def weiter(i):
    p, n = ALLE[(i - 1) % len(ALLE)][0], ALLE[(i + 1) % len(ALLE)][0]
    return f'<section class="raum lp-weiter"><a href="/{p[0]}"><span>Vorherige Leistung</span><strong>{p[1]}</strong></a><a href="/leistungen"><span>Übersicht</span><strong>Alle Leistungen</strong></a><a href="/{n[0]}"><span>Nächste Leistung</span><strong>{n[1]}</strong></a></section>'

def l_einrichtung(k, pr):
    id_, h, lead, img, alt, items = k
    ol = ''.join(f'<li data-a="up" style="--d:{j*60}ms"><span class="lp-nr">{num(j)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="raum lp-split"><div class="reihe"><div data-a="right" style="--d:200ms"><p class="auge">{eyebrow(pr)}</p><h1>{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knoepfe()}</div></div><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic(img, alt, '', False)}</div></div></section>
{sec('Was dazugehört', 'Alles, was neu ist', '<ol class="lp-nummern">' + ol + '</ol>')}
{bsp_sek((0, 1, 4, 5))}'''
def l_reparatur(k, pr):
    id_, h, lead, img, alt, items = k
    cs = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><span class="lp-nr">{num(j)}</span><h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="lp-vollbild" style="--foto:url(/assets/img/{img}-1600.webp)"><div class="lp-vollbild__innen"><p class="auge">{eyebrow(pr)}</p><h1>{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knopf(TELF, TEL, 'knopf--weiss')}</div></div></section>
<section class="raum lp-ueberlapp"><ul>{cs}</ul></section>
{sec('Ehrlich gesagt', 'Und wenn sich eine Reparatur nicht lohnt?', '<div class="schmal schmal--mitte"><p>Dann sage ich Ihnen, welcher Weg sich für Sie lohnt. Sie investieren nur die Zeit, die ich bis dahin gearbeitet habe.</p><p>Material wie Festplatte, Kabel oder WLAN-Verstärker besprechen wir vorher. Sie entscheiden, ob Sie es selbst besorgen.</p></div>', '', 'sand')}'''
def l_optimierung(k, pr):
    id_, h, lead, img, alt, items = k
    sp_ = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><span class="lp-gross">{j + 1}</span><h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="raum about lp-mitte"><div class="mitte"><p class="auge" data-a="up">{eyebrow(pr)}</p><h1 data-a="up" style="--d:100ms">{h}</h1><p class="mitte__text" data-a="up" style="--d:150ms">{lead} {zus(pr)}</p><div class="knopfreihe" style="justify-content:center" data-a="up" style="--d:200ms">{knoepfe()}</div></div>{pic(img, alt, ' class="breitbild"', False)}</section>
<section class="raum"><ol class="lp-spalten">{sp_}</ol></section>
{bsp_sek((2,))}'''
def l_daten(k, pr):
    id_, h, lead, img, alt, items = k
    rows = ''.join(f'<li data-a="up" style="--d:{j*90}ms">{ico(I["check"])}<h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="lp-dunkel"><div class="lp-dunkel__kopf"><div><p class="auge">{eyebrow(pr)}</p><h1>{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knopf(TELF, TEL, 'knopf--weiss')}</div></div><div class="lp-dunkel__rund" data-a="auf">{pic(img, alt, '', False)}</div></div><ul class="lp-dunkel__liste">{rows}</ul></section>
{bsp_sek((3,), (2,))}'''
def l_fernwartung(k, pr):
    id_, h, lead, img, alt, items = k
    zt = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="raum lp-split"><div class="reihe reihe--um"><div data-a="left" style="--d:200ms"><p class="auge">{eyebrow(pr)}</p><h1>{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knoepfe()}</div></div><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic(img, alt, '', False)}</div></div></section>
{sec('Drei Stufen', 'Von der kurzen Frage bis zur festen Betreuung', '<ol class="lp-zeit">' + zt + '</ol>')}
{foto}
{bsp_sek((6,), (6,))}'''
def l_beratung(k, pr):
    id_, h, lead, img, alt, items = k
    ac = ''.join(frage(t, d + f' <a href="{sl(id_, t)}">Mehr dazu</a>').replace('data-a="up" style="--d:200ms"', 'data-a="up" style="--d:%dms"' % (j*90)) for j, (t, d) in enumerate(items))
    ac = ac.replace('<details name="fragen"', '<details open name="fragen"', 1)
    return f'''<section class="raum lp-editorial"><div class="lp-editorial__text"><p class="auge" data-a="up">{eyebrow(pr)}</p><h1 data-a="up" style="--d:100ms">{h}</h1><p data-a="up" style="--d:150ms">{lead} {zus(pr)}</p><div class="knopfreihe" data-a="up">{knoepfe()}</div></div><div class="lp-editorial__bild" data-a="auf" style="--d:200ms">{pic(img, alt, '', False)}</div></section>
<section class="raum lp-akk"><div class="fragen__liste">{ac}</div><p class="schmal__fuss" style="text-align:center">Webseiten und größere Vorhaben gibt es zum Festpreis nach Angebot.</p></section>'''
def l_arbeitsplatz(k, pr):
    id_, h, lead, img, alt, items = k
    ic = ['monitor', 'printer', 'eye']
    cs = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><article class="karte">{kreis(ic[j % 3])}<h3>{t}</h3><p>{d}</p></article></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="foto lp-foto" style="--foto:url(/assets/img/{img}-1600.webp)" aria-labelledby="lp-titel"><div class="foto__karte"><p class="auge" style="color:#ffffffb3">{eyebrow(pr)}</p><h1 id="lp-titel">{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knopf(TELF, TEL, 'knopf--weiss')}</div></div></section>
<section class="raum"><ul class="karten">{cs}</ul></section>
{bsp_sek((), (0, 4, 1))}'''
def l_netzwerk(k, pr):
    id_, h, lead, img, alt, items = k
    dl = ''.join(f'<div data-a="up" style="--d:{j*90}ms"><dt>{t}</dt><dd>{d}</dd></div>' for j, (t, d) in enumerate(items))
    return f'''<section class="raum"><div class="lp-panel"><div class="lp-panel__text" data-a="right"><p class="auge">{eyebrow(pr)}</p><h1>{h}</h1><p>{lead}</p><p>{zus(pr)}</p><div class="knopfreihe">{knopf(TELF, TEL, 'knopf--weiss')}</div></div><div class="lp-panel__bild" data-a="auf">{pic(img, alt, '', False)}</div></div></section>
<section class="raum lp-defs"><div class="lp-defs__kopf"><p class="auge">Was ich einrichte</p><h2>Ruhig laufen statt ständig nachsehen</h2></div><dl>{dl}</dl></section>
{bsp_sek((), (3, 1))}'''
def l_sicherheit(k, pr):
    id_, h, lead, img, alt, items = k
    bl = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    return f'''<section class="raum lp-bogen"><div class="lp-bogen__text"><p class="auge" data-a="up">{eyebrow(pr)}</p><h1 data-a="up" style="--d:100ms">{h}</h1><p data-a="up" style="--d:150ms">{lead}</p><p data-a="up">{zus(pr)}</p><div class="knopfreihe" data-a="up">{knoepfe()}</div></div><div class="lp-bogen__bild" data-a="auf" style="--d:150ms">{pic(img, alt, '', False)}</div></section>
<section class="raum"><ul class="lp-balken">{bl}</ul></section>
{sec('Datenschutz und Dokumentation', 'Auftragsverarbeitung und Dokumentation', infokarten([('Auftragsverarbeitungsvertrag', 'Wo ich mit personenbezogenen Daten in Berührung komme, schließen wir einen Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO. Sagen Sie Bescheid, bevor es losgeht.'), ('Dokumentation, die Ihnen gehört', 'Zu jedem größeren Auftrag schreibe ich auf, was wo steht, welche Zugänge es gibt und wohin gesichert wird. So wissen Sie auch ohne mich, was eingerichtet ist.')]), '', 'sand')}
{bsp_sek((), (2, 5))}'''
def l_betreuung(k, pr):
    id_, h, lead, img, alt, items = k
    st = ''.join(f'<li data-a="up" style="--d:{j*90}ms"><span class="lp-nr">{j + 1}</span><h3>{t}</h3><p>{d}</p></li>' for j, (t, d) in enumerate(items))
    wv = preiskarte('Wartungsvertrag', 'ab 350 €', ' netto im Monat', 'Zzgl. 19 % USt. Drei Stunden sind inklusive. Was über die drei Stunden hinausgeht, berechne ich mit 89 € netto pro Stunde. Der Vertrag ist monatlich kündbar.', [('Wartungstermin', 'einmal im Quartal'), ('Bei Störungen', 'Vertragskunden zuerst'), ('Kündigung', 'monatlich')])
    return f'''<section class="raum about lp-mitte"><div class="mitte"><p class="auge" data-a="up">{eyebrow(pr)}</p><h1 data-a="up" style="--d:100ms">{h}</h1><p class="mitte__text" data-a="up" style="--d:150ms">{lead} {zus(pr)}</p><div class="knopfreihe" style="justify-content:center">{knoepfe()}</div></div>{pic(img, alt, ' class="breitbild"', False)}</section>
<section class="raum"><ol class="lp-stufen">{st}</ol></section>
<section class="raum sand" id="wartungsvertrag"><div class="preiskarten" style="grid-template-columns:minmax(0,34rem)">{wv}</div></section>
{bsp_sek((), (6,))}'''
LAYOUT = {'einrichtung-und-installation': l_einrichtung, 'reparatur-und-hardware': l_reparatur, 'optimierung-und-pflege': l_optimierung, 'daten-und-sicherheit': l_daten, 'fernwartung-und-betreuung': l_fernwartung, 'beratung-und-webseiten': l_beratung, 'arbeitsplatz': l_arbeitsplatz, 'netzwerk-und-cloud': l_netzwerk, 'sicherheit-und-recht': l_sicherheit, 'betreuung': l_betreuung}
_o, _hd = orig_head('leistungen')
for i, (k, pr) in enumerate(ALLE):
    id_, h, lead = k[0], k[1], k[2]
    desc = f'{h}: {lead} {zus(pr)}'
    url = f'https://ihreitrn.de/{id_}'
    hd = re.sub(r'<title>.*?</title>', f'<title>{h} | Ihre IT Rhein-Neckar</title>', _hd, flags=re.S)
    hd = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc.replace('"', '&quot;'), hd)
    hd = hd.replace('https://ihreitrn.de/leistungen', url)
    hd = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + h + ' | Ihre IT Rhein-Neckar', hd)
    hd = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc.replace('"', '&quot;'), hd)
    hd = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', hd, flags=re.S)
    main = LAYOUT[id_](k, pr) + '\n' + weiter(i) + '\n' + aktion
    for t_, d_ in k[5]:
        main = main.replace(f'<h3>{t_}</h3>', f'<h3><a href="{sl(id_, t_)}">{t_}</a></h3>').replace(f'<dt>{t_}</dt>', f'<dt><a href="{sl(id_, t_)}">{t_}</a></dt>')
    out = f'''<!DOCTYPE html>
<html lang="de">
<head>{hd}</head>
<body>
{kopf}
<main id="inhalt">
{main}
</main>
{fuss}
</body>
</html>
'''
    open(os.path.join(R, id_ + '.html'), 'w', encoding='utf-8').write(out)
    print(id_ + '.html', len(out))

# ---------------------------------------------------------------- eine Unterseite je Einzelleistung
import importlib.util as _iu
_sp = _iu.spec_from_file_location('leistungstexte', os.path.join(R, 'server', 'leistungstexte.py')); _lt = _iu.module_from_spec(_sp); _sp.loader.exec_module(_lt)
TEXTE = _lt.T
STEPS4 = [('Anrufen', 'Zwei Sätze genügen.'), ('Ansehen', 'Ich nenne Ursache und Plan.'), ('Erledigen', 'Vor Ort oder per Fernwartung.'), ('Erklären', 'Danach können Sie es allein.')]
PMAP = {('einrichtung-und-installation', 'Computer und Laptop einrichten'): ('p', 0), ('einrichtung-und-installation', 'Drucker installieren'): ('p', 1),
 ('einrichtung-und-installation', 'Tablet und Smartphone einrichten'): ('p', 4), ('einrichtung-und-installation', 'MagentaTV, Vodafone TV und Fernsehbox'): ('p', 5),
 ('optimierung-und-pflege', 'WLAN und Internet'): ('p', 2), ('daten-und-sicherheit', 'Virenentfernung'): ('p', 3), ('fernwartung-und-betreuung', 'Schnelle Hilfe ohne Termin'): ('p', 6),
 ('arbeitsplatz', 'Arbeitsplätze einrichten'): ('b', 0), ('arbeitsplatz', 'Drucker und Multifunktionsgeräte'): ('b', 4), ('netzwerk-und-cloud', 'Netzwerk und WLAN'): ('b', 3),
 ('netzwerk-und-cloud', 'Microsoft 365 und E-Mail'): ('b', 1), ('sicherheit-und-recht', 'Datensicherung und NAS'): ('b', 2), ('sicherheit-und-recht', 'IT-Sicherheit'): ('b', 5)}
def s_preis(g, t, pr):
    z = PMAP.get((g, t))
    satz = ('Privathaushalte zahlen 69 € pro Stunde inkl. MwSt, danach 17,25 € je Viertelstunde.' if pr else 'Unternehmen zahlen 89 € netto pro Stunde, danach 22,25 € netto je Viertelstunde. Die Bestandsaufnahme vor Ort ist kostenlos.')
    if g == 'betreuung' and not pr: satz += ' Feste Betreuung gibt es als Wartungsvertrag ab 350 € netto im Monat, monatlich kündbar.'
    if z: rows = bsp([(PRIV if z[0] == 'p' else BETR)[z[1]]]); kopf_ = 'Ein typischer Auftrag'
    else: rows = ''; kopf_ = 'Abrechnung'
    inner = '<div class="schmal">' + (rows if rows else '') + f'<p class="schmal__fuss">{satz} Anfahrt und weitere Beispiele stehen auf der <a href="/preise">Preisseite</a>.</p></div>'
    return sec('Preis', kopf_, inner, '', 'sand')
def s_schritte(v, g):
    if v == 0: return sec('So läuft es ab', 'Vom Anruf bis zum Ergebnis', '<ol class="schritte4">' + ''.join(f'<li data-a="up" style="--d:{j*80}ms"><span class="schritte3__nr">{j+1}</span><h3>{a}</h3><p>{b}</p></li>' for j, (a, b) in enumerate(STEPS4)) + '</ol>')
    if v == 1: return sec('So läuft es ab', 'Vom Anruf bis zum Ergebnis', '<ol class="lp-zeit">' + ''.join(f'<li data-a="up" style="--d:{j*80}ms"><h3>{a}</h3><p>{b}</p></li>' for j, (a, b) in enumerate(STEPS4)) + '</ol>')
    if v == 2: return sec('So läuft es ab', 'Vom Anruf bis zum Ergebnis', '<ol class="lp-spalten lp-spalten--4">' + ''.join(f'<li data-a="up" style="--d:{j*80}ms"><span class="lp-gross">{j+1}</span><h3>{a}</h3><p>{b}</p></li>' for j, (a, b) in enumerate(STEPS4)) + '</ol>')
    return '<section class="raum"><ul class="lp-balken">' + ''.join(f'<li data-a="up" style="--d:{j*80}ms"><h3>{a}</h3><p>{b}</p></li>' for j, (a, b) in enumerate(STEPS4)) + '</ul></section>'
def s_geschwister(g, t, gk):
    sib = [(a, b) for a, b in gk[5] if a != t]
    cards = ''.join(f'<li data-a="up" style="--d:{j*80}ms"><a href="{sl(g, a)}"><strong>{a}</strong><span>{b}</span></a></li>' for j, (a, b) in enumerate(sib))
    return sec('Aus derselben Gruppe', gk[1], f'<ul class="lp-geschw">{cards}<li><a href="/{g}"><strong>Alle Leistungen in {gk[1]}</strong><span>Zur Gruppenseite</span></a></li></ul>')
def s_detail(t, d, gk, pr, sg):
    intro = f'''<section class="raum"><div class="schmal"><p class="auge" data-a="up">Worum es geht</p><h2 data-a="up" style="--d:100ms">{gk[2]}</h2><p data-a="up" style="--d:150ms">Ich komme zu Ihnen {'nach Hause oder in den Betrieb' if pr else 'in den Betrieb'}. Kleinere Dinge gehen auch per Fernwartung. Sie stimmen vorher zu und sehen alles mit.</p></div></section>'''
    x = TEXTE.get(sg)
    if not x: return intro
    intro = ''
    li = ''.join(f'<li>{e}</li>' for e in x['a'])
    ol = ''.join(f'<li><span class="lp-nr">{j + 1}</span><span>{e}</span></li>' for j, e in enumerate(x['m']))
    bereit = ''
    if x.get('b'): bereit = '<div class="formkarte lp-bereit" data-a="up"><h3>Das legen Sie bereit</h3>' + liste_haken(x['b']) + '</div>'
    return intro + f'''<section class="raum sand lp-text"><div class="lp-text__raster"><div data-a="up"><p class="auge">Typische Situationen</p><ul class="lp-liste">{li}</ul></div><div data-a="up" style="--d:100ms"><p class="auge">Was ich mache</p><ol class="lp-machen">{ol}</ol></div></div><div class="lp-text__fuss"><div data-a="up"><p class="auge">Ergebnis</p><p class="lp-danach">{x['d']}</p></div>{bereit}</div></section>'''
def s_faq(sg):
    x = TEXTE.get(sg)
    if not x: return FAQ_E
    return fragen.split('<div class="fragen__liste">')[0] + '<div class="fragen__liste">\n' + '\n'.join(frage(q, a) for q, a in x['f']) + '</div></section>'
BB = ' class="breitbild"'
BB = ' class="breitbild"'
def s_hero(v, t, d, gk, pr):
    img, alt = gk[3], gk[4]
    eb = f'<a href="/{gk[0]}">{gk[1]}</a>'
    txt = f'<p>{d}</p><p>{zus(pr)}</p>'
    if v == 0: return f'<section class="raum lp-split"><div class="reihe"><div data-a="right" style="--d:200ms"><p class="auge">{eb}</p><h1>{t}</h1>{txt}<div class="knopfreihe">{knoepfe()}</div></div><div class="reihe__bild" data-a="auf" style="--d:100ms">{pic(img, alt, "", False)}</div></div></section>'
    if v == 1: return f'<section class="lp-dunkel lp-dunkel--schlicht"><div data-a="up"><p class="auge">{eb}</p><h1>{t}</h1>{txt}<div class="knopfreihe">{knopf(TELF, TEL, "knopf--weiss")}</div></div></section>'
    if v == 2: return f'<section class="raum about lp-mitte"><div class="mitte"><p class="auge" data-a="up">{eb}</p><h1 data-a="up" style="--d:100ms">{t}</h1><p class="mitte__text" data-a="up">{d} {zus(pr)}</p><div class="knopfreihe" style="justify-content:center">{knoepfe()}</div></div>{pic(img, alt, BB, False)}</section>'
    if v == 3: return f'<section class="raum lp-editorial"><div class="lp-editorial__text"><p class="auge" data-a="up">{eb}</p><h1 data-a="up" style="--d:100ms">{t}</h1>{txt}<div class="knopfreihe">{knoepfe()}</div></div><div class="lp-editorial__bild" data-a="auf">{pic(img, alt, "", False)}</div></section>'
    if v == 4: return f'<section class="foto lp-foto" style="--foto:url(/assets/img/{img}-1600.webp)" aria-labelledby="lp-titel"><div class="foto__karte"><p class="auge" style="color:#ffffffb3">{eb}</p><h1 id="lp-titel">{t}</h1>{txt}<div class="knopfreihe">{knopf(TELF, TEL, "knopf--weiss")}</div></div></section>'
    return f'<section class="raum lp-bogen"><div class="lp-bogen__text"><p class="auge" data-a="up">{eb}</p><h1 data-a="up" style="--d:100ms">{t}</h1>{txt}<div class="knopfreihe">{knoepfe()}</div></div><div class="lp-bogen__bild" data-a="auf">{pic(img, alt, "", False)}</div></section>'
FAQ_E = fragen
for n_, (g, t, d, gk) in enumerate(_alle_items):
    pr = g in _privat_ids
    sg = SLUGS[(g, t)]
    v = n_ % 6; sv = (n_ // 2 + n_) % 4
    desc = f'{t}: {d} {zus(pr)}'
    hd = re.sub(r'<title>.*?</title>', f'<title>{t} | Ihre IT Rhein-Neckar</title>', _hd, flags=re.S)
    hd = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc.replace('"', '&quot;'), hd)
    hd = hd.replace('https://ihreitrn.de/leistungen', f'https://ihreitrn.de/{sg}')
    hd = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t + ' | Ihre IT Rhein-Neckar', hd)
    hd = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc.replace('"', '&quot;'), hd)
    hd = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', hd, flags=re.S)
    main = '\n'.join([s_hero(v, t, d, gk, pr), s_detail(t, d, gk, pr, sg), s_schritte(sv, g), s_preis(g, t, pr), s_geschwister(g, t, gk), s_faq(sg), aktion])
    out = f'''<!DOCTYPE html>
<html lang="de">
<head>{hd}</head>
<body>
{kopf}
<main id="inhalt">
{main}
</main>
{fuss}
</body>
</html>
'''
    open(os.path.join(R, sg + '.html'), 'w', encoding='utf-8').write(out)
print(len(_alle_items), 'Einzelseiten')

# Links auf die Leistungsgruppen zeigen jetzt auf die eigenen Unterseiten
IDS = [k[0] for k, _ in ALLE]
import glob
for f in glob.glob(os.path.join(R, '*.html')):
    if f.endswith('-original.html'): continue
    t = open(f, encoding='utf-8').read(); t2 = t
    for x in IDS:
        t2 = t2.replace(f'href="/leistungen#{x}"', f'href="/{x}"').replace(f'href="/geschaeftskunden#{x}"', f'href="/{x}"')
    # Tamer 15.12.2026: er verkauft Geräte, die alten Sätze aus dem Bestand stimmen nicht
    t2 = t2.replace('Ich verkaufe keine Hardware und verdiene an keiner Empfehlung mit. Ich schlage vor, was zu Ihrer Arbeit passt.', 'Ich schlage vor, was zu Ihrer Arbeit passt, und besorge es für Sie.')
    if t2 != t: open(f, 'w', encoding='utf-8').write(t2)
