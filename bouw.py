#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bouwt thuispersonaltrainer.nl — invalshoek: beginnen bij nul."""
import os, html, re

BASIS = os.path.dirname(os.path.abspath(__file__))
DOMEIN = "https://thuispersonaltrainer.nl"

MENU = [
    ("index.html", "Start"),
    ("de-eerste-acht-weken.html", "Eerste acht weken"),
    ("drempels.html", "Drempels"),
    ("wat-je-niet-hoeft.html", "Wat je niet hoeft"),
    ("aanbieders.html", "Aanbieders"),
    ("verhalen.html", "Verhalen"),
]

# vierde volgorde in de reeks
PARTIJEN = [
    dict(naam="Jouw Personal Trainer aan Huis", kleur="#1e7a4e", url="https://www.jouwpersonaltraineraanhuis.nl/",
         punten=["Begint bewust laag en bouwt in kleine stappen op",
                 "Trainers met een achtergrond in fysiotherapie of leefstijlcoaching",
                 "Kracht, balans en mobiliteit, ook na jaren stilzitten",
                 "Geen abonnement, wel steeds dezelfde trainer"]),
    dict(naam="LET'S DO IT Personal Training", kleur="#c2a04b", url="https://letsdoitpt.nl/",
         punten=["Uitsluitend vrouwelijke trainsters, sinds 2007",
                 "Gewend aan mensen die na een zwangerschap of in de overgang herstarten",
                 "Traint bij je thuis of in de buitenlucht om de hoek",
                 "Tweede persoon mag in de regel kosteloos meedoen"]),
    dict(naam="YourHealth Personal Training", kleur="#ef7d1a", url="https://yourhealthpt.nl/",
         punten=["Ruim honderd trainers, dus meestal snel te starten",
                 "Strippenkaart die je vooruit koopt en rustig kunt opmaken",
                 "Medical trainers als er een aandoening of blessure speelt",
                 "Losse onderdelen als voedingsbegeleiding erbij mogelijk"]),
]


def blok_partijen(notities=None):
    notities = notities or {}
    uit = ['<div class="s-partijen">']
    for p in PARTIJEN:
        punten = "".join(f"<li>{html.escape(x)}</li>" for x in p["punten"])
        n = notities.get(p["naam"], "")
        extra = f"<p style=\"font-size:.97rem;margin:0 0 14px\">{html.escape(n)}</p>" if n else ""
        uit.append(f"""
      <article class="s-partij">
        <span class="s-partij__stip" style="background:{p['kleur']}"></span>
        <h3>{html.escape(p['naam'])}</h3>
        {extra}
        <ul>{punten}</ul>
        <a class="s-gaan" href="{p['url']}" rel="noopener">Naar de website</a>
      </article>""")
    uit.append("</div>")
    return "".join(uit)


def pagina(bestand, titel, omschrijving, inhoud, diepte=0, extra_body=""):
    op = "../" * diepte
    nav = ""
    for pad, label in MENU:
        actief = ' aria-current="page"' if pad == bestand else ""
        nav += f'<a href="{op}{pad}"{actief}>{html.escape(label)}</a>'
    canoniek = DOMEIN + "/" + ("" if bestand == "index.html" else bestand[:-5])
    doc = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titel)}</title>
<meta name="description" content="{html.escape(omschrijving)}">
<link rel="canonical" href="{canoniek}">
<link rel="stylesheet" href="start.css">
</head>
<body>

<header class="s-top">
  <div class="s-hof s-top__in">
    <a class="s-naam" href="{op}index.html"><i></i>Thuis personal trainer</a>
    <nav class="s-wegen">{nav}</nav>
  </div>
</header>

{inhoud}

<section class="s-slot">
  <div class="s-hof">
    <h2>Er hoeft nog niets te veranderen</h2>
    <p>Een kennismaking is vrijblijvend en kost je drie kwartier. Daarna weet je waar je staat en of het iets voor je is. Meer verplicht het niet.</p>
    <div class="s-gaan-rij" style="justify-content:center">
      <a class="s-gaan" href="{op}aanbieders.html">Naar de aanbieders</a>
      <a class="s-gaan s-gaan--open" href="{op}drempels.html" style="border-color:rgba(255,255,255,.35);color:#fdf8f3">Eerst de drempels</a>
    </div>
  </div>
</section>

<footer class="s-voet">
  <div class="s-hof">
    <div class="s-voet__kol">
      <div>
        <h4>Thuis personal trainer</h4>
        <p>Voor wie al een tijd niets doet en niet weet waar te beginnen. Over de eerste acht weken, de drempels die er echt toe doen, en alles wat je níet hoeft te regelen.</p>
      </div>
      <div>
        <h4>Pagina's</h4>
        <p><a href="{op}de-eerste-acht-weken.html">De eerste acht weken</a><br>
        <a href="{op}drempels.html">Drempels</a><br>
        <a href="{op}wat-je-niet-hoeft.html">Wat je niet hoeft</a><br>
        <a href="{op}aanbieders.html">Aanbieders</a><br>
        <a href="verhalen.html">Verhalen</a></p>
      </div>
      <div>
        <h4>Aanbieders</h4>
        <p><a href="https://www.jouwpersonaltraineraanhuis.nl/" rel="noopener">Jouw Personal Trainer aan Huis</a><br>
        <a href="https://letsdoitpt.nl/" rel="noopener">LET'S DO IT</a><br>
        <a href="https://yourhealthpt.nl/" rel="noopener">YourHealth</a></p>
      </div>
    </div>
    <div class="s-voet__eind">thuispersonaltrainer.nl — onafhankelijke wegwijzer, zelf geen trainingsbureau.</div>
  </div>
</footer>
{extra_body}
</body>
</html>
"""
    # interne verwijzingen zonder .html, zie de zustersite
    doc = re.sub(r'href="([a-z0-9\-]+)\.html"',
                 lambda m: 'href="/"' if m.group(1) == "index" else 'href="%s"' % m.group(1), doc)
    pad = os.path.join(BASIS, bestand)
    os.makedirs(os.path.dirname(pad) or ".", exist_ok=True)
    open(pad, "w", encoding="utf-8").write(doc)
    return bestand


# ---------------------------------------------------------- de wegwijzer
WIJZER = """
<div class="s-wijzer">
  <div class="s-wijzer__kop">
    <h3>Waar sta je nu</h3>
    <p>Vier vragen, geen mailadres, geen uitslag die ergens wordt bewaard. Je krijgt meteen te zien wat een eerste periode voor jou realistisch is.</p>
  </div>
  <div class="s-wijzer__body">
    <div class="s-vraag" data-vraag="tijd">
      <p>1. Wanneer heb je voor het laatst regelmatig bewogen?</p>
      <div class="s-keuzes">
        <button class="s-keuze" type="button" data-w="0">Afgelopen jaar</button>
        <button class="s-keuze" type="button" data-w="1">Een paar jaar geleden</button>
        <button class="s-keuze" type="button" data-w="2">Langer dan vijf jaar</button>
      </div>
    </div>
    <div class="s-vraag" data-vraag="trap">
      <p>2. Hoe voelt twee trappen achter elkaar op?</p>
      <div class="s-keuzes">
        <button class="s-keuze" type="button" data-w="0">Gewoon, geen probleem</button>
        <button class="s-keuze" type="button" data-w="1">Even bijkomen boven</button>
        <button class="s-keuze" type="button" data-w="2">Dat vermijd ik liever</button>
      </div>
    </div>
    <div class="s-vraag" data-vraag="klacht">
      <p>3. Speelt er iets lichamelijks?</p>
      <div class="s-keuzes">
        <button class="s-keuze" type="button" data-w="0">Nee</button>
        <button class="s-keuze" type="button" data-w="1">Af en toe rug, knie of schouder</button>
        <button class="s-keuze" type="button" data-w="3">Ja, ik ben er onder behandeling voor</button>
      </div>
    </div>
    <div class="s-vraag" data-vraag="ruimte">
      <p>4. Hoeveel avonden of ochtenden per week kun je écht vrijmaken?</p>
      <div class="s-keuzes">
        <button class="s-keuze" type="button" data-w="0">Drie of meer</button>
        <button class="s-keuze" type="button" data-w="1">Twee</button>
        <button class="s-keuze" type="button" data-w="2">Eén, en dat wordt passen</button>
      </div>
    </div>
    <div class="s-antwoord" id="s-uitkomst">
      <h4>Beantwoord de vragen hierboven</h4>
      <p>Zodra je alle vier hebt beantwoord verschijnt hier wat een realistische start voor je is.</p>
    </div>
  </div>
</div>
"""

WIJZER_JS = """
<script>
(function(){
  var vragen = document.querySelectorAll('.s-wijzer .s-vraag');
  var uit = document.getElementById('s-uitkomst');
  if(!vragen.length || !uit) return;
  var keuze = {};

  var uitkomsten = [
    { max: 2, kop: 'Je kunt gewoon starten',
      tekst: 'Je lijf is het bewegen nog niet verleerd. Een trainer zal vooral techniek aanscherpen en de belasting sneller opvoeren dan bij de meeste mensen.',
      punten: ['Reken op twee sessies per week, met huiswerk ertussen',
               'In week drie of vier merk je al verschil in kracht',
               'Grootste risico is te snel willen: laat de opbouw over aan de trainer'] },
    { max: 5, kop: 'Rustig opbouwen, dat werkt hier het beste',
      tekst: 'Een tussenpositie: je bent niet ongetraind maar ook niet in vorm. De eerste weken gaan over gewenning, niet over prestatie.',
      punten: ['Eén tot twee sessies per week is genoeg om vooruit te gaan',
               'Verwacht spierpijn in week één en twee, daarna went het',
               'Het effect op je energie merk je meestal eerder dan op de weegschaal'] },
    { max: 8, kop: 'Begin lager dan je denkt',
      tekst: 'Na een lange periode zonder beweging heeft je lijf tijd nodig, vooral pezen en gewrichten. Die lopen achter op je spieren en dat is precies waar het misgaat bij een te enthousiaste start.',
      punten: ['Eén sessie per week met een korte opdracht ertussen is een prima begin',
               'De eerste vier weken zijn bedoeld om gewoontes te bouwen, niet om te presteren',
               'Zeg tegen je trainer dat je liever te langzaam dan te snel begint'] },
    { max: 99, kop: 'Overleg eerst even met je behandelaar',
      tekst: 'Er speelt genoeg om niet blind te starten. Dat is geen reden om niets te doen, wel om de eerste stap samen met je arts of fysiotherapeut te zetten.',
      punten: ['Vraag om een trainer met een zorgachtergrond of een medical trainer',
               'Laat trainer en behandelaar met elkaar overleggen, dat mag je gewoon vragen',
               'Begin met wat wél kan; er is bijna altijd meer mogelijk dan het voelt'] }
  ];

  function toon(){
    var totaal = 0, aantal = 0;
    for(var k in keuze){ totaal += keuze[k]; aantal++; }
    if(aantal < vragen.length) return;
    var res = uitkomsten[uitkomsten.length-1];
    if(keuze.klacht === 3){
      // onder behandeling weegt altijd het zwaarst, ook als de rest goed scoort
      res = uitkomsten[uitkomsten.length-1];
    } else {
      for(var i=0;i<uitkomsten.length;i++){ if(totaal <= uitkomsten[i].max){ res = uitkomsten[i]; break; } }
    }
    var lijst = res.punten.map(function(p){ return '<li>'+p+'</li>'; }).join('');
    uit.innerHTML = '<h4>'+res.kop+'</h4><p>'+res.tekst+'</p><ul>'+lijst+'</ul>';
  }

  vragen.forEach(function(v){
    var naam = v.getAttribute('data-vraag');
    var knoppen = v.querySelectorAll('.s-keuze');
    knoppen.forEach(function(b){
      b.setAttribute('aria-pressed','false');
      b.addEventListener('click', function(){
        knoppen.forEach(function(x){ x.setAttribute('aria-pressed','false'); });
        b.setAttribute('aria-pressed','true');
        keuze[naam] = parseInt(b.getAttribute('data-w'),10);
        toon();
      });
    });
  });
})();
</script>
"""

# --------------------------------------------------------------- homepage
home = f"""
<main>
<section class="s-open">
  <div class="s-hof s-open__raster">
    <div>
      <span class="s-merkje">Voor wie al een tijd niets doet</span>
      <h1>Beginnen is het enige moeilijke stuk</h1>
      <p class="s-inleiding">Niet de training zelf, niet het zweten, niet de spierpijn. Het moeilijke zit in de weken ervoor, waarin je het steeds van plan bent. Deze site gaat over dat stuk: hoe een start eruitziet als je jaren niets hebt gedaan, en waarom iemand die naar je toe komt daarbij zoveel scheelt.</p>
      <div class="s-gaan-rij">
        <a class="s-gaan" href="de-eerste-acht-weken.html">Zo zien de eerste acht weken eruit</a>
        <a class="s-gaan s-gaan--open" href="wat-je-niet-hoeft.html">Wat je allemaal niet hoeft</a>
      </div>
    </div>
    <div>
      <div class="s-doek">
        <video autoplay muted loop playsinline preload="metadata" poster="begin-loop.jpg"
               aria-label="Rustige beelden van mensen die buiten in de buurt aan het trainen zijn">
          <source src="begin-loop.webm" type="video/webm">
          <source src="begin-loop.mp4" type="video/mp4">
        </video>
      </div>
      <p class="s-bijschrift">Beginnen gebeurt zelden in een sportschool. Meestal op een pad, een grasveld of de stoep voor de deur.</p>
    </div>
  </div>
</section>

<section class="s-laag s-laag--warm">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Wegwijzer</h2>
      <p>Wat een realistische start is, verschilt sterk per persoon. Vier vragen geven een eerlijker beeld dan welk standaardschema ook.</p>
    </div>
    {WIJZER}
  </div>
</section>

<section class="s-laag">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Waarom aan huis, juist bij nul beginnen</h2>
      <p>Een sportschool is voor iemand die al beweegt een prima plek. Voor iemand die opnieuw begint werkt het vaak averechts, en daar zijn drie nuchtere redenen voor.</p>
    </div>
    <div class="s-drempels">
      <div class="s-drempel">
        <h3>Niemand kijkt mee</h3>
        <p>De meest genoemde reden om niet naar een sportschool te gaan is niet de contributie maar het gevoel bekeken te worden. In je eigen kamer speelt dat niet, en dat scheelt precies de drempel die anders blijft hangen.</p>
      </div>
      <div class="s-drempel">
        <h3>Er is een afspraak</h3>
        <p>Een abonnement verplicht tot niets. Iemand die om zeven uur voor je deur staat wel. Dat klinkt streng, maar het is de reden dat mensen doorgaan in de weken waarin het voornemen alleen niet meer volstaat.</p>
      </div>
      <div class="s-drempel">
        <h3>Alles is op maat</h3>
        <p>In een groepsles doe je het programma van de gemiddelde deelnemer. Bij nul beginnen betekent dat je meteen achterloopt. Een trainer stemt af op wat jij vandaag aankunt en dat is precies wat in het begin nodig is.</p>
      </div>
    </div>
  </div>
</section>

<section class="s-laag s-laag--diep">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Drie aanbieders die aan huis komen</h2>
      <p>Gelijk gepresenteerd, met dezelfde soort informatie. Alle drie beginnen met een vrijblijvende kennismaking waarin jij bepaalt of het verder gaat.</p>
    </div>
    {blok_partijen()}
  </div>
</section>

<section class="s-laag">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Verhalen</h2>
      <p>Over de eerste weken, en over wat er gebeurt als het even niet lukt.</p>
    </div>
    <div class="s-stukken">
      <article class="s-stuk">
        <img src="eerste-rondje.jpg" alt="Vrouw maakt een uitvalspas op de stoep" loading="lazy">
        <div class="s-stuk__t">
          <h3><a href="de-week-dat-het-niet-lukt.html">De week dat het niet lukt</a></h3>
          <p>Iedereen slaat een week over. Wat je dan doet, bepaalt of het bij één week blijft.</p>
          <a class="s-stuk__meer" href="de-week-dat-het-niet-lukt.html">Lees verder</a>
        </div>
      </article>
      <article class="s-stuk">
        <img src="hurken-op-pad.jpg" alt="Vrouw doet een hurkoefening op een pad" loading="lazy">
        <div class="s-stuk__t">
          <h3><a href="spierpijn-en-andere-signalen.html">Spierpijn en andere signalen</a></h3>
          <p>Wat je lichaam de eerste weken meldt, en welk signaal je juist niet moet negeren.</p>
          <a class="s-stuk__meer" href="spierpijn-en-andere-signalen.html">Lees verder</a>
        </div>
      </article>
      <article class="s-stuk">
        <img src="bankje-op-pad.jpg" alt="Vrouw traint bij een bankje langs een pad" loading="lazy">
        <div class="s-stuk__t">
          <h3><a href="wanneer-zie-je-iets.html">Wanneer zie je er iets van</a></h3>
          <p>Wat er in week twee, zes en twaalf werkelijk verandert, en in welke volgorde.</p>
          <a class="s-stuk__meer" href="wanneer-zie-je-iets.html">Lees verder</a>
        </div>
      </article>
    </div>
  </div>
</section>
</main>
"""

# ------------------------------------------------------- eerste acht weken
weken = """
<main>
<section class="s-laag" style="padding-bottom:26px">
  <div class="s-hof">
    <span class="s-merkje">Van kennismaking tot gewoonte</span>
    <h1>De eerste acht weken</h1>
    <p style="max-width:60ch">Wat er gebeurt is bij de meeste mensen opvallend voorspelbaar. Niet omdat iedereen hetzelfde is, maar omdat een lichaam dat opnieuw begint in een vaste volgorde reageert. Wie die volgorde kent, schrikt minder van week drie.</p>
  </div>
</section>

<section class="s-laag s-laag--warm">
  <div class="s-hof">
    <div class="s-weken">
      <div class="s-week">
        <span class="s-week__nr">WEEK 1</span>
        <h3>Kennismaken en aftasten</h3>
        <p>De eerste sessie is grotendeels praten en kijken. De trainer wil weten hoe je beweegt, wat er ooit kapot is geweest en hoe je week eruitziet. Er wordt licht getraind, met de nadruk op wat je aankunt. Wie na deze sessie uitgeput is, heeft een trainer die indruk wilde maken.</p>
      </div>
      <div class="s-week">
        <span class="s-week__nr">WEEK 2</span>
        <h3>Spierpijn, en dat is goed nieuws</h3>
        <p>Twee dagen na de eerste keer meldt zich de spierpijn, meestal in de benen. Vervelend maar ongevaarlijk, en na de tweede sessie al veel minder. Dit is ook de week waarin de meeste mensen denken dat ze te oud zijn. Dat zijn ze niet; het is de normale reactie op iets nieuws.</p>
      </div>
      <div class="s-week">
        <span class="s-week__nr">WEEK 3–4</span>
        <h3>Het gaat opeens makkelijker</h3>
        <p>De grootste sprong van het hele traject, en niet omdat je spieren zijn gegroeid. Je zenuwstelsel leert de spieren die je al hebt beter aansturen. Oefeningen die in week één onmogelijk leken, lukken nu. Dit is het moment waarop mensen enthousiast worden.</p>
      </div>
      <div class="s-week">
        <span class="s-week__nr">WEEK 5</span>
        <h3>De week waarin het schuurt</h3>
        <p>De nieuwigheid is eraf, resultaat is nog niet zichtbaar in de spiegel, en er komt iets tussen: een verjaardag, een drukke week, verkoudheid. Dit is statistisch het moment waarop mensen afhaken. Wie deze week doorkomt, komt meestal ook op zes maanden uit.</p>
      </div>
      <div class="s-week">
        <span class="s-week__nr">WEEK 6</span>
        <h3>Anderen merken het eerder dan jij</h3>
        <p>Je slaapt beter, je komt de trap op zonder erover na te denken, je houding verandert. Zelf zie je het nauwelijks omdat je jezelf elke dag ziet. Wie je een maand niet heeft gesproken, zegt er iets van.</p>
      </div>
      <div class="s-week">
        <span class="s-week__nr">WEEK 7–8</span>
        <h3>Het wordt een afspraak in je agenda</h3>
        <p>Rond deze tijd hoef je er niet meer over na te denken of het doorgaat. Het staat er gewoon, zoals werk of een verjaardag. Dat is het werkelijke doel van de eerste acht weken; alles wat aan kracht en conditie is gewonnen, is meegenomen.</p>
      </div>
    </div>
  </div>
</section>

<section class="s-laag">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Wat er tussendoor van je verwacht wordt</h2>
      <p>Minder dan de meeste mensen vrezen, en het is een bewuste keuze.</p>
    </div>
    <div class="s-vragenlijst">
      <details open><summary>Moet ik tussen de sessies door zelf trainen?</summary><p>In het begin meestal niet, of hooguit iets kleins: een wandeling, één oefening, een paar minuten mobiliteit. Een goede trainer geeft in week één geen huiswerkschema, omdat dat de kans op afhaken vergroot. Naarmate het loopt komt er vanzelf meer bij.</p></details>
      <details><summary>Moet ik anders gaan eten?</summary><p>Niet meteen. Twee dingen tegelijk veranderen mislukt vaker dan één. De meeste trainers laten voeding de eerste maand met rust en beginnen er pas over als het bewegen staat. Wat wél helpt vanaf dag één is meer water drinken, en dat kost geen moeite.</p></details>
      <details><summary>Moet ik op de weegschaal?</summary><p>Alleen als je dat zelf wilt. Zeg het gerust als je er niet op wilt; dat is een normale wens en een goede trainer heeft genoeg andere manieren om vooruitgang te volgen, van omtrek tot hoeveel herhalingen je haalt.</p></details>
      <details><summary>Wat als ik een sessie moet afzeggen?</summary><p>Dat gebeurt en het is geen ramp. Vraag bij de kennismaking wel hoe lang van tevoren dat kosteloos kan. Belangrijker: spreek meteen een nieuwe datum af. Een afgezegde sessie zonder vervolgafspraak is de meest voorkomende reden dat een traject stilvalt.</p></details>
    </div>
  </div>
</section>
</main>
"""

# --------------------------------------------------------------- drempels
drempels = """
<main>
<section class="s-laag" style="padding-bottom:26px">
  <div class="s-hof">
    <span class="s-merkje">Eerlijk over wat tegenhoudt</span>
    <h1>De drempels die er echt toe doen</h1>
    <p style="max-width:60ch">Geen enkele daarvan is gebrek aan discipline. Dat is een verklaring achteraf, geen oorzaak. Dit zijn de zes dingen die mensen werkelijk tegenhouden, en wat eraan te doen is.</p>
  </div>
</section>

<section class="s-laag s-laag--warm">
  <div class="s-hof">
    <div class="s-drempels">
      <div class="s-drempel">
        <h3>Ik schaam me voor mijn conditie</h3>
        <p>Verreweg de meest genoemde, en zelden hardop. Bij een trainer thuis is er precies één iemand die het ziet, en die heeft het honderd keer eerder gezien. Zeg het bij de kennismaking gewoon; het maakt de rest van het gesprek makkelijker.</p>
      </div>
      <div class="s-drempel">
        <h3>Ik weet niet wat ik moet doen</h3>
        <p>Dat hoeft ook niet. Dit is precies het stuk dat je uitbesteedt. De hoeveelheid tegenstrijdige informatie over trainen is zo groot dat zelf uitzoeken vooral verlamt.</p>
      </div>
      <div class="s-drempel">
        <h3>Straks doe ik iets verkeerd</h3>
        <p>Met iemand ernaast is dat risico kleiner dan bij welke video of app ook. Bovendien zijn de meeste beginnersfouten niet gevaarlijk maar alleen ineffectief; dat is wat een trainer er in twee sessies uithaalt.</p>
      </div>
      <div class="s-drempel">
        <h3>Ik heb er de tijd niet voor</h3>
        <p>Een sessie aan huis kost drie kwartier, zonder reistijd en zonder omkleden. Dat is korter dan een aflevering van een serie. De echte vraag is niet of je de tijd hebt, maar op welk vast moment die staat.</p>
      </div>
      <div class="s-drempel">
        <h3>Mijn huis is er niet geschikt voor</h3>
        <p>Vrijwel altijd wel. Twee bij drie meter vrije vloer volstaat, en anders wordt er uitgeweken naar de tuin, de galerij of het stukje stoep. Dit is het minst zwaarwegende bezwaar en tegelijk het vaakst genoemde.</p>
      </div>
      <div class="s-drempel">
        <h3>Straks stop ik er toch weer mee</h3>
        <p>Kan gebeuren, en dan nog is er niets verloren. Wie zes weken heeft getraind, is zes weken sterker geweest en weet nu wat werkt. Bovendien is stoppen bijna nooit een kwestie van willen, maar van een traject dat te zwaar begon.</p>
      </div>
    </div>
  </div>
</section>

<section class="s-laag">
  <div class="s-hof s-pad">
    <h2>Wat ertegen helpt</h2>
    <p>Er bestaat geen truc, wel een patroon dat bij vrijwel iedereen werkt: maak de eerste stap zo klein dat hij belachelijk lijkt. Niet een half jaar vastleggen maar één kennismaking. Niet drie keer per week maar één vast moment. Niet een doel over twaalf maanden maar een afspraak over vier dagen.</p>
    <p>De reden dat dit werkt is niet motivatie maar drempelverlaging. Wie eenmaal drie keer is geweest, hoeft de beslissing niet meer elke week opnieuw te nemen, en dat is het moment waarop het vanzelf gaat.</p>
    <div class="s-nadruk">
      <p>Vertel je trainer bij de kennismaking welke van bovenstaande drempels bij jou speelt. Dat is geen zwakte tonen maar informatie geven, en het verandert direct hoe het traject wordt opgezet.</p>
    </div>
  </div>
</section>
</main>
"""

# ---------------------------------------------------------- wat je niet hoeft
niethoeft = """
<main>
<section class="s-laag" style="padding-bottom:26px">
  <div class="s-hof">
    <span class="s-merkje">Een korte lijst</span>
    <h1>Wat je allemaal niet hoeft</h1>
    <p style="max-width:60ch">Rond beginnen met sporten hangt een wolk van voorbereiding die nergens op slaat. Onderstaande dingen kun je overslaan, en het scheelt weken uitstel.</p>
  </div>
</section>

<section class="s-laag s-laag--warm">
  <div class="s-hof">
    <div class="s-vragenlijst">
      <details open><summary>Eerst afvallen voordat je begint</summary><p>De meest hardnekkige gedachte, en precies de verkeerde volgorde. Bewegen is een van de middelen om er te komen, geen toelatingseis. Elke trainer die bij mensen thuis komt, begint regelmatig met iemand die al jaren niets deed.</p></details>
      <details><summary>Sportkleding kopen</summary><p>Een oude broek en een T-shirt volstaan. Het enige dat er wel toe doet zijn schoenen met een vlakke zool en grip, en die heb je waarschijnlijk al. Kleding kopen voordat je begint is een vorm van uitstel die zich voordoet als voorbereiding.</p></details>
      <details><summary>Materiaal in huis halen</summary><p>De trainer brengt mee wat nodig is. Zelf aanschaffen heeft pas zin na een week of acht, als duidelijk is wat er in jouw programma terugkomt.</p></details>
      <details><summary>Weten wat je doel is</summary><p>Het klinkt goed om met een helder doel te beginnen, maar de meeste mensen weten dat pas na een maand. "Ik wil me minder stijf voelen" is een prima startpunt. De trainer maakt er onderweg iets concreters van.</p></details>
      <details><summary>Je huis opruimen</summary><p>Alleen de vloer waar getraind wordt hoeft vrij. Verder heeft een trainer die aan huis werkt alles al gezien en let daar niet op.</p></details>
      <details><summary>Al fit zijn voor de eerste sessie</summary><p>Sommige mensen gaan twee weken vast zelf oefenen om niet af te gaan. Dat is niet nodig en meestal contraproductief, want de trainer wil juist zien waar je zonder voorbereiding staat.</p></details>
      <details><summary>Een half jaar vastleggen</summary><p>Bij alle drie de aanbieders op deze site begin je met een vrijblijvende kennismaking. Pas daarna beslis je. Voel je je onder druk gezet om meteen een lang traject af te nemen, dan is dat op zichzelf informatie.</p></details>
    </div>
  </div>
</section>

<section class="s-laag">
  <div class="s-hof s-pad">
    <h2>Wat je wél nodig hebt</h2>
    <p>Drie dingen, en ze zijn allemaal gratis. Een plek van twee bij drie meter of een stuk stoep in de buurt. Schoenen met grip. En een moment in de week waarop je werkelijk kunt, ook in november.</p>
    <p>Dat is de hele lijst. Alles wat daar nog bij komt, is iets wat iemand je probeert te verkopen of iets wat je jezelf oplegt.</p>
  </div>
</section>
</main>
"""

# ------------------------------------------------------------- aanbieders
aanbieders = f"""
<main>
<section class="s-laag" style="padding-bottom:26px">
  <div class="s-hof">
    <span class="s-merkje">Naast elkaar</span>
    <h1>Drie aanbieders, gelijk gepresenteerd</h1>
    <p style="max-width:62ch">Alle drie komen naar je toe, alle drie beginnen met een vrijblijvende kennismaking, en bij alle drie kun je aangeven dat je bij nul begint. Hieronder dezelfde soort informatie per partij, zodat je op inhoud kunt kiezen in plaats van op wie het luidst adverteert.</p>
  </div>
</section>

<section class="s-laag">
  <div class="s-hof">{blok_partijen({
    "Jouw Personal Trainer aan Huis": "Van de drie het meest gericht op een rustige opbouw na een lange periode zonder beweging.",
    "LET'S DO IT Personal Training": "Alle trainsters zijn vrouw, wat voor sommige mensen de drempel om te beginnen verlaagt.",
    "YourHealth Personal Training": "Grootste bereik, dus ook buiten de grote steden meestal snel iemand beschikbaar.",
  })}</div>
</section>

<section class="s-laag s-laag--warm">
  <div class="s-hof">
    <div class="s-inleider">
      <h2>Wat je vraagt als je bij nul begint</h2>
      <p>Vijf vragen die er in deze situatie echt toe doen.</p>
    </div>
    <div class="s-vragenlijst">
      <details open><summary>Werkt u vaker met mensen die jaren niets hebben gedaan?</summary><p>De belangrijkste vraag van allemaal. Een trainer die vooral gevorderde sporters begeleidt, is niet slechter maar wel minder geschikt. Vraag concreet hoeveel mensen met een vergelijkbaar startpunt er het afgelopen jaar bij zaten.</p></details>
      <details><summary>Hoe ziet de eerste maand eruit?</summary><p>Het antwoord moet gaan over gewenning en opbouw, niet over resultaat. Wie meteen begint over kilo's of over een uitdaging, kijkt naar de verkeerde termijn.</p></details>
      <details><summary>Wat gebeurt er als iets niet lukt?</summary><p>Elke oefening heeft een lichtere variant. Een trainer die daar direct twee voorbeelden van kan geven, denkt in aanpassen. Dat is precies wat je in de eerste maanden nodig hebt.</p></details>
      <details><summary>Kan ik met één sessie per week beginnen?</summary><p>Bij alle drie kan dat. Twee is sneller, één is beter vol te houden, en volhouden weegt in het begin zwaarder. Laat je niet praten naar een frequentie die je agenda niet aankan.</p></details>
      <details><summary>Wat als er lichamelijk iets speelt?</summary><p>Vraag naar een trainer met een zorgachtergrond of naar een medical trainer. Vraag ook of er contact opgenomen kan worden met je fysiotherapeut of huisarts. Dat mag, en een goede trainer vindt het prettig.</p></details>
    </div>
  </div>
</section>
</main>
"""

VERHALEN = [
    dict(bestand="de-week-dat-het-niet-lukt.html",
         titel="De week dat het niet lukt",
         omschrijving="Iedereen slaat een keer een week over. Wat je daarna doet bepaalt of het bij die ene week blijft.",
         beeld="eerste-rondje.jpg", alt="Vrouw maakt een uitvalspas op de stoep",
         inhoud="""
<p>Er komt een week waarin het niet gebeurt. Een griepje, een deadline, een weekend weg, of gewoon een week waarin alles net iets te veel was. Dat is geen uitzondering maar de regel, en het is de moeite waard om er vooraf over na te denken.</p>

<h2>Het probleem is niet de gemiste week</h2>
<p>Fysiek gebeurt er in zeven dagen bijna niets. Kracht die je in zes weken hebt opgebouwd, verlies je niet in één. Conditie zakt langzamer dan mensen denken. Wie na een week terugkomt, pakt op waar hij was, hooguit met wat stijfheid.</p>
<p>Het probleem is wat er in je hoofd gebeurt. Eén gemiste week voelt als bewijs dat het toch niet lukt, en dat gevoel maakt de tweede week makkelijker om over te slaan dan de eerste.</p>

<div class="s-nadruk">
  <p>De regel die het meeste redt: sla nooit twee keer achter elkaar over. Eén keer is een week, twee keer is een patroon.</p>
</div>

<h2>Wat je meteen doet</h2>
<ul>
  <li>Zeg af bij je trainer in plaats van niet open te doen. Dat klinkt vanzelfsprekend en het gebeurt vaker niet dan wel.</li>
  <li>Zet de nieuwe afspraak in dezelfde zin waarin je afzegt. Niet "ik laat het weten", maar een datum.</li>
  <li>Doe die week iets kleins: één wandeling, of vijf minuten bewegen. Niet voor het effect, maar om de draad niet los te laten.</li>
</ul>

<h2>Als het langer duurt</h2>
<p>Bij ziekte of een blessure kan het twee tot zes weken zijn. Ook dat is te overzien. Vraag je trainer wat er wél kan: bij een verstuikte enkel kun je nog steeds bovenlichaam trainen, bij een schouderklacht nog steeds benen. Blijven komen met een aangepast programma houdt de gewoonte in stand, en de gewoonte is het kwetsbaarst.</p>

<h2>Terugkomen na een lange pauze</h2>
<p>Wie er maanden uit is geweest, begint niet opnieuw bij nul. Er is zoiets als spiergeheugen, en het is echt: opbouwen gaat de tweede keer aantoonbaar sneller. Wel is het verstandig om de eerste twee sessies lichter te doen dan waar je gebleven was, want pezen en gewrichten lopen achter op wat je spieren nog kunnen.</p>

<h2>Wat een goede trainer hier doet</h2>
<p>Niet mopperen en ook niet doen alsof er niets gebeurd is. De reactie die werkt is nuchter: vragen hoe het gaat, het programma een tandje terugzetten en gewoon verdergaan. Wie zich schuldig voelt over een gemiste week, komt minder makkelijk terug, en dat weet een ervaren trainer.</p>
"""),
    dict(bestand="spierpijn-en-andere-signalen.html",
         titel="Spierpijn en andere signalen",
         omschrijving="Wat je lichaam in de eerste weken meldt, wat normaal is, en welk signaal je juist niet moet negeren.",
         beeld="hurken-op-pad.jpg", alt="Vrouw doet een hurkoefening op een pad",
         inhoud="""
<p>In de eerste weken gebeurt er van alles wat je jaren niet hebt gevoeld. Het meeste is normaal en gaat vanzelf over. Een klein deel is een signaal om iets aan te passen, en één ding is een reden om te stoppen en te bellen.</p>

<h2>Spierpijn: normaal, en het went</h2>
<p>De pijn die één tot twee dagen na een training opkomt, komt door kleine schade in de spiervezels en het herstel daarvan. Dat klinkt alarmerender dan het is: precies dat herstel maakt je sterker. Bij een eerste sessie na jaren stilzitten kan het flink zijn, in de benen het meest.</p>
<p>Wat helpt: bewegen. Een wandeling doet meer dan een dag op de bank. Wat niet helpt: een dag niets doen en dan de volgende sessie overslaan, want dan begint het opnieuw.</p>
<p>Na de derde of vierde sessie is het grotendeels weg. Dat is geen teken dat de training te licht is geworden; het lichaam is er simpelweg aan gewend.</p>

<h2>Wat er nog meer normaal is</h2>
<ul>
  <li><strong>Moe in de eerste week, energieker vanaf week drie.</strong> Die volgorde verrast veel mensen.</li>
  <li><strong>Beter slapen, soms al na een paar sessies.</strong> Vaak het eerste dat mensen zelf opmerken.</li>
  <li><strong>Meer honger.</strong> Logisch, en meestal tijdelijk.</li>
  <li><strong>Stijve ochtenden.</strong> Verdwijnt zodra je in beweging komt.</li>
</ul>

<h2>Aanpassen, niet stoppen</h2>
<p>Deze signalen betekenen dat er iets moet veranderen aan de dosering, niet dat je ermee moet ophouden:</p>
<ul>
  <li>Pijn die langer dan drie dagen aanhoudt.</li>
  <li>Pijn in een gewricht in plaats van in een spier. Een knie of schouder hoort geen pijn te doen; een bovenbeen wel.</li>
  <li>Dagenlange uitputting in plaats van gezonde vermoeidheid.</li>
  <li>Slechter slapen in plaats van beter.</li>
</ul>
<p>Meld ze bij je trainer. In vrijwel alle gevallen is de oplossing simpel: minder gewicht, minder herhalingen of een andere oefening.</p>

<div class="s-nadruk">
  <p>Stop en neem contact op met een arts bij pijn op de borst, kortademigheid die niet past bij de inspanning, duizeligheid of een tintelend of doof gevoel in arm of been. Dit zijn zeldzame signalen, maar ze horen niet bij normaal trainen.</p>
</div>

<h2>Het verschil tussen zwaar en verkeerd</h2>
<p>Zwaar voelt als: je spieren branden, je ademt hoger, je wilt stoppen maar je kunt nog. Verkeerd voelt als: een scherpe steek, iets dat schiet, of pijn die op één punt zit. Het eerste hoort erbij, het tweede is een reden om die oefening meteen te stoppen.</p>
<p>Dat onderscheid leer je in de eerste weken, en het is misschien wel het nuttigste dat een trainer je in die periode bijbrengt.</p>
"""),
    dict(bestand="wanneer-zie-je-iets.html",
         titel="Wanneer zie je er iets van",
         omschrijving="Wat er in week twee, zes en twaalf werkelijk verandert bij iemand die bij nul begint, en in welke volgorde.",
         beeld="bankje-op-pad.jpg", alt="Vrouw traint bij een bankje langs een pad",
         inhoud="""
<p>De vraag die iedereen stelt en die zelden eerlijk wordt beantwoord, omdat het eerlijke antwoord minder goed verkoopt dan een belofte over acht weken. De verandering komt wel, alleen in een andere volgorde dan verwacht.</p>

<h2>Week 1 tot 2: je merkt vooral inspanning</h2>
<p>Er verandert nog niets zichtbaars. Wat wel meteen gebeurt: je bloeddruk reageert al binnen enkele sessies, en je slaapt vaak dieper. Dat laatste is bij veel mensen het eerste dat opvalt, en het is een reëel effect.</p>

<h2>Week 3 tot 5: alles gaat makkelijker</h2>
<p>De grootste sprong, en de meest onderschatte. Je wordt sterker zonder dat er een gram spier bij is gekomen. Je zenuwstelsel leert de spieren die er al zijn beter en gelijktijdiger aan te sturen. In de praktijk: een oefening die eerst niet lukte, lukt nu, en de trap voelt anders.</p>
<p>Wie in deze fase op de weegschaal gaat staan en niets ziet, trekt vaak de verkeerde conclusie. Er is juist heel veel veranderd, alleen niet op de weegschaal.</p>

<h2>Week 6 tot 8: anderen zeggen er iets van</h2>
<p>Houding, gezichtskleur, de manier waarop je gaat zitten en opstaat. Zelf zie je het niet omdat de verandering traag is en je jezelf dagelijks ziet. Iemand die je zes weken niet heeft gezien wel.</p>

<div class="s-nadruk">
  <p>Maak in week één een paar foto's en noteer wat je nu kunt: hoeveel herhalingen, welk gewicht, hoe lang. Dat is de enige eerlijke vergelijking die je later hebt. Herinnering is een slechte meetlat.</p>
</div>

<h2>Week 10 tot 12: zichtbare verandering</h2>
<p>Nu pas begint spiermassa mee te tellen en wordt de vorm van armen, benen en rug anders. Bij wie gewicht verliest, wordt het rond deze tijd zichtbaar in kleding. Twaalf weken is de eerlijke termijn voor wat de meeste advertenties in zes beloven.</p>

<h2>Waarom de weegschaal misleidt</h2>
<p>In de eerste maanden kan het gewicht gelijk blijven of stijgen terwijl je omvang afneemt. Spierweefsel weegt meer dan vet bij hetzelfde volume, en beginnende sporters houden bovendien wat vocht vast tijdens herstel. Een meetlint om je middel zegt in deze fase meer dan een weegschaal.</p>

<h2>Wat blijvend is</h2>
<p>Kracht bouw je langzaam op en verlies je langzaam. Conditie komt sneller en gaat sneller weg. Gewoontes zijn het duurzaamst van alles: wie een jaar lang wekelijks traint, pakt na een onderbreking veel makkelijker de draad op dan iemand die begint. Dat is misschien wel het belangrijkste resultaat van de eerste twaalf weken, en het staat op geen enkele meetlat.</p>
"""),
    dict(bestand="alleen-of-met-iemand.html",
         titel="Alleen beginnen of met iemand samen",
         omschrijving="Samen trainen verlaagt de drempel en de kosten, maar werkt niet in elke combinatie. Waar het op vastloopt en wanneer het juist helpt.",
         beeld="sprong-op-gras.jpg", alt="Vrouw springt op een grasveld",
         inhoud="""
<p>Bij twee van de drie aanbieders op deze site mag een tweede persoon meestal kosteloos meedoen. Dat klinkt als een makkelijke keuze en is het lang niet altijd. Het hangt af van wie die tweede persoon is.</p>

<h2>Waarom samen helpt</h2>
<p>De drempel wordt lager, zeker in de eerste weken. Afzeggen doe je minder snel als iemand anders erop rekent. En het is gezelliger, wat op een druilerige dinsdag meer waard is dan het klinkt.</p>
<p>Er is ook een praktisch voordeel: terwijl de een een oefening doet, kijkt de trainer mee bij de ander. De rustpauzes vullen zich vanzelf en de sessie voelt korter.</p>

<h2>Waar het op vastloopt</h2>
<p>Op verschil in niveau, bijna altijd. Als de een twee keer zo sterk is of veel meer conditie heeft, wordt het voor de een te licht en voor de ander te zwaar. Een goede trainer vangt dat op met verschillende gewichten en varianten, maar er is een grens.</p>
<p>Het tweede struikelblok is de relatie. Trainen met een partner werkt goed als jullie elkaar niet gaan coachen. Zodra de een de ander gaat corrigeren, verandert de sfeer en wordt de sessie iets anders dan bedoeld. Dat is de taak van de trainer, niet van jullie.</p>

<div class="s-nadruk">
  <p>Vuistregel: samen werkt goed bij vergelijkbaar niveau en gelijke inzet. Verschilt een van beide sterk, dan is apart trainen vaak prettiger, ook al kost het meer.</p>
</div>

<h2>Goede combinaties</h2>
<ul>
  <li>Twee mensen die allebei bij nul beginnen. Het niveau groeit dan ongeveer gelijk op.</li>
  <li>Een ouder en een volwassen kind, mits de een de ander niet gaat aanmoedigen.</li>
  <li>Twee buren of collega's met dezelfde agenda. Praktisch, en er is geen thuisrelatie die eronder kan lijden.</li>
</ul>

<h2>Lastige combinaties</h2>
<ul>
  <li>Iemand die al jaren sport samen met iemand die net begint.</li>
  <li>Een stel waarvan er één het eigenlijk niet wil maar meedoet om de ander te steunen. Dat houdt zelden langer dan zes weken stand.</li>
  <li>Twee mensen met verschillende doelen, bijvoorbeeld herstel na een blessure naast willen afvallen.</li>
</ul>

<h2>Hoe je het uitprobeert</h2>
<p>Vraag of de kennismaking met zijn tweeën kan. In drie kwartier zie je meteen of het niveauverschil te overbruggen is, en de trainer zegt daar in de regel eerlijk iets over. Blijkt het niet te werken, dan is apart beginnen geen mislukking maar gewoon de betere opzet.</p>
"""),
]


def verhaal(a):
    inhoud = f"""
<main>
<section class="s-stukkop">
  <div class="s-hof s-pad">
    <span class="s-merkje">Verhaal</span>
    <h1>{html.escape(a['titel'])}</h1>
  </div>
</section>
<section class="s-lezen">
  <div class="s-hof s-pad">
    <img src="{a['beeld']}" alt="{html.escape(a['alt'])}" style="border-radius:26px;margin-bottom:30px" loading="lazy">
    {a['inhoud']}
    <p style="margin-top:2em"><a href="verhalen.html">Terug naar alle verhalen</a></p>
  </div>
</section>
</main>
"""
    return pagina(a["bestand"], a["titel"] + " | Thuis personal trainer", a["omschrijving"], inhoud, diepte=0)


def verhalenindex():
    kaarten = ""
    for a in VERHALEN:
        naam = os.path.basename(a["bestand"])
        kaarten += f"""
      <article class="s-stuk">
        <img src="{a['beeld']}" alt="{html.escape(a['alt'])}" loading="lazy">
        <div class="s-stuk__t">
          <h3><a href="{naam}">{html.escape(a['titel'])}</a></h3>
          <p>{html.escape(a['omschrijving'])}</p>
          <a class="s-stuk__meer" href="{naam}">Lees verder</a>
        </div>
      </article>"""
    inhoud = f"""
<main>
<section class="s-laag" style="padding-bottom:26px">
  <div class="s-hof">
    <span class="s-merkje">Vier stukken</span>
    <h1>Verhalen</h1>
    <p style="max-width:60ch">Over de week dat het niet lukt, wat je lichaam meldt, wanneer je er iets van ziet, en of je beter alleen of met iemand samen begint.</p>
  </div>
</section>
<section class="s-laag"><div class="s-hof"><div class="s-stukken">{kaarten}</div></div></section>
</main>
"""
    return pagina("verhalen.html", "Verhalen | Thuis personal trainer",
                  "Vier stukken over beginnen met trainen na een lange periode zonder beweging: gemiste weken, spierpijn, resultaat en samen trainen.",
                  inhoud, diepte=0)


gemaakt = []
gemaakt.append(pagina("index.html", "Thuis personal trainer | Beginnen als je al jaren niets doet",
    "Voor wie opnieuw begint: hoe de eerste acht weken eruitzien, welke drempels er echt toe doen en wat je allemaal niet hoeft te regelen.",
    home, extra_body=WIJZER_JS))
gemaakt.append(pagina("de-eerste-acht-weken.html", "De eerste acht weken | Thuis personal trainer",
    "Week voor week wat er gebeurt als je bij nul begint met een personal trainer aan huis, inclusief de week waarin de meeste mensen afhaken.", weken))
gemaakt.append(pagina("drempels.html", "Drempels | Thuis personal trainer",
    "De zes drempels die mensen werkelijk tegenhouden om te beginnen met trainen, en wat eraan te doen is.", drempels))
gemaakt.append(pagina("wat-je-niet-hoeft.html", "Wat je niet hoeft | Thuis personal trainer",
    "Eerst afvallen, sportkleding kopen, materiaal aanschaffen: zeven dingen die je kunt overslaan voordat je begint met trainen.", niethoeft))
gemaakt.append(pagina("aanbieders.html", "Aanbieders | Thuis personal trainer",
    "Drie aanbieders die aan huis komen, naast elkaar gezet, plus de vijf vragen die er echt toe doen als je bij nul begint.", aanbieders))
gemaakt.append(verhalenindex())
for a in VERHALEN:
    gemaakt.append(verhaal(a))

open(os.path.join(BASIS, "robots.txt"), "w", encoding="utf-8").write(
    f"User-agent: *\nAllow: /\n\nSitemap: {DOMEIN}/sitemap.xml\n")
urls = "".join(f"  <url><loc>{DOMEIN}/{'' if b=='index.html' else b[:-5]}</loc></url>\n" for b in gemaakt)
open(os.path.join(BASIS, "sitemap.xml"), "w", encoding="utf-8").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

pagina("404.html", "Pagina niet gevonden | Thuis personal trainer", "Deze pagina bestaat niet.", """
<main>
<section class="s-laag" style="padding-top:64px">
  <div class="s-hof s-pad" style="text-align:center">
    <span class="s-merkje">404</span>
    <h1>Deze pagina bestaat niet</h1>
    <p>Waarschijnlijk een oude link. Via het menu bovenaan kom je overal.</p>
    <div class="s-gaan-rij" style="justify-content:center"><a class="s-gaan" href="/">Naar de startpagina</a></div>
  </div>
</section>
</main>
""")

print(f"{len(gemaakt)} pagina's gebouwd")
