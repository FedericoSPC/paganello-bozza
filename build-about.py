# Genera site/about.html (EN) e site/it/about.html (IT): "About" / "Chi siamo".
# Uso: python3 build-about.py   (dalla cartella site)
# Struttura dal wireframe "Wireframe Paganello" su Claude (scheda About, copia in analisi/wireframe.html);
# testi da paganello.com (history, faq e home), dicembre 2026, accorciati e corretti.
# Genera anche faq.html e it/faq.html: le FAQ sono una pagina a sé, raggiungibile solo dal link nel footer.

from pathlib import Path

V = "20261222e"   # versione di CSS e JS: cambiala quando cambiano, così il browser li ricarica
SCHED = "https://schedule.paganello.com/"
NEWTAB = ' target="_blank" rel="noopener"'   # i link esterni (Schedule) si aprono in una nuova scheda
def ext(h): return NEWTAB if h.startswith("http") else ""
NAVH = ["2027.html", "rules.html", "teams.html", SCHED, "about.html"]
ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'

# Partner: logo, nome, link reale (dal sito attuale dove c'è). Nel CMS: una voce per partner.
PARTNERS = [
  ("comune-rimini.jpg", "Comune di Rimini", "https://www.comune.rimini.it/"),
  ("provincia-rimini.png", "Provincia di Rimini", "https://www.provincia.rimini.it/"),
  ("regione-er.png", "Regione Emilia-Romagna", "https://www.regione.emilia-romagna.it/"),
  ("visit-er.png", "Visit Emilia Romagna", "https://emiliaromagnaturismo.it/"),
  ("romagna-acque.png", "Romagna Acque", "https://www.romagnacque.it/"),
  ("generali.png", "Generali", "https://www.generali.it/"),
  ("rossopomodoro.png", "Rossopomodoro", "https://www.rossopomodoro.it/"),
  ("eurodisc.png", "Eurodisc", "https://www.eurodisc.biz/"),
  ("lsdf.png", "LSDF", "https://www.lsdf.it/"),
]
# Crew ipotetica (29 persone in 5 gruppi): nomi fittizi, ruoli da confermare. Nel CMS: una voce per persona con gruppo, ruolo e foto.
CREW = [
  ("studio", "Studio", "Studio", "Graphics and communication", "Grafica e comunicazione", [
    ("Giulia R.", "Creative direction", "Direzione creativa"), ("Marco T.", "Graphic design", "Grafica"), ("Sara B.", "Social media", "Social media"),
    ("Luca F.", "Photography", "Foto"), ("Elena M.", "Video", "Video"), ("Paolo C.", "Press office", "Ufficio stampa")]),
  ("village", "Village builders", "Cantiere", "Logistics and village build", "Logistica e montaggio villaggio", [
    ("Andrea V.", "Logistics lead", "Responsabile logistica"), ("Matteo G.", "Build lead", "Capo montaggio"), ("Davide P.", "Fields and signs", "Campi e segnaletica"),
    ("Simone L.", "Sound and power", "Audio e impianti"), ("Chiara D.", "Arena", "Arena"), ("Federica N.", "Safety", "Sicurezza"),
    ("Nicola S.", "Warehouse", "Magazzino"), ("Riccardo A.", "Transport", "Trasporti")]),
  ("galley", "Galley", "Cambusa", "Food and drink", "Cibo e bevande", [
    ("Francesca Z.", "Food and drink lead", "Responsabile cibo e bevande"), ("Lorenzo E.", "Kitchen", "Cucina"), ("Martina O.", "Bar", "Bar"),
    ("Alessio R.", "Team lunches", "Pranzi squadre"), ("Valentina C.", "Parties", "Feste"), ("Tommaso B.", "Green and waste", "Green e rifiuti")]),
  ("desk", "Tournament desk", "Direzione gara", "Registration and format", "Iscrizioni e format", [
    ("Stefano M.", "Tournament director", "Direttore del torneo"), ("Anna G.", "Registration", "Iscrizioni"), ("Irene F.", "Payments", "Pagamenti"),
    ("Michele T.", "Schedule and format", "Calendario e format"), ("Silvia P.", "Spirit and results", "Spirit e risultati")]),
  ("partners", "Partners &amp; prizes", "Partner e premi", "Sponsors and prizes", "Sponsor e premi", [
    ("Roberto L.", "Sponsorship lead", "Responsabile sponsor"), ("Camilla V.", "Partner relations", "Relazioni partner"),
    ("Giorgio D.", "Prizes and gadgets", "Premi e gadget"), ("Laura S.", "Hospitality", "Hospitality")]),
]
SOCIAL = [("Instagram", "https://www.instagram.com/paganello_beach_ultimate/"), ("Facebook", "https://www.facebook.com/paganello"),
          ("YouTube", "https://www.youtube.com/user/PaganelloOfficial"), ("X", "https://twitter.com/paganello")]

T = {
  "en": dict(
    lang="en", root="", title="About · Paganello",
    desc="Paganello, the first beach ultimate tournament in the world, on the beach in Rimini since 1991. History, crew, Green Paganello, FAQ, contacts and partners.",
    skip="Skip to content", mainnav="Main", menu="Menu",
    nav=["2027", "Rules &amp; format", "Teams", "Schedule", "About"], cta="Register your team", sched="Schedule",
    kicker="Rimini Beach · since 1991", h1="About",
    lead="The first beach ultimate tournament in the world, on the beach in Rimini every Easter since 1991.",
    sections="On this page",
    chips=[("story","History"),("crew","Crew"),("green","Green"),("contact","Contact"),("partners","Partners")],
    story_h="Since 1991 on the beach in Rimini", story_p="From a weekend among friends to the best-known beach ultimate tournament.",
    story=["Paganello, Paga to its fans, started as a weekend among friends on the beach in Rimini. It grew into the most prestigious tournament in beach ultimate: every Easter teams arrive from all over Europe, the USA, Canada and beyond.",
           "Paga is a tradition, a bit like Wimbledon for tennis players: if you love this sport, you have to play in Rimini at least once. Games against the best players in the world, half a kilometre of free beach given over to the disc, and parties until morning.",
           "Entry is free, for players and for anyone who comes to watch."],
    what_h="What happens on the beach",
    what=[("Beach ultimate","Five against five on a 75 × 25 metre field with two end zones. As in rugby, you score by catching the disc in the end zone, but you can’t run with it: you have ten seconds to throw, and there is almost no contact. There are no referees either: players call their own fouls, with respect for the rules and for the other team."),
          ("Freestyle","Acrobatics with the disc, alone, in pairs or in threes. As in gymnastics or figure skating, every routine is performed to music in front of a panel of judges and the crowd. A show, guaranteed."),
          ("Beyond the fields","The welcome party opens the weekend on Friday night, right on the beach. Then concerts, parties until morning and activities for children: anyone can try throwing a disc.")],
    stats=[("36","edition in 2027"),("6","divisions"),("166","teams"),("20+","nations")],
    honour="Roll of honour: the winners of every edition since 1991 are in Teams",
    crew_h="Crew", crew_p="The people who build Paganello every year.",
    crew_note="Hypothetical crew: names, roles and photos to be confirmed.", people="people",
    green_h="Green Paganello", green_p="Since 2008, the project to make the tournament fully sustainable, for the environment and for people. It improves every year.",
    green_t="A 166-team tournament without single-use plastic",
    green=[("Clean energy","All the power for Paganello comes from renewable sources, supplied through the Municipality of Rimini."),
           ("No disposable plastic","No plastic bottles, cups, plates or cutlery. Cutlery, cups and food containers are in Mater-Bi, a bioplastic made to biodegrade, and the game discs are made from an organic polymer."),
           ("Water without bottles","Refill your bottle at the drinking fountains of the Rimini lifeguards’ committee: no packaging to throw away, less water wasted."),
           ("Separate waste","Green Paganello works only if everyone does their part: on the beach, every bin has its colour.")],
    bins_h="Which bin?",
    bins=[("yellow","Yellow","plastic and aluminium: bottles, cans, tins"),("green","Green","glass only"),("brown","Brown","organic waste, food and Mater-Bi included")],
    faq_h="FAQ", faq_p="Dates and times refer to the 2027 edition.", faq_title="FAQ · Paganello", faq_desc="Frequently asked questions about Paganello: the event, the games, registration and payments.", faq_lead="Questions about the event, the games, registration and payments.",
    faq_all="All", search_l="Search a question", search_ph="Search a question…", faq_none="No question matches. Write to us: <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    cats=[("general","General"),("event","Event"),("play","Play"),("reg","Registration and payments")],
    faqs=[
      ("general","What is Paganello?","A big frisbee event with two competitions, the World Beach Ultimate Cup and the World Freestyle Challenge, and a rich social scene around them. Paganello is a BULA tournament (Beach Ultimate Lovers Association)."),
      ("general","When and where is it?","26–29 March 2027, Easter weekend, at Paga Village on Lungomare Murri in Rimini. Rimini is about 100 km from Bologna, 200 km from Venice and Florence. <a href='2027.html#travel'>Getting here</a>"),
      ("general","Who can play?","Teams in six divisions: Real Mixed, Loose Mixed, Open, Women, U20 and U15. The junior divisions have no gender restriction. No team? Come as a pick-up player."),
      ("general","What’s the weather like?","In April Rimini averages highs of about 16 °C and lows of about 7 °C, with around 50 mm of rain in the month. Bring layers for the evenings."),
      ("event","When and where do we arrive on Friday?","At the welcome party, right on the fields at Paga Village, from 20:00. The first round of spaghetti is served at 20:00."),
      ("event","Where do we get player cards and party tickets?","On Friday afternoon, during the welcome party, each captain collects everything for the team at the Paganello headquarters. The time is sent to captains a week before."),
      ("event","What time do games start on Saturday?","The first games are at 9:00. Not every team plays then: your first game may be a couple of hours later. The schedule is in <a href='https://schedule.paganello.com/' target='_blank' rel='noopener'>Schedule</a>."),
      ("event","Can we eat on the beach?","Lunch is included in every fee on all three days. Food and drink points on the beach take tickets for the rest."),
      ("event","What’s on the beach besides the fields?","A large food and drink tent, merchandise, a shelter tent on every field, a massage tent, first aid and stands for 1,000 people."),
      ("event","When does it end on Monday?","Finals run from 10:00 (U15) to 15:00 (Real Mixed), then the awards ceremony at 16:00. Times to be confirmed."),
      ("play","How big is the field?","75 × 25 metres, with 15-metre end zones."),
      ("play","How many players in a team?","Five on the field. A roster of at least ten is recommended."),
      ("play","Which shoes?","Most players play barefoot or in sand socks."),
      ("play","What is the mixed ratio?","Ratio rule B of the WFDF beach rules, “end zone decides”. <a href='rules.html#details'>How it works</a>"),
      ("play","Will I be exhausted on Monday afternoon?","Yes."),
      ("reg","How do we register?","Pre-registration is free and closes on 6 December. The selected teams list comes out on 13 December; the deposit, by 27 December, confirms your spot. <a href='2027.html#registration'>Registration and deadlines</a>"),
      ("reg","How much does it cost?","130 € per player, 100 € per junior player, 90 € for guests who don’t play. There is no team fee. <a href='2027.html#fees'>What the fee includes</a>"),
      ("reg","How do we pay?","By bank transfer, then send the receipt with the payment form. <a href='2027.html#payment'>Bank details and payment reference</a>"),
      ("reg","I don’t have a team. Can I play?","Yes, register as a pick-up player. <a href='rules.html#pickup'>Pick-up players</a>"),
    ],
    contact_h="Contact", contact_p="Write to the right address and you’ll get an answer sooner.",
    contacts=[("Registration and payments","Teams, pick-up, fees, freestyle",[("info@paganello.com","mailto:info@paganello.com")]),
              ("Hotels and lodging","B2 Event is the official agency",[("info@b2event.it","mailto:info@b2event.it"),("hotel@paganello.com","mailto:hotel@paganello.com")]),
              ("Sponsors and press","Partnerships, media, accreditation",[("info@paganello.com","mailto:info@paganello.com")])],
    contact_note="Dedicated addresses for sponsors, press and other topics will be added after review.",
    social_h="Follow Paganello",
    partners_h="Partners", partners_p="The institutions and companies that support Paganello.",
    sponsor_t="Would you like to support Paganello?", sponsor_a="Become a sponsor",
    end_p="Questions about Paganello? <a href='mailto:info@paganello.com'>info@paganello.com</a>", end_a="Go to Paganello 2027",
    foot_t="The tournament", foot_i="Info", foot_w="Write to us", foot_links=["FAQ","Getting here","Food and accommodation","Contact","Press"],
    foot_s1="Registration, teams and organisation", foot_s2="Partner hotels", privacy="Privacy and cookies", langnav="Language",
    credits="© Paganello · Design draft, December 2026. Forms and links not yet connected. Texts from paganello.com; photos: Paganello.",
    dock_open=("Closes 6 Dec","no deposit"), dock_closed=("26–29 March","Rimini Beach"),
  ),
  "it": dict(
    lang="it", root="../", title="Chi siamo · Paganello",
    desc="Paganello, il primo torneo di beach ultimate al mondo, sulla spiaggia di Rimini dal 1991. Storia, crew, Green Paganello, FAQ, contatti e partner.",
    skip="Vai al contenuto", mainnav="Principale", menu="Menu",
    nav=["2027", "Regole e formato", "Squadre", "Schedule", "Chi siamo"], cta="Iscrivi la squadra", sched="Schedule",
    kicker="Rimini Beach · dal 1991", h1="Chi siamo",
    lead="Il primo torneo di beach ultimate al mondo, sulla spiaggia di Rimini ogni Pasqua dal 1991.",
    sections="In questa pagina",
    chips=[("story","Storia"),("crew","Crew"),("green","Green"),("contact","Contatti"),("partners","Partner")],
    story_h="Dal 1991 sulla spiaggia di Rimini", story_p="Da un weekend tra amici al torneo di beach ultimate più conosciuto.",
    story=["Il Paganello, per gli appassionati il Paga, è nato come un weekend tra amici sulla spiaggia di Rimini. È diventato il torneo più prestigioso del beach ultimate: ogni Pasqua arrivano squadre da tutta Europa, dagli Stati Uniti, dal Canada e da più lontano.",
           "Il Paga è una tradizione, un po’ come Wimbledon per chi gioca a tennis: se ami questo sport, a Rimini devi venirci almeno una volta. Partite contro i giocatori più forti del mondo, mezzo chilometro di spiaggia libera dedicato al disco e feste fino al mattino.",
           "L’ingresso è gratuito, per chi gioca e per chi viene a guardare."],
    what_h="Cosa succede in spiaggia",
    what=[("Beach ultimate","Cinque contro cinque su un campo di 75 × 25 metri con due end zone. Come nel rugby si segna prendendo il disco nella end zone, ma non si può correre con il disco in mano: hai dieci secondi per lanciarlo e il contatto fisico è quasi assente. E non ci sono arbitri: i falli li chiamano i giocatori, nel rispetto delle regole e degli avversari."),
          ("Freestyle","Acrobazie con il disco, da soli, in coppia o in tre. Come nella ginnastica o nel pattinaggio artistico, ogni esercizio si esegue a ritmo di musica davanti a una giuria e al pubblico. Spettacolo garantito."),
          ("Oltre i campi","Il welcome party apre il weekend il venerdì sera, direttamente in spiaggia. Poi concerti, feste fino al mattino e attività per i bambini: chiunque può provare a lanciare un disco.")],
    stats=[("36","edizione nel 2027"),("6","divisioni"),("166","squadre"),("20+","nazioni")],
    honour="Albo d’oro: i vincitori di ogni edizione dal 1991 sono in Squadre",
    crew_h="Crew", crew_p="Le persone che costruiscono il Paganello ogni anno.",
    crew_note="Crew ipotetica: nomi, ruoli e foto da confermare.", people="persone",
    green_h="Green Paganello", green_p="Dal 2008, il progetto per rendere il torneo del tutto sostenibile, per l’ambiente e per le persone. Migliora ogni anno.",
    green_t="Un torneo da 166 squadre senza plastica monouso",
    green=[("Energia pulita","Tutta l’energia del Paganello viene da fonti rinnovabili, fornita tramite il Comune di Rimini."),
           ("Niente plastica usa e getta","Niente bottiglie, bicchieri, piatti o posate di plastica. Posate, bicchieri e contenitori sono in Mater-Bi, una bioplastica pensata per biodegradarsi, e i dischi da gioco sono in polimero organico."),
           ("Acqua senza bottiglie","Riempi la borraccia alle fontanelle del Comitato bagnini di Rimini: niente imballaggi da buttare, meno acqua sprecata."),
           ("Raccolta differenziata","Green Paganello funziona solo se ognuno fa la sua parte: in spiaggia ogni bidone ha il suo colore.")],
    bins_h="Quale bidone?",
    bins=[("yellow","Giallo","plastica e alluminio: bottiglie, lattine, barattoli"),("green","Verde","solo vetro"),("brown","Marrone","organico, cibo e Mater-Bi compresi")],
    faq_h="FAQ", faq_p="Date e orari si riferiscono all’edizione 2027.", faq_title="FAQ · Paganello", faq_desc="Domande frequenti sul Paganello: l’evento, il gioco, iscrizioni e pagamenti.", faq_lead="Domande sull’evento, sul gioco, su iscrizioni e pagamenti.",
    faq_all="Tutte", search_l="Cerca una domanda", search_ph="Cerca una domanda…", faq_none="Nessuna domanda trovata. Scrivici: <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    cats=[("general","Generale"),("event","Evento"),("play","Gioco"),("reg","Iscrizioni e pagamenti")],
    faqs=[
      ("general","Che cos’è il Paganello?","Un grande evento di frisbee con due competizioni, la World Beach Ultimate Cup e la World Freestyle Challenge, e tanta vita sociale intorno. Il Paganello è un torneo BULA (Beach Ultimate Lovers Association)."),
      ("general","Quando e dove?","26–29 marzo 2027, il weekend di Pasqua, al Paga Village sul Lungomare Murri a Rimini. Rimini è a circa 100 km da Bologna, 200 da Venezia e Firenze. <a href='2027.html#travel'>Come arrivare</a>"),
      ("general","Chi può giocare?","Squadre in sei divisioni: Real Mixed, Loose Mixed, Open, Women, U20 e U15. Le divisioni junior non hanno vincoli di genere. Senza squadra? Vieni come giocatore pick-up."),
      ("general","Che tempo fa?","Ad aprile a Rimini le massime medie sono di circa 16 °C e le minime di circa 7 °C, con circa 50 mm di pioggia nel mese. Porta qualcosa di caldo per la sera."),
      ("event","Quando e dove arriviamo venerdì?","Al welcome party, direttamente sui campi del Paga Village, dalle 20:00. Il primo giro di spaghetti è alle 20:00."),
      ("event","Dove si ritirano tessere e biglietti delle feste?","Venerdì pomeriggio, durante il welcome party, ogni capitano ritira tutto per la squadra al quartier generale del Paganello. L’orario arriva ai capitani una settimana prima."),
      ("event","A che ora si inizia sabato?","Le prime partite sono alle 9:00. Non tutte le squadre giocano a quell’ora: la tua prima partita può essere un paio d’ore dopo. Il calendario è in <a href='https://schedule.paganello.com/' target='_blank' rel='noopener'>Schedule</a>."),
      ("event","Si mangia in spiaggia?","Il pranzo è compreso in ogni quota per tutti e tre i giorni. Per il resto, i punti cibo e bevande in spiaggia funzionano a ticket."),
      ("event","Cosa c’è in spiaggia oltre ai campi?","Un grande tendone per cibo e bevande, il merchandising, un gazebo su ogni campo, la tenda dei massaggi, il primo soccorso e tribune da 1.000 posti."),
      ("event","Quando finisce lunedì?","Le finali vanno dalle 10:00 (U15) alle 15:00 (Real Mixed), poi la premiazione alle 16:00. Orari da confermare."),
      ("play","Quanto è grande il campo?","75 × 25 metri, con end zone da 15 metri."),
      ("play","Quanti giocatori in una squadra?","Cinque in campo. Si consiglia una rosa di almeno dieci."),
      ("play","Che scarpe usare?","Quasi tutti giocano scalzi o con le calze da sabbia."),
      ("play","Qual è il rapporto nel mixed?","La ratio rule B delle regole beach WFDF, “decide la end zone”. <a href='rules.html#details'>Come funziona</a>"),
      ("play","Lunedì pomeriggio sarò distrutto?","Sì."),
      ("reg","Come ci iscriviamo?","La pre-iscrizione è gratuita e chiude il 6 dicembre. La lista delle squadre selezionate esce il 13 dicembre; la caparra, entro il 27 dicembre, conferma il posto. <a href='2027.html#registration'>Iscrizione e scadenze</a>"),
      ("reg","Quanto costa?","130 € a giocatore, 100 € a giocatore junior, 90 € per gli accompagnatori che non giocano. Nessuna quota squadra. <a href='2027.html#fees'>Cosa comprende la quota</a>"),
      ("reg","Come si paga?","Con bonifico, poi si invia la ricevuta con il modulo di pagamento. <a href='2027.html#payment'>Dati bancari e causale</a>"),
      ("reg","Non ho una squadra. Posso giocare?","Sì, iscriviti come giocatore pick-up. <a href='rules.html#pickup'>Giocatori pick-up</a>"),
    ],
    contact_h="Contatti", contact_p="Scrivi all’indirizzo giusto e avrai una risposta prima.",
    contacts=[("Iscrizioni e pagamenti","Squadre, pick-up, quote, freestyle",[("info@paganello.com","mailto:info@paganello.com")]),
              ("Hotel e alloggi","B2 Event è l’agenzia ufficiale",[("info@b2event.it","mailto:info@b2event.it"),("hotel@paganello.com","mailto:hotel@paganello.com")]),
              ("Sponsor e stampa","Collaborazioni, media, accrediti",[("info@paganello.com","mailto:info@paganello.com")])],
    contact_note="Gli indirizzi dedicati a sponsor, stampa e altri temi si aggiungono dopo la revisione.",
    social_h="Segui il Paganello",
    partners_h="Partner", partners_p="Le istituzioni e le aziende che sostengono il Paganello.",
    sponsor_t="Vuoi sostenere il Paganello?", sponsor_a="Diventa sponsor",
    end_p="Domande sul Paganello? <a href='mailto:info@paganello.com'>info@paganello.com</a>", end_a="Vai a Paganello 2027",
    foot_t="Il torneo", foot_i="Info", foot_w="Scrivici", foot_links=["FAQ","Come arrivare","Cibo e alloggio","Contatti","Stampa"],
    foot_s1="Iscrizioni, squadre e organizzazione", foot_s2="Hotel convenzionati", privacy="Privacy e cookie", langnav="Lingua",
    credits="© Paganello · Bozza di design, dicembre 2026. Moduli e link non ancora collegati. Testi da paganello.com; foto: Paganello.",
    dock_open=("Chiude il 6 dic","senza caparra"), dock_closed=("26–29 marzo","Rimini Beach"),
  ),
}


ABOUT = r'''<main id="contenuto">

<!-- 1 · Testata -->
<section class="ed-head rf-head" aria-labelledby="ab-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["kicker"]}</p>
      <h1 id="ab-title">{t["h1"]}</h1>
      <p class="rf-lead">{t["lead"]}</p>
    </div>
    <img class="rf-head__ill" src="{r}img/figma/naive-rana.svg" alt="" width="150" height="129">
  </div>
</section>

<!-- Barra delle sezioni: fissa sotto la nav. Ogni sezione può diventare una sottopagina se cresce -->
<nav class="ed-sub" aria-label="{t["sections"]}" data-subnav>
  <ul>
{chips}
  </ul>
</nav>

<!-- 2 · Storia: testo e numeri chiave; l'albo d'oro resta in Squadre -->
<section class="ed-sec" id="story" aria-labelledby="h-story">
  <div class="ed-sec__head">
    <h2 id="h-story">{t["story_h"]}</h2>
    <p>{t["story_p"]}</p>
  </div>
  <div class="ab-story">
    <div class="ab-story__text">
{story}
      <p class="ab-story__link"><a class="link" href="teams.html#yalbo">{t["honour"]} {ARROW}</a></p>
    </div>
    <ul class="ab-stats">
{stats}
    </ul>
  </div>
  <!-- Le due discipline e il resto del Paganello (testi dalla vecchia pagina "What is Paganello") -->
  <div class="ab-what">
    <h3>{t["what_h"]}</h3>
    <ul class="ab-what__list">
{what}
    </ul>
  </div>
</section>

<!-- 3 · Crew: dal CMS, raggruppata per squadra di lavoro. Per ora crew ipotetica -->
<section class="ed-sec" id="crew" aria-labelledby="h-crew">
  <div class="ed-sec__head">
    <h2 id="h-crew">{t["crew_h"]}</h2>
    <p>{t["crew_p"]}</p>
  </div>
  <p class="ab-crew__note">{t["crew_note"]}</p>
{crew}
</section>

<!-- 4 · Green Paganello: la card della home rimanda qui -->
<section class="ed-sec" id="green" aria-labelledby="h-green">
  <div class="ed-sec__head">
    <h2 id="h-green">{t["green_h"]}</h2>
    <p>{t["green_p"]}</p>
  </div>
  <article class="green ab-green">
    <div class="ab-green__head">
      <img class="green__logo" src="{r}img/figma/logo-green.svg" alt="Green Paganello" width="141" height="56">
      <h3>{t["green_t"]}</h3>
    </div>
    <ul class="ab-green__list">
{green}
    </ul>
    <div class="ab-bins">
      <h4>{t["bins_h"]}</h4>
      <ul>
{bins}
      </ul>
    </div>
  </article>
</section>

<!-- 6 · Contatti per tema, al posto del modulo ripetuto in ogni pagina -->
<section class="ed-sec" id="contact" aria-labelledby="h-contact">
  <div class="ed-sec__head">
    <h2 id="h-contact">{t["contact_h"]}</h2>
    <p>{t["contact_p"]}</p>
  </div>
  <ul class="ab-contacts">
{contacts}
  </ul>
  <p class="ab-contacts__note">{t["contact_note"]}</p>
  <div class="ab-social">
    <h3>{t["social_h"]}</h3>
    <ul>{social}</ul>
  </div>
</section>

<!-- 7 · Partner: loghi con link reali, più "diventa sponsor" -->
<section class="ed-sec" id="partners" aria-labelledby="h-partners">
  <div class="ed-sec__head">
    <h2 id="h-partners">{t["partners_h"]}</h2>
    <p>{t["partners_p"]}</p>
  </div>
  <ul class="ab-logos">
{partners}
  </ul>
  <div class="ab-sponsor">
    <p>{t["sponsor_t"]}</p>
    <a class="btn btn--line" href="mailto:info@paganello.com">{t["sponsor_a"]}</a>
  </div>
</section>

<section class="ed-end" aria-label="{t["contact_h"]}">
  <p>{t["end_p"]}</p>
  <a class="link" href="2027.html">{t["end_a"]} {ARROW}</a>
</section>

'''

FAQ = r'''<main id="contenuto">

<!-- 1 · Testata -->
<section class="ed-head rf-head ab-faqhead" aria-labelledby="faq-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["faq_p"]}</p>
      <h1 id="faq-title">FAQ</h1>
      <p class="rf-lead">{t["faq_lead"]}</p>
    </div>
    <img class="rf-head__ill" src="{r}img/figma/naive-pesce-palla.svg" alt="" width="160" height="130">
  </div>
</section>

<!-- 2 · Domande: filtri per categoria e ricerca; le risposte con date leggono i dati dell'edizione -->
<section class="ed-sec ab-faqpage" aria-label="FAQ">
  <div class="ab-faq" data-faq>
    <div class="ab-faq__tools">
      <div class="ab-faq__filters" role="group" aria-label="FAQ">{filters}</div>
      <label class="ab-faq__search">
        <span class="sr">{t["search_l"]}</span>
        {SEARCH}
        <input type="search" placeholder="{t["search_ph"]}" autocomplete="off" data-faq-search>
      </label>
    </div>
    <div class="rf-accs ab-faq__list">
{faqs}
    </div>
    <p class="ab-faq__none" data-faq-none hidden>{t["faq_none"]}</p>
  </div>
</section>

<section class="ed-end" aria-label="{t["contact_h"]}">
  <p>{t["end_p"]}</p>
  <a class="link" href="about.html#contact">{t["contact_h"]} {ARROW}</a>
</section>

'''

AC = ' aria-current="page"'
FOOTH = ["faq.html", "#", "#", "about.html#contact", "#"]   # FAQ: pagina a sé, solo dal footer; Contatti in About; Press: pagina pianificata, non ancora costruita

def page(k, kind):
    t = T[k]; r = t["root"]
    cur = 4 if kind == "about" else -1   # la pagina FAQ non ha voce di menu
    navlinks = "\n".join(f'      <a href="{NAVH[i]}"{ext(NAVH[i])}{AC if i == cur else ""}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    menulinks = "".join(f'<a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    chips = "\n".join(f'      <li><a href="#{a}">{b}</a></li>' for a, b in t["chips"])
    story = "\n".join(f"      <p>{p}</p>" for p in t["story"])
    stats = "\n".join(f'      <li class="rf-stat"><strong>{v}</strong><span>{l}</span></li>' for v, l in t["stats"])
    green = "\n".join(f'      <li><h4>{h}</h4><p>{p}</p></li>' for h, p in t["green"])
    what = "\n".join(f'      <li><h4>{h}</h4><p>{p}</p></li>' for h, p in t["what"])
    bins = "\n".join(f'        <li><span class="ab-bin ab-bin--{c}" aria-hidden="true"></span><strong>{n}</strong> <span>{d}</span></li>' for c, n, d in t["bins"])
    filters = f'<button type="button" aria-pressed="true" data-cat="all">{t["faq_all"]}</button>' + "".join(
        f'<button type="button" aria-pressed="false" data-cat="{c}">{l}</button>' for c, l in t["cats"])
    faqs = "\n".join(f'    <details class="rf-acc" data-cat="{c}"><summary>{q}</summary><p>{a}</p></details>' for c, q, a in t["faqs"])
    def contact(c):
        h, sub, mails = c
        links = "".join(f'<a class="ab-contact__mail" href="{href}">{m}</a>' for m, href in mails)
        return f'      <li class="ab-contact"><h3>{h}</h3><p>{sub}</p>{links}</li>'
    contacts = "\n".join(contact(c) for c in t["contacts"])
    social = "".join(f'<li><a class="btn btn--line btn--sm" href="{h}">{n}</a></li>' for n, h in SOCIAL)
    partners = "\n".join(f'      <li><a href="{h}" rel="noopener"><img src="{r}img/partner/{f}" alt="{n}" loading="lazy"></a></li>' for f, n, h in PARTNERS)
    tlinks = "".join(f'<li><a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a></li>' for i, n in enumerate(t["nav"]))
    flinks = "".join(f'<li><a href="{FOOTH[i]}">{x}</a></li>' for i, x in enumerate(t["foot_links"]))
    fn = kind + ".html"
    it_href = "it/" + fn if k == "en" else fn
    en_href = fn if k == "en" else "../" + fn
    title = t["title"] if kind == "about" else t["faq_title"]
    desc = t["desc"] if kind == "about" else t["faq_desc"]
    def person(p):
        name, en, it = p
        ini = "".join(w[0] for w in name.replace(".", "").split())
        return f'      <li class="ab-person"><span class="ab-person__pic" aria-hidden="true">{ini}</span><strong>{name}</strong><span>{en if k == "en" else it}</span></li>'
    def group(g):
        gid, en, it, den, dit, people = g
        return (f'  <div class="ab-team" id="crew-{gid}">\n    <div class="ab-team__head"><h3>{en if k == "en" else it}</h3><p>{den if k == "en" else dit} · {len(people)} {t["people"]}</p></div>\n'
                f'    <ul class="ab-people">\n' + "\n".join(person(p) for p in people) + '\n    </ul>\n  </div>')
    crew = "\n".join(group(g) for g in CREW)
    # Il corpo della pagina (ABOUT o FAQ, più in alto) è un modello con i campi {…}: qui si riempie con le variabili di questa funzione
    body = eval('f' + repr(ABOUT if kind == "about" else FAQ))
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}" data-registrations="open">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#EAF4F7">
<link rel="preload" href="{r}fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}fonts/hanken-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<!-- Bozza: niente indicizzazione. Al lancio togliere robots e rimettere gli hreflang con gli indirizzi veri -->
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="{r}css/style.css?v={V}">
<link rel="stylesheet" href="{r}css/edition.css?v={V}">
<link rel="stylesheet" href="{r}css/rules.css?v={V}">
<link rel="stylesheet" href="{r}css/about.css?v={V}">
<script src="{r}js/phase.js?v={V}"></script>
</head>
<body>
<!-- Generato da build-about.py: modifica i testi lì, non qui -->

<a class="skip" href="#contenuto">{t["skip"]}</a>

<header class="nav" data-nav>
  <div class="nav__bar">
    <a class="nav__logo" href="index.html" aria-label="Paganello, home">
      <img src="{r}img/figma/logo-sole-nav.svg" alt="" width="32" height="30">
    </a>
    <nav class="nav__links" aria-label="{t["mainnav"]}">
{navlinks}
    </nav>
    <div class="nav__tools">
      <a class="btn btn--sm" href="https://forms.gle/" data-main-cta>{t["cta"]}</a>
      <button class="nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>
        <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 8h16M4 16h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        <span class="sr">{t["menu"]}</span>
      </button>
    </div>
  </div>
  <div class="menu" id="menu" hidden>
    {menulinks}<a class="btn menu__cta" href="https://forms.gle/" data-main-cta>{t["cta"]}</a>
  </div>
</header>

{body}</main>

<footer class="foot">
  <img class="foot__bg" src="{r}img/footer.webp" alt="" width="2000" height="1333" loading="lazy">
  <div class="foot__panel">
    <div class="foot__cols">
      <div class="foot__col">
        <h2>{t["foot_t"]}</h2>
        <ul>{tlinks}</ul>
      </div>
      <div class="foot__col">
        <h2>{t["foot_i"]}</h2>
        <ul>{flinks}</ul>
      </div>
      <div class="foot__col foot__col--wide">
        <h2>{t["foot_w"]}</h2>
        <p><a class="foot__mail" href="mailto:info@paganello.com">info@paganello.com</a></p>
        <p class="foot__small">{t["foot_s1"]}</p>
        <p><a class="foot__mail" href="mailto:hotel@paganello.com">hotel@paganello.com</a></p>
        <p class="foot__small">{t["foot_s2"]}</p>
      </div>
    </div>
    <div class="foot__legal">
      <div class="foot__left">
        <ul><li><a href="#">{t["privacy"]}</a></li></ul>
        <nav class="lang" aria-label="{t["langnav"]}">
          <a href="{it_href}" lang="it" hreflang="it"{AC if k == "it" else ""}>IT<span class="sr"> · Italiano</span></a>
          <a href="{en_href}" lang="en" hreflang="en"{AC if k == "en" else ""}>EN<span class="sr"> · English</span></a>
        </nav>
      </div>
      <ul class="foot__social"><li><a href="#">Instagram</a></li><li><a href="#">Facebook</a></li><li><a href="#">YouTube</a></li></ul>
    </div>
  </div>
  <div class="foot__base">
    <p class="foot__credits">{t["credits"]}</p>
    <p class="foot__word">
      <img src="{r}img/figma/logo-sole-bianco.svg" alt="" width="56" height="52">
      <img src="{r}img/figma/logo-scritta-bianca.svg" alt="Paganello" width="147" height="26">
    </p>
  </div>
</footer>

<div class="dock" data-dock>
  <p data-phase="open"><strong>{t["dock_open"][0]}</strong> · {t["dock_open"][1]}</p>
  <p data-phase="closed"><strong>{t["dock_closed"][0]}</strong> · {t["dock_closed"][1]}</p>
  <a class="btn btn--sm" href="https://forms.gle/" data-main-cta>{t["cta"]}</a>
</div>

<script src="{r}js/main.js?v={V}" defer></script>
<script src="{r}js/edition.js?v={V}" defer></script>
<script src="{r}js/about.js?v={V}" defer></script>
</body>
</html>
'''

here = Path(__file__).parent
for kind in ("about", "faq"):
    (here / f"{kind}.html").write_text(page("en", kind), encoding="utf-8")
    (here / "it" / f"{kind}.html").write_text(page("it", kind), encoding="utf-8")
print("ok: about.html, faq.html (EN e IT)")
