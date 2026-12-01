#!/usr/bin/env python3
"""Bouwt de statische site blaauwendraad.nl in ./docs (kop, menu en voet op één plek)."""
from pathlib import Path

SITE = Path(__file__).resolve().parent / "docs"
TEL = '<a href="tel:+31650637321">06 – 50 63 73 21</a>'
MAIL = '<a href="mailto:breus@blaauwendraad.nl">breus@blaauwendraad.nl</a>'
LINKEDIN = "http://nl.linkedin.com/pub/breus-blaauwendraad/0/581/7a7"
PDF = "/downloads/op-ontspannen-wijze-meer-geld-verdienen.pdf"

MENU = [("/", "Home"), ("/organisatieadvies/", "Organisatieadvies"), ("/werklunch/", "Werklunch"),
        ("/over-mij/", "Over mij"), ("/contact/", "Contact")]

CONTACTBLOK = f"""
<div class="contactblok">
  <h2>Neem contact op</h2>
  <p>Neem vrijblijvend contact op. Ik neem dan zo spoedig mogelijk contact met u op.</p>
  <dl>
    <dt>Telefoon</dt><dd>{TEL}</dd>
    <dt>E-mail</dt><dd>{MAIL}</dd>
    <dt>LinkedIn</dt><dd><a href="{LINKEDIN}" rel="noopener">Breus Blaauwendraad</a></dd>
  </dl>
</div>"""


def pagina(pad, titel, omschrijving, inhoud, held=False):
    menu = "\n".join(
        f'<li><a href="{u}"{" aria-current=\"page\"" if u == pad else ""}>{n}</a></li>' for u, n in MENU)
    beeld = "" if held else '<div class="paginabeeld" role="presentation"></div>'
    volledige_titel = "Blaauwendraad Consulting – organisatieadvies voor het MKB" if pad == "/" else f"{titel} - Blaauwendraad"
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{volledige_titel}</title>
<meta name="description" content="{omschrijving}">
<link rel="canonical" href="https://blaauwendraad.nl{pad}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-32.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<div class="bovenbalk"><div class="wrap">
  <a href="tel:+31650637321">06 – 50 63 73 21</a>
  <a class="mail" href="mailto:breus@blaauwendraad.nl">breus@blaauwendraad.nl</a>
  <a href="{LINKEDIN}" rel="noopener">LinkedIn</a>
</div></div>
<header class="kop"><div class="wrap">
  <a class="logo" href="/"><img src="/assets/img/logo.png" alt="Blaauwendraad Consulting" width="500" height="148"></a>
  <nav aria-label="Hoofdmenu"><ul>
{menu}
  </ul></nav>
</div></header>
{beeld}
<main>
{inhoud}
</main>
<footer><div class="wrap">
  <div class="drie">
    <div><h3>Organisatieadvies</h3>
      <p>Mooie doelstellingen, maar hoe bereikt Breus de gewenste resultaten? De resultaten die u voor ogen hebt, in goed overleg met u en afgestemd op de specifieke situatie in uw bedrijf.</p>
      <p><a href="/organisatieadvies/">Over organisatieadvies</a></p></div>
    <div><h3>Over mij</h3>
      <p>Als zoon van een transportondernemer is organisatieadviseur Breus Blaauwendraad opgegroeid met het ondernemerschap. Het was voor hem dan ook een logische stap om in 1999 voor zichzelf te beginnen.</p>
      <p><a href="/over-mij/">Meer over mij</a></p></div>
    <div><h3>Contact</h3>
      <p>Benieuwd wat Breus Blaauwendraad voor u kan betekenen? Neem direct even <a href="/contact/">contact</a> op. Des te eerder boekt u resultaten!</p>
      <p>{TEL}<br>{MAIL}</p></div>
  </div>
  <div class="onder"><span>© Blaauwendraad Consulting</span><a href="#">Naar boven</a></div>
</div></footer>
</body>
</html>
"""


HOME = f"""
<section class="held" aria-label="Introductie"><div class="wrap">
  <div class="blok">
    <h1>Praktisch en bruikbaar organisatieadvies</h1>
    <p>Op een ontspannen manier en door slim werken een hoger rendement. Voor ondernemers in het MKB.</p>
    <a class="knop" href="/contact/">Neem contact op</a>
  </div>
</div></section>

<section><div class="wrap smal">
  <p>Geen dikke adviesrapporten die toch maar in een bureaula verdwijnen, maar een kort en overzichtelijk verbeterplan in de vorm van actiepunten. Met deze praktische aanpak realiseert organisatieadviseur Breus Blaauwendraad zijn doel: bedrijven uit het MKB op een ontspannen manier en door slim werken een hoger rendement helpen behalen. Een vitale organisatie creëren. Tot (verdere) bloei brengen.</p>
  <p><a href="{PDF}">Lees ook: op ontspannen wijze (meer) geld verdienen</a> (pdf)</p>
</div></section>

<section class="grijs"><div class="wrap drie">
  <div><h2>Organisatieadviseur</h2>
    <p>Breus Blaauwendraad: een heel gewone jongen met flink wat bagage, onder andere op het gebied van verander- en verbetermanagement. Een sterke realisator met aandacht voor de commerciële én financiële kant, en oog voor de mens. Die van tegenwerkers medewerkers maakt, en van medewerkers kartrekkers. Een sparring partner die samen met u uw rendement weet te verhogen.</p>
    <a class="knop" href="/organisatieadvies/">Over organisatieadvies</a></div>
  <div><h2>Projectbegeleider</h2>
    <p>Geen zin, tijd of mogelijkheid om de uitvoering van de verbeteringen zelf te begeleiden? Met ervaring in ruim 50 bedrijven, in 25 branches is ook de implementatie van het verbeterplan bij Breus in professionele handen. Als projectbegeleider weet hij, met zijn achtergrond als interimmanager, de actiepunten daadkrachtig om te zetten in tastbare resultaten.</p>
    <a class="knop" href="/over-mij/">Over mij</a></div>
  <div><h2>Optimaal rendement</h2>
    <p>Zijn logo symboliseert de groei die Breus al jarenlang weet te realiseren binnen organisaties. Soms is snoeien nodig, soms extra voeden. Maar altijd staat de mens centraal in zijn aanpak. Medewerkers vormen de stam, de basis. Als de medewerkers groeien en bloeien, oogst je een topbedrijf met optimaal rendement. Een bedrijf dat elke economische crisis met glans doorstaat.</p>
    <a class="knop" href="/contact/">Neem contact op</a></div>
</div></section>

<section><div class="wrap duo">
  <img src="/assets/img/breus.jpg" alt="Breus Blaauwendraad" width="800" height="822" loading="lazy">
  <div>
    <h2>Breus Blaauwendraad</h2>
    <p>Op een ontspannen wijze hoge(re) rendementen behalen. Dat zijn de doelstellingen waarmee organisatieadviseur Breus Blaauwendraad dagelijks enthousiast, actiegericht en met succes aan de slag gaat. Als zoon van een transportondernemer is Breus opgegroeid met het ondernemerschap. Het was voor hem dan ook een logische stap om in 1999 voor zichzelf te beginnen, na jarenlang de nodige ervaring te hebben opgedaan in loondienst. Zijn hart ligt – hoe kan het anders – bij het MKB.</p>
    <p>Zie ook het <a href="{PDF}">overzichtsartikel over visie en werkwijze van Breus Blaauwendraad</a>.</p>
    <p>Van gewoon goed naar beter. Of naar absoluut de beste. Wat is uw ondernemersdroom? Maak een <a href="/contact/">afspraak</a> om het daar eens in alle rust over te hebben met Breus.</p>
    <p><strong>Wat kan ik voor u betekenen?</strong></p>
    <a class="knop" href="/contact/">Neem contact op</a>
  </div>
</div></section>
"""

ADVIES = f"""
<section><div class="wrap smal">
  <h1>Organisatieadvies</h1>
  <p>Het ontwikkelen van een gezonde, succesvolle en crisisbestendige organisatie. Op een ontspannen wijze hoge(re) rendementen behalen. Dat zijn de doelstellingen waarmee Breus Blaauwendraad dagelijks enthousiast, actiegericht en met succes aan de slag gaat. Met name voor ondernemers uit het MKB.</p>
  <p>Mooie doelstellingen, maar hoe bereikt Breus de gewenste resultaten? De resultaten die u voor ogen hebt, in goed overleg met u en afgestemd op de specifieke situatie in uw bedrijf.</p>
  <h2>Medewerkers</h2>
  <p>Hij spreekt met zoveel mogelijk mensen uit alle lagen van de organisatie. Op de werkvloer zit ongelooflijk veel kennis en ervaring. Daar maakt Breus dankbaar gebruik van.</p>
  <p>Medewerkers waarderen het dat ze hun verhaal en ideeën kwijt kunnen. Ze beschouwen het over het algemeen als een positief signaal dat er geïnvesteerd wordt in het bedrijf. Zeker als ze kennismaken met de positieve insteek en no nonsense-aanpak van Blaauwendraad. En als ze beseffen dat hun input niet in de bureaula belandt, maar tot concrete acties en verbeteringen leidt.</p>
  <h2>Directie, managementteam</h2>
  <p>Om het plaatje compleet te maken, neemt Breus graag tijdelijk plaats in het overleg van directie of MT. Hij heeft zich dan al op grond van alle gesprekken en eigen observaties een beeld gevormd. Blaauwendraad hoort ook daar over verbeterpunten en ziet van nabij hoe directie of managementteam opereert.</p>
  <p>Na afloop van zo’n overleg gaat Breus in gesprek met individuele directie- of MT-leden. Hij bespreekt met hen zijn eigen waarnemingen en de informatie die hij tijdens zijn onderzoek heeft verzameld. Zo nodig houdt hij hen de spiegel voor. Vaak leidt dit tot individuele coaching van leden van directie of MT, of van andere leidinggevenden.</p>
  <h2>Actieplan</h2>
  <p>Als het beeld duidelijk is en hij zijn analyses heeft gemaakt, vat Blaauwendraad zijn bevindingen samen in een kort actieplan met verbeterpunten. Geen uitgebreide beschouwingen over het verleden. Geen dure rapporten die niemand leest. Gewoon een kort overzicht en enkele A4-tjes met actiepunten, ingedeeld in:</p>
  <ul class="lijst">
    <li>Basisregels en omgangsvormen</li>
    <li>Management en strategie</li>
    <li>Personeel en organisatie</li>
    <li>Managementinformatie en communicatie</li>
  </ul>
  <p>In een oogopslag is duidelijk wat de verbeterpunten zijn. Op te pakken in de enig logische volgorde die er is: het eerst die verbeterpunten die het rendement het sterkst verhogen.</p>
  {CONTACTBLOK}
</div></section>
"""

OVER = f"""
<section><div class="wrap smal">
  <h1>Over mij</h1>
  <p>Als zoon van een transportondernemer is organisatieadviseur Breus Blaauwendraad opgegroeid met het ondernemerschap. Het was voor hem dan ook een logische stap om in 1999 voor zichzelf te beginnen, onder de naam Blaauwendraad Consulting. De doelgroep? Ondernemers met een personeelsbestand van tussen de 5 en 500 werknemers. Zijn hart ligt – hoe kan het ook anders – bij het MKB.</p>
  <h2>Nationale en internationale ervaring</h2>
  <p>Voor Breus de stap zette naar zelfstandig ondernemerschap, heeft hij in loondienst de nodige ervaring opgedaan. Nationaal en internationaal. Bij een van de grootste bedrijven ter wereld, maar ook bij een van de kleinste, en bij een organisatie die daar qua formaat en omzet ergens tussenin zit.</p>
  <h2>Financieel management</h2>
  <p>Met HEAO-CE op zak en een 2-jarige post-HBO opleiding tot controller, was hij in eerste instantie vooral actief op financieel gebied. Van controller tot financieel directeur, met als specialismen onder andere rendementsverbeteringen en procesverbeteringen.</p>
  <h2>Verandermanagement, verbetermanagement</h2>
  <p>Breus weet de organisatie ook via verandermanagement en verbetermanagement op een hoger plan te brengen. De uitgebreide opleiding Verandermanagement die hij volgde, leverde hem daarvoor de nodige theoretische kennis en praktische handvatten. Uiteenlopende salestrainingen brachten ook zijn commerciële kwaliteiten aan het licht, min of meer tot zijn eigen verrassing. Dat maakt het pakket aan diensten dat Breus Blaauwendraad biedt, compleet.</p>
  <h2>Best practices</h2>
  <p>Van organisatie advies tot directie- en managementcoaching. Na ruim 30 jaar te hebben gewerkt in uiteenlopende functies en in vele branches is Blaauwendraad breed inzetbaar en van vele markten thuis. Zo brengt hij best practices in bedrijven binnen. Daar plukt u de vruchten van.</p>
  <h2>Rendement verbeteren</h2>
  <p>Vraagt u zich af: hoe loods ik mijn bedrijf of organisatie de crisis door? Het antwoord: samen met Breus Blaauwendraad, een heel gewone jongen met flink wat bagage. Een sterke realisator met aandacht voor de harde (commerciële/financiële) kant, die ook oog heeft voor de mens. Die van tegenwerkers medewerkers maakt, en van medewerkers kartrekkers. Een sparring partner die samen met u een duurzame verbetering van uw rendement weet te realiseren.</p>
  {CONTACTBLOK}
</div></section>
"""

LUNCH = f"""
<section><div class="wrap smal">
  <h1>Werklunch</h1>
  <h2>Aan tafel!</h2>
  <p>Meer rendement, meer groei, dat wil iedere ondernemer. Om dit te bereiken heb je soms de kennis en expertise van een buitenstaander nodig. Iemand die anders kijkt naar mensen, processen en resultaten. Kritisch, nuchter, resultaatgericht, ontspannen.</p>
  <p>Met wie ga je aan tafel? Wat is de werkwijze? En ook belangrijk: wat kost het en wat levert ‘t op?</p>
  <p>Al deze vragen beantwoord ik tijdens de gratis Blaauwendraad Werklunch. Een ontmoeting op een informele locatie, waar ruimte is om te sparren, te klankborden en te inspireren. Ik ben benieuwd welk probleem jij op tafel legt.</p>
  <p class="citaat">Breus Blaauwendraad</p>
  <p><strong>Trek in een gratis en vrijblijvende Werklunch?</strong><br>
  Bel {TEL} of sms ‘Werklunch’. Mailen kan ook: {MAIL}.</p>
  {CONTACTBLOK}
</div></section>
"""

CONTACT = f"""
<section><div class="wrap smal">
  <h1>Contact</h1>
  <p>Heeft u een vraag over mijn diensten? Of wilt u meer weten over mij? Neem vrijblijvend contact met mij op. Ik neem dan zo spoedig mogelijk contact met u op.</p>
  {CONTACTBLOK}
</div></section>
"""

NIETGEVONDEN = """
<section><div class="wrap smal">
  <h1>Pagina niet gevonden</h1>
  <p>Deze pagina bestaat niet (meer). Ga naar de <a href="/">homepagina</a> of neem <a href="/contact/">contact</a> op.</p>
</div></section>
"""

PAGINAS = [
    ("/", "Home", "Praktisch en bruikbaar organisatieadvies voor het MKB: een kort verbeterplan met actiepunten in plaats van dikke rapporten.", HOME, True),
    ("/organisatieadvies/", "Organisatieadvies", "Hoe Breus Blaauwendraad werkt: gesprekken met medewerkers en directie, en een kort actieplan met verbeterpunten.", ADVIES, False),
    ("/over-mij/", "Over mij", "Breus Blaauwendraad: sinds 1999 zelfstandig organisatieadviseur voor het MKB, met een achtergrond in financieel en verandermanagement.", OVER, False),
    ("/werklunch/", "Werklunch", "De gratis Blaauwendraad Werklunch: een informele ontmoeting om te sparren over meer rendement en groei.", LUNCH, False),
    ("/contact/", "Contact", "Neem contact op met Breus Blaauwendraad: 06 – 50 63 73 21.", CONTACT, False),
]

for pad, titel, oms, inhoud, held in PAGINAS:
    doel = SITE / pad.strip("/") / "index.html"
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_text(pagina(pad, titel, oms, inhoud, held), encoding="utf-8")
(SITE / "404.html").write_text(pagina("/404", "Niet gevonden", "Pagina niet gevonden.", NIETGEVONDEN), encoding="utf-8")
(SITE / "CNAME").write_text("blaauwendraad.nl\n")
(SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://blaauwendraad.nl/sitemap.xml\n")
urls = "".join(f"  <url><loc>https://blaauwendraad.nl{p[0]}</loc></url>\n" for p in PAGINAS)
(SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("klaar:", SITE)
