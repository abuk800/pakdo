#!/usr/bin/env python3
"""Baut entwurf/a.html, b.html, c.html aus einer gemeinsamen Copy (Quelle: PDF Branchen-Deep-Dive, Abschnitt 5)."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "entwurf"
PH = lambda t: f'<span class="ph">[{t} folgt]</span>'
IMG = "https://pakdo.eu/wp-content/uploads/2026/12/"
LOGO, REGAL, HALLE = "assets/logo.webp", "assets/regalgang.webp", "assets/palettenhalle.webp"

DIR = {
 "a": dict(name="A · Der Weg des Pakets", fonts="Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400;500;600",
           h1=["Fulfillment für Onlineshops, das sich anfühlt wie dein eigenes Lager."], h1b=None),
 "b": dict(name="B · Lagerplatz Erdbeere", fonts="Familjen+Grotesk:wght@500;600;700&family=DM+Sans:wght@400;500;600",
           h1=["Lieber richtig als nur schnell."], h1b="Bei uns bekommst du beides."),
 "c": dict(name="C · Redaktionelle Boutique", fonts="Big+Shoulders+Display:wght@700;800;900&family=Hanken+Grotesk:wght@400;500;600",
           h1=["Das richtige Paket."], h1b="Beim ersten Mal."),
}

def label(txt, tier="Straße", color="blau"):
    return f'<p class="lbl"><i class="dot {color}"></i><span>{txt}</span></p>'

def page(k):
    d = DIR[k]
    h1b = f'<span class="h1b">{d["h1b"]}</span>' if d["h1b"] else ""
    h1 = " ".join(d["h1"])
    eyebrow = "Fulfillment für Onlineshops · Reutlingen"
    kwline = "" if k=="a" else '<span class="kw">Fulfillment für Onlineshops</span>'
    cards = f'''
    <aside class="cards" aria-label="Belege">
      <div class="card c1"><small>Pakaneo-Etikett</small><b>Berliner Straße · Elefant · Blau · Erdbeere</b></div>
      <div class="card c2"><small>Bis 14 Uhr bei uns</small><b>heute raus</b></div>
      <div class="card c3"><small>Heute versendet</small><b>{PH("Zahl")}</b></div>
    </aside>'''
    steps = [("01","Wareneingangsprüfung","Wir zählen, prüfen und dokumentieren jede Lieferung, bevor sie ins Regal kommt."),
             ("02","Lagerung","Du zahlst nur das Volumen, das deine Ware wirklich belegt."),
             ("03","Pick &amp; Pack","Gescannt, kontrolliert, in deiner Verpackung, mit deinen Beilagen."),
             ("04","Versand","Bestellung bis 14 Uhr bei uns, Paket heute raus. Mit DHL, DPD oder UPS."),
             ("05","Retouren","Geprüft, bewertet, wieder eingelagert. Du siehst den Status live.")]
    if k=="a":
        stn = "".join(f'<li class="st" data-i="{i}"><span class="n">{n}</span><h3>{t}</h3><p>{p}</p></li>' for i,(n,t,p) in enumerate(steps))
        weg = f'''<div class="wegwrap"><div class="stick" aria-hidden="true"><div class="box" id="box"><span>pakdo</span><em id="boxlbl">Wareneingang</em></div><div class="rail"></div></div><ol class="steps">{stn}</ol></div>'''
    else:
        stn = "".join(f'<li class="tile"><span class="n">{n}</span><h3>{t}</h3><p>{p}</p></li>' for n,t,p in steps)
        weg = f'<ol class="tiles">{stn}</ol>'
    tiers = [("Start","bis 500 Sendungen im Monat","Für Shops, die aus dem Wohnzimmer rauswachsen.",False),
             ("Wachstum","501 bis 5.000 Sendungen","Für Marken, bei denen jede Woche mehr rausgeht.",True),
             ("Große Versandmengen","über 5.000 Sendungen","Für Marken mit Zug.",False)]
    tier_html = "".join(f'''<article class="tier{" hot" if h else ""}" data-tier="{t}">{'<span class="tag">Arbeitstitel: beliebt '+PH("Label nach Freigabe")+'</span>' if h else ''}<h3>{t}</h3><p class="vol">{v}</p><p>{p}</p><p class="price">Preis: {PH("ab-Wert")} oder nach deinem Auftragsprofil</p><button class="btn ghost pick" data-tier="{t}">Dieses Paket anfragen</button></article>''' for t,v,p,h in tiers)
    bausteine = ["Lagerung","Wareneingang und Einlagerung","Kommissionierung und Verpackung","Versand","Retourenbearbeitung"]
    ico = ["▦","↓","▣","→","↺"]
    bst = "".join(f'<li><span class="ic" aria-hidden="true">{i}</span>{b}</li>' for i,b in zip(ico,bausteine))
    zus = ["denkt unternehmerisch mit","handelt in deinem Interesse","spricht Probleme an, bevor sie Schaden anrichten","wächst mit dir","ist erreichbar, wenn es darauf ankommt","übernimmt Verantwortung, auch wenn es schwierig wird"]
    zus_html = "".join(f"<li>{z}</li>" for z in zus)
    cmp_rows = [("Ansprechpartner","Ticketsystem","ein fester Mensch, der deine Abläufe kennt"),("Lager","Zahlencodes","Pakaneo, jede Bewegung gescannt"),
                ("Priorität","Hauptsache schnell","erst richtig, dann schnell"),("Kosten","Paketpreis, Rest im Kleingedruckten","du siehst, was jede Bestellung kostet"),
                ("Probleme","erfährst du von deinen Kunden","sprechen wir an, bevor sie entstehen")]
    cmp_html = "".join(f"<tr><th scope='row'>{a}</th><td>{b}</td><td>{c}</td></tr>" for a,b,c in cmp_rows)
    branchen = ["Mode","Beauty &amp; Kosmetik","Supplements","Merch &amp; Werbeartikel","Tiernahrung","Spielwaren"]
    br_html = "".join(f'<details><summary>{b}</summary><div><figure class="ph-img">Foto {PH("Branchenfoto")}</figure><p>Was Pakdo für {b} regelt: {PH("Text auf Basis der bestehenden Branchenseite")}</p><a class="btn" href="#anfrage">Angebot anfragen</a> <a class="lnk" href="https://pakdo.eu/" rel="noopener">Branchenseite auf pakdo.eu</a></div></details>' for b in branchen)
    systems = ["Shopify","WooCommerce","Shopware","JTL","Billbee","plentymarkets","Xentral","Magento","Amazon","eBay","TikTok Shop"]
    sys_html = "".join(f"<li>{s}</li>" for s in systems)
    faqs = [("Ab wie vielen Sendungen lohnt sich Pakdo?","Pakdo bietet Stufen ab bis 500 Sendungen im Monat, über 501 bis 5.000, bis über 5.000. Einen Mindestwert nennen wir hier nicht: "+PH("Antwort")),
            ("Gibt es eine Mindestlaufzeit?",PH("Antwort")),
            ("Wie niedrig ist eure Fehlerquote wirklich?","Praktisch null, weil im Lager nichts über Zahlencodes läuft und jede Bewegung gescannt wird. "+PH("Messwert")),
            ("Versendet ihr in meinem Namen und mit meiner Verpackung?","Ja. Versand im Namen des Händlers, in deiner Verpackung, mit deinen Beilagen, auch White-Label."),
            ("Was passiert mit Retouren?","Geprüft, bewertet, wieder eingelagert. Du siehst den Status live."),
            ("Wie läuft der Wechsel von meinem jetzigen Dienstleister?","In vier Schritten: Artikeldaten, Testauftrag, Einlagerung, Bestellungen übernehmen. Dauer je Schritt "+PH("Zeit")),
            ("Was kostet mich das?","Abgerechnet wird nach belegtem Volumen in fünf Kostenbausteinen. Preise gibt es nach Auftragsprofil. "+PH("ab-Wert, falls freigegeben"))]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)
    cta = lambda extra="": f'<div class="ctarow"><a class="btn" href="#anfrage">Angebot anfragen</a>{extra}</div>'
    micro = f'<p class="micro">Unverbindlich · persönliche Antwort von {PH("Name")} · innerhalb von {PH("Zeit")}</p>'
    return f'''<!DOCTYPE html>
<html lang="de" class="dir-{k}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Entwurf {d["name"]} – Pakdo Fulfillment für Onlineshops</title>
<meta name="claude:search" content="Entwurf einer Startseite für Pakdo, ein Fulfillment-Unternehmen für Onlineshops aus Reutlingen. Einseitige Landingpage mit Hero, Pakaneo-Lagerprinzip, Kosten-Paketen, Paket-Finder und zweistufigem Anfrageformular. Richtung {d["name"]}.">
<meta name="description" content="Pakdo: Fulfillment für Onlineshops aus Reutlingen. Wir lagern, packen und versenden in deinem Namen. Fester Ansprechpartner, Kosten, die du verstehst.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={d["fonts"]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/base.css"><link rel="stylesheet" href="assets/{k}.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Pakdo GmbH","url":"https://pakdo.eu/","foundingDate":"2017","email":"kontakt@pakdo.eu","telephone":"+49 7121 31 786 20","address":{{"@type":"PostalAddress","addressLocality":"Reutlingen","postalCode":"72770","addressCountry":"DE"}}}}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{",".join('{"@type":"Question","name":"'+q+'","acceptedAnswer":{"@type":"Answer","text":"'+__import__("re").sub("<[^>]+>","",a).replace('"',"'")+'"}}' for q,a in faqs)}]}}</script>
</head><body>
<a class="skip" href="#anfrage">Zum Formular</a>
<header class="hdr"><a class="brand" href="#top" aria-label="Pakdo Fulfillment"><img src="{LOGO}" alt="Pakdo Fulfillment" height="36"></a>
<nav aria-label="Hauptnavigation"><a href="#pakaneo">Pakaneo</a><a href="#weg">Ablauf</a><a href="#kosten">Kosten</a><a href="#partner">Team</a><a href="#start">Start</a></nav>
<a class="btn sm" href="#anfrage">Angebot anfragen</a></header>
<main id="top">
<section class="hero"><div class="wrap">
 {label(eyebrow)}
 <h1>{kwline}{h1}{h1b}</h1>
 <p class="sub">Wir lagern, packen und versenden in deinem Namen. Mit einer Fehlerquote von praktisch null, einem festen Ansprechpartner statt Ticketsystem und Kosten, die du bis zur einzelnen Bestellung verstehst.</p>
 <div class="ctarow"><a class="btn" href="#anfrage">Angebot anfragen</a><a class="btn ghost" href="#start">Lager live ansehen</a></div>{micro}
 {cards}
</div></section>

<section class="proof" aria-label="Fakten"><div class="wrap"><p class="facts"><b>Seit 2017 in Reutlingen</b><b>20+ Jahre E-Commerce-Logistik</b><b>60+ Marken betreut</b><b>DHL · DPD · UPS</b></p>
<p class="marq-h">Marken, die uns ihre Ware anvertrauen</p><div class="marquee" aria-hidden="true"><div>{"".join(f'<span class="logo-ph">Logo {PH("Kundenlogo")}</span>' for _ in range(8))}</div></div></div></section>

<section class="problem sec"><div class="wrap">{label("Nach dem Kauf")}
 <h2>Deine Kampagne endet nicht beim Checkout. Sie endet beim Auspacken.</h2>
 <p class="lead">Du bezahlst Content, Creator und Ads, damit jemand kauft. Ob er wiederkommt, entscheidet sich im Lager: richtiger Artikel, sauber verpackt, pünktlich raus. Ein Fehler dort kostet eine Retoure, eine enttäuschte Kundin und oft eine Bewertung, die bleibt.</p>
 <blockquote>„TikTok verkauft. Fulfillment liefert.“<cite>Alexandros Theodosiadis, Geschäftsführer</cite></blockquote>{cta()}</div></section>

<section class="pakaneo sec" id="pakaneo"><div class="wrap">{label("Pakaneo · unser Lagerprinzip","Straße","gruen")}
 <h2>Gang 14, Regal C3, Platz 4589? Bei uns heißt das Erdbeere.</h2>
 <p class="lead">Zahlenkolonnen produzieren Fehler. Deshalb haben wir unser eigenes Lagersystem gebaut: Jeder Platz hat eine Straße, ein Tier, eine Farbe und ein Symbol. Unser Team findet jeden Artikel sofort, und jede Bewegung wird gescannt, vom Wareneingang bis zum fertigen Paket.</p>
 <div class="morph" id="morph"><div class="code" aria-hidden="true">Gang 14 · Regal C3 · Platz 4589</div>
  <div class="tag-label" role="img" aria-label="Beispiel-Etikett: Berliner Straße, Bereich Elefant, Blaue Ebene, Lagerplatz Erdbeere"><span><i>Straße</i>Berliner Straße</span><span><i>Tier</i>Elefant</span><span><i>Farbe</i><u class="dot blau"></u>Blaue Ebene</span><span><i>Symbol</i><u class="straw">●</u>Erdbeere</span></div></div>
 <p class="proofline">Ergebnis: praktisch null Kommissionierfehler. {PH("Messwert")} · Patent: {PH("Nummer, nur mit Nummer als patentiert nennen")}</p>
 <figure class="photo"><img loading="lazy" src="{REGAL}" alt="Regalgang im Pakdo-Lager"><figcaption>Regalgang bei Pakdo (Foto von pakdo.eu, später durch aktuelle Pakdo-Fotos ersetzen)</figcaption></figure></div></section>

<section class="weg sec" id="weg"><div class="wrap">
 <h2>Vom Wareneingang bis zur Haustür deiner Kundin. In deinem Namen.</h2>{weg}
 <p class="extra">Zusätzlich: Sets und Beilagen, Co-Packing, White-Label, B2B-Händlerpakete.</p>{cta()}</div></section>

<section class="vergleich sec"><div class="wrap"><h2>Massenabfertigung oder Boutique? Den Unterschied liest du später in deinen Bewertungen.</h2>
 <table><thead><tr><th></th><th>Massenabfertigung</th><th>Pakdo</th></tr></thead><tbody>{cmp_html}</tbody></table></div></section>

<section class="kosten sec" id="kosten"><div class="wrap">{label("Fulfillment-Kosten verstehen","Straße","gruen")}
 <h2>„Unser Fulfillment ist zu teuer.“ Meistens stimmt das nicht. Meistens fehlt der Durchblick.</h2>
 <p class="lead">Wir zeigen dir, welche Bestellung Geld verdient, welches Produkt die Marge frisst und welche Retoure teuer wird. Abgerechnet wird in fünf klaren Bausteinen, nach belegtem Volumen statt nach Stellplatzpauschale.</p>
 <ul class="bausteine">{bst}</ul>
 <div class="tiers">{tier_html}</div>
 <div class="finder"><h3>Paket-Finder</h3><div class="fgrid"><label>Sendungen pro Monat<input type="number" min="0" inputmode="numeric" id="f-ship" placeholder="z. B. 800"></label><label>Artikel pro Bestellung<input type="number" min="1" inputmode="numeric" id="f-items" placeholder="z. B. 2"></label><label>Retourenquote in %<input type="number" min="0" max="100" inputmode="numeric" id="f-ret" placeholder="z. B. 12"></label></div><p class="fres" id="fres" aria-live="polite">Gib die Sendungen pro Monat ein, wir schlagen eine Stufe vor und übernehmen sie ins Formular. Keine Preise, keine Schätzungen.</p></div>
 {cta()}</div></section>

<section class="partner sec" id="partner"><div class="wrap"><h2>Bei uns arbeiten Menschen. Keine Roboter. Und einer davon ist deiner.</h2>
 <div class="pgrid"><div><blockquote>„Ein guter Fulfillment-Dienstleister ist für mich nicht derjenige mit der größten Lagerhalle oder der modernsten Technik.“<cite>Alexandros Theodosiadis, Gründer und Geschäftsführer</cite></blockquote>
 <ul class="checks">{zus_html}</ul></div>
 <div class="person"><figure class="ph-img portrait">Foto {PH("Ansprechpartner-Foto")}</figure><p><b>{PH("Name")}</b><br>Dein fester Ansprechpartner · Durchwahl {PH("Nummer")}</p><p>Kundenstimmen: {PH("Name, Marke, Ergebnis")}</p></div></div>
 <figure class="photo"><img loading="lazy" src="{HALLE}" alt="Palettenhalle bei Pakdo"><figcaption>Halle bei Pakdo (Foto von pakdo.eu). Hallen-Dashboard-Foto: {PH("Foto")}</figcaption></figure></div></section>

<section class="start sec" id="start"><div class="wrap"><h2>In vier Schritten von deinem Lager in unseres. Ohne dass ein Paket liegen bleibt.</h2>
 <ol class="four"><li><b>Artikeldaten</b><span>Dauer {PH("Zeit")}</span></li><li><b>Testauftrag</b><span>Erst wenn der Testauftrag sitzt, übernehmen wir deine echten Bestellungen. · {PH("Zeit")}</span></li><li><b>Einlagerung</b><span>Dauer {PH("Zeit")}</span></li><li><b>Bestellungen übernehmen</b><span>Dauer {PH("Zeit")}</span></li></ol>
 <div class="second"><p>Noch nicht sicher? Schau dir in einem Video-Termin an, wo deine Ware liegen wird.</p><a class="btn ghost" href="https://calendly.com/" rel="noopener" id="rundgang">Live-Rundgang buchen</a><small>Buchungslink {PH("Calendly-Link")}</small></div>{cta()}</div></section>

<section class="kanaele sec"><div class="wrap"><h2>Dein Shop schickt die Bestellung. Wir kümmern uns um den Rest.</h2>
 <ul class="systems">{sys_html}</ul><p><a class="lnk" href="https://pakdo.eu/schnittstellen">Alle Schnittstellen</a></p>
 <div class="tiktok"><h3>TikTok Shop</h3><p>Ein virales Video bringt dir über Nacht Hunderte Bestellungen. Wir sorgen dafür, dass dein Lager mitkommt.</p></div>
 <div class="branchen">{br_html}</div></div></section>

<section class="faq sec"><div class="wrap"><h2>Fragen, bevor du anfragst</h2>{faq_html}</div></section>

<section class="closing sec" id="anfrage"><div class="wrap cgrid"><div><h2>Wir kümmern uns um dein Fulfillment. Du kümmerst dich um dein Wachstum.</h2>
 <figure class="ph-img portrait sm">Foto {PH("Ansprechpartner")}</figure>
 <p><a href="tel:+4971213178620" class="tel">07121 31 786 20</a><br><a href="mailto:kontakt@pakdo.eu">kontakt@pakdo.eu</a></p>
 <p class="micro">Antwort innerhalb von {PH("Zeit")}</p></div>
 <form id="form" novalidate aria-labelledby="fh"><h3 id="fh">Angebot anfragen</h3><p class="prog" id="prog" aria-live="polite">Schritt 1 von 2</p>
  <div class="step" data-step="1"><fieldset><legend>Sendungen pro Monat</legend><div class="chips" data-name="ship"><button type="button" class="chip" data-v="Start">bis 500</button><button type="button" class="chip" data-v="Wachstum">501 bis 5.000</button><button type="button" class="chip" data-v="Große Versandmengen">über 5.000</button><button type="button" class="chip" data-v="Weiß ich noch nicht">weiß ich noch nicht</button></div></fieldset>
  <fieldset><legend>Shopsystem</legend><div class="chips" data-name="sys">{"".join(f'<button type="button" class="chip" data-v="{s}">{s}</button>' for s in ["Shopify","WooCommerce","Shopware","JTL","Billbee","plentymarkets","Xentral","Magento","Amazon","eBay","TikTok Shop","Anderes"])}</div></fieldset>
  <p class="err" id="e1" role="alert" hidden>Bitte wähle Sendungen pro Monat und dein Shopsystem.</p><button type="button" class="btn" id="next">Weiter</button></div>
  <div class="step" data-step="2" hidden><label>Name<input name="name" autocomplete="name" required></label><label>E-Mail<input name="email" type="email" autocomplete="email" required></label><label>Telefon (optional)<input name="tel" type="tel" autocomplete="tel"></label><label>Shop-URL<input name="url" inputmode="url" autocomplete="url" placeholder="https://"></label>
  <p class="err" id="e2" role="alert" hidden>Bitte gib deinen Namen und eine gültige E-Mail an.</p><div class="ctarow"><button type="button" class="btn ghost" id="back">Zurück</button><button type="submit" class="btn">Angebot anfordern</button></div>{micro}</div>
  <p class="ok" id="ok" role="status" hidden>Danke. Entwurfsstand: Das Formular ist noch nicht mit einem Postfach verbunden. {PH("Versandweg")}</p></form></div></section>
</main>
<footer class="ftr"><div class="wrap"><p><b>Pakdo GmbH</b> · Reutlingen · HRB 762392 (AG Stuttgart)<br>Adresse: {PH("Allmendstraße 9 laut Impressum oder Markwiesenstraße 40 laut Register, vor Freigabe klären")}</p>
 <nav aria-label="Footer"><a href="https://pakdo.eu/fulfillment">Leistungen</a><a href="https://pakdo.eu/schnittstellen">Schnittstellen</a><a href="https://pakdo.eu/software">Software</a><a href="https://pakdo.eu/unternehmen">Unternehmen</a><a href="https://pakdo.eu/impressum">Impressum</a></nav>
 <p class="micro">Link-Sammlungen zu Shops, Branchen und Regionen {PH("aus bestehender Seite übernehmen, damit die interne Verlinkung erhalten bleibt")}</p>
 <p class="micro">Same-Day gilt bei Bestelleingang bis 14 Uhr bei Pakdo (nicht im Shop). Entwurf, noindex.</p></div></footer>
<div class="mbar"><a class="btn" href="#anfrage">Angebot anfragen</a><a class="btn ghost" href="tel:+4971213178620" aria-label="Anrufen">Anrufen</a></div>
<script src="assets/form.js"></script></body></html>'''

for k in DIR:
    (OUT/f"{k}.html").write_text(page(k), encoding="utf-8")
print("ok")
