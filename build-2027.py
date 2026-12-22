# Genera site/2027.html (EN) e site/it/2027.html (IT) da un solo modello, così le due lingue restano uguali.
# Uso: python3 build-2027.py   (dalla cartella site)
# Testi presi da paganello.com (registration, fees-and-deadline, rules-format, faq), dicembre 2026.

from pathlib import Path

T = {
  "en": dict(
    lang="en", root="", other="it/2027.html", title="Paganello 2027 · Edition, fees and registration",
    desc="Paganello 2027, XXXVI edition: 26–29 March 2027 on Rimini Beach. Divisions and team slots, fees, registration deadlines, payment, food and lodging, how to get here and the programme.",
    skip="Skip to content", mainnav="Main", menu="Menu",
    nav=["2027", "Rules &amp; format", "Teams", "Schedule", "About"], cta="Register your team", sched="Schedule",
    kicker="See you on the Beach!", edition="XXXVI Edition", easter="Easter 2027", dates="26–29 March 2027", place="Rimini Beach",
    h1="Paganello 2027", where="Paga Village · Lungomare Murri, Parco del Mare, Rimini",
    theme="Theme of the edition: it’s a secret, for now",
    status_label="Where we are", sections_label="On this page",
    chips=[("divisions","Divisions"),("fees","Fees"),("registration","Registration"),("payment","Payment"),("stay","Food and lodging"),("travel","Getting here"),("programme","Event schedule"),("volunteers","Volunteers")],
    div_h="Divisions and team slots", div_p="166 team slots in six divisions. Every division plays WFDF 5-on-5 beach ultimate, games to 13 with a 50-minute cap.",
    divs=[("Real Mixed","48","2–3 women on the line"),("Loose Mixed","24","1–2 women on the line"),("Open","32","Open division"),("Women","32","Women’s division"),("U20","16","Junior, no gender restriction"),("U15","14","Junior, no gender restriction")],
    teams="teams", div_link="Rules and format of each division",
    fee_h="Fees", fees=[("130 €","Player","Real Mixed, Loose Mixed, Open, Women"),("100 €","Junior player","U20 and U15"),("90 €","Guest","Not playing, joins the party")],
    noteam="No team fee", incl_h="Every fee includes",
    incl=["Three days of tournament","Welcome party with free wine, pasta and saraghine","Italian aperitivo on the beach on Saturday","Closing costume party on Sunday night","Paganello gadget","Lunch on all three days","Physiotherapists and doctors","The Arena, Paganello’s main stage"],
    reg_h="Registration and deadlines", reg_p="Pre-registration is free. The organisation then picks the teams and publishes the list; the deposit confirms your spot.",
    steps=[("2026-10-30","30 Oct","Pre-registration opens","No deposit"),("2026-12-06","6 Dec","Pre-registration closes","No payment yet"),("2026-12-13","13 Dec","Selected teams list","Check your email"),("2026-12-27","27 Dec","Deposit","Confirms the spot, not refundable"),("2027-02-01","1 Feb","Balance","Final payment deadline")],
    now="Now", reg_note="Google Form · no deposit until 6 December", pickup="No team? Register as a pick-up player",
    status={"before":"Pre-registration opens on 30 October","pre":"Pre-registration is open until 6 December, with no deposit","wait":"Pre-registration is closed. The selected teams list comes out on 13 December","deposit":"Selected teams: the deposit is due by 27 December","balance":"Spot confirmed: the balance is due by 1 February","done":"Registration is closed. See you on the beach on 26 March"},
    pay_h="Payment", pay_p="By bank transfer. Once it’s done, send the receipt with the payment form.",
    holder="Account holder", iban="IBAN", bic="BIC / SWIFT", address="Address", copy="Copy", copied="Copied",
    ref_h="Payment reference", ref_p="Write it exactly like this, so we can match your transfer.",
    team_ph="Your team name", team_l="Team name", div_l="Division", kind_l="Payment", kinds=[("DEPOSIT","Deposit"),("FULL FEE","Full fee")],
    billing="Billing form", receipt="Send the receipt", other_pay="Other ways to pay: write to info@paganello.com",
    stay_h="Food and lodging",
    lodge_h="Lodging", lodge_p="The official tournament accommodation is managed by B2 Event, an external agency. Book early: rooms near the beach go fast at Easter.",
    lodge_a="See the accommodation options", lodge_m="Questions about hotels: info@b2event.it",
    food_h="Food", food_p="Lunch is included on all three days: pasta and Italian sweets. Vegan or vegetarian? Tell us when you register.",
    travel_h="Getting here", travel_p="Paga Village is on the beach at Lungomare Murri, in front of Piazzale Alberto Marvelli, about 1 km east of Rimini station as the crow flies.",
    map_title="Paganello map: Paga Village, fields, parties and how to get here", map_link="Open the map in Google Maps",
    route_t="From the station: about 25 minutes on foot, or bus 11",
    modes=[("train","Train","From Bologna about 1 hour (around 12 €), from Milan about 3 hours (around 30 €), from Rome about 4 hours (around 50 €, usually changing in Bologna). From Rimini station walk towards the sea and then along the seafront to Piazzale Marvelli: about 2 km, 25 minutes."),
           ("bus","Bus 11","Bus 11 towards Riccione stops in front of the station; pay with a contactless card. Get off at stop 12 and walk towards the sea. About 10 minutes."),
           ("car","Car","Leave the A14 motorway at Rimini Sud and follow the signs for Mare. At the seafront head north along Viale Regina Elena to Piazzale Marvelli."),
           ("plane","Plane","Rimini Federico Fellini airport is about 5 km away. Bologna is the nearest big airport: bus to Bologna station (about 30 minutes), then the train to Rimini (about 1 hour). Milan, Ancona, Venice and Rome also work.")],
    prog_h="Event schedule", prog_p="Based on the 2026 schedule: names and times for 2027 are still to be confirmed.",
    days=[("Friday","26 March",[
            ("20:00–00:00","Welcome party","Paga Village","DJ Dedevil","Spaghetti, sardoncini (small oily fish) and wine"),
            ("21:45–02:00","The party goes on","Main tent","DJ Muna",None)]),
          ("Saturday","27 March",[
            ("9:00–20:00","World Beach Ultimate Cup",None,None,None),
            ("11:30–13:30","World Freestyle Challenge","Sea shore",None,None),
            ("18:30–20:30","Showgame for Galo","Arena","Cota Bronx vs Cota Viet",None),
            ("18:30–20:30","Paga aperitivo","Paga Village","The Moses, live band",None)]),
          ("Sunday","28 March",[
            ("9:00–19:00","Beach ultimate semi-finals",None,None,None),
            ("11:30–13:30","World Freestyle Challenge finals","Sea shore",None,None),
            ("15:00–18:00","Traditional wooden games for everyone",None,"Ludobus Scombussolo",None),
            ("18:00–19:30","Golden hour",None,"Blitz, live band",None),
            ("22:30–late","Conspiracy party","Coconuts disco, Viale Cristoforo Colombo 7, Rimini","Main room: DJ Pigi · Saletta: player DJs · Garden: DJ Lollo","The final party at Paganello means one thing: costume party. The best costume wins a free ticket to next year’s edition.")]),
          ("Monday","29 March",[
            ("11:00–15:00","Traditional wooden games for everyone",None,"Ludobus Scombussolo",None),
            ("11:30–13:30","Freestyle","Sea shore",None,None)])],
    finals_h="Beach ultimate finals", finals=[("10:00","U15"),("11:00","U20"),("12:00","Loose Mixed"),("13:00","Women"),("14:00","Open"),("15:00","Real Mixed"),("16:00","Awards ceremony")],
    vol_h="Volunteers", vol_p="Help us build Paganello: on the beach, in the kitchen, at the tournament desk.",
    vol_card="Become a volunteer", vol_text="Applications open with the call for this edition. The application form will be here.", vol_a="Apply",
    vol_note="The volunteer programme doesn’t run every year: it is confirmed edition by edition. For 2027: to be confirmed.",
    end_p="The official 2027 team list goes up in Teams before the tournament; games, results and live streams are in Schedule during the tournament.",
    end_a="Teams of past editions",
    foot_t="The tournament", foot_i="Info", foot_w="Write to us", foot_links=["FAQ","Getting here","Food and accommodation","Contact","Press"],
    foot_s1="Registration, teams and organisation", foot_s2="Partner hotels", privacy="Privacy and cookies", langnav="Language",
    credits="© Paganello · Design draft, December 2026. Forms and links not yet connected. Texts from paganello.com; photos: Paganello.",
    dock_open=("Closes 6 Dec","no deposit"), dock_closed=("26–29 March","Rimini Beach"),
  ),
  "it": dict(
    lang="it", root="../", other="../2027.html", title="Paganello 2027 · Edizione, quote e iscrizioni",
    desc="Paganello 2027, XXXVI edizione: 26–29 marzo 2027 sulla spiaggia di Rimini. Divisioni e posti, quote, scadenze, pagamento, alloggio e cibo, come arrivare e programma.",
    skip="Vai al contenuto", mainnav="Principale", menu="Menu",
    nav=["2027", "Regole e formato", "Squadre", "Schedule", "Chi siamo"], cta="Iscrivi la squadra", sched="Schedule",
    kicker="Ci vediamo in spiaggia!", edition="XXXVI edizione", easter="Pasqua 2027", dates="26–29 marzo 2027", place="Rimini Beach",
    h1="Paganello 2027", where="Paga Village · Lungomare Murri, Parco del Mare, Rimini",
    theme="Tema dell’edizione: per ora è un segreto",
    status_label="A che punto siamo", sections_label="In questa pagina",
    chips=[("divisions","Divisioni"),("fees","Quote"),("registration","Iscrizione"),("payment","Pagamento"),("stay","Alloggio e cibo"),("travel","Come arrivare"),("programme","Programma dell’evento"),("volunteers","Volontari")],
    div_h="Divisioni e posti", div_p="166 posti squadra in sei divisioni. Si gioca beach ultimate WFDF 5 contro 5, partite a 13 punti con limite di 50 minuti.",
    divs=[("Real Mixed","48","2–3 donne in campo"),("Loose Mixed","24","1–2 donne in campo"),("Open","32","Divisione open"),("Women","32","Divisione femminile"),("U20","16","Junior, senza vincoli di genere"),("U15","14","Junior, senza vincoli di genere")],
    teams="squadre", div_link="Regole e formato di ogni divisione",
    fee_h="Quote", fees=[("130 €","Giocatore","Real Mixed, Loose Mixed, Open, Women"),("100 €","Giocatore junior","U20 e U15"),("90 €","Accompagnatore","Non gioca, partecipa alle feste")],
    noteam="Nessuna quota squadra", incl_h="Ogni quota comprende",
    incl=["Tre giorni di torneo","Welcome party con vino, pasta e saraghine offerti","Aperitivo italiano in spiaggia il sabato","Festa di chiusura in maschera la domenica sera","Gadget del Paganello","Pranzo per tutti e tre i giorni","Fisioterapisti e medici","L’Arena, il palco principale del Paganello"],
    reg_h="Iscrizione e scadenze", reg_p="La pre-iscrizione è gratuita. Poi l’organizzazione sceglie le squadre e pubblica la lista; la caparra conferma il posto.",
    steps=[("2026-10-30","30 ott","Apre la pre-iscrizione","Senza caparra"),("2026-12-06","6 dic","Chiude la pre-iscrizione","Ancora nessun pagamento"),("2026-12-13","13 dic","Lista squadre selezionate","Controlla la mail"),("2026-12-27","27 dic","Caparra","Conferma il posto, non rimborsabile"),("2027-02-01","1 feb","Saldo","Ultimo pagamento")],
    now="Ora", reg_note="Google Form · senza caparra fino al 6 dicembre", pickup="Senza squadra? Iscriviti come pick-up",
    status={"before":"La pre-iscrizione apre il 30 ottobre","pre":"Pre-iscrizione aperta fino al 6 dicembre, senza caparra","wait":"Pre-iscrizione chiusa. La lista delle squadre selezionate esce il 13 dicembre","deposit":"Squadre selezionate: la caparra va versata entro il 27 dicembre","balance":"Posto confermato: il saldo va versato entro il 1° febbraio","done":"Iscrizioni chiuse. Ci vediamo in spiaggia il 26 marzo"},
    pay_h="Pagamento", pay_p="Con bonifico. Fatto il bonifico, invia la ricevuta con il modulo di pagamento.",
    holder="Intestatario", iban="IBAN", bic="BIC / SWIFT", address="Indirizzo", copy="Copia", copied="Copiato",
    ref_h="Causale", ref_p="Scrivila esattamente così, per abbinare il bonifico alla squadra.",
    team_ph="Nome della squadra", team_l="Squadra", div_l="Divisione", kind_l="Pagamento", kinds=[("DEPOSIT","Caparra"),("FULL FEE","Quota intera")],
    billing="Modulo di fatturazione", receipt="Invia la ricevuta", other_pay="Altri modi di pagamento: scrivi a info@paganello.com",
    stay_h="Alloggio e cibo",
    lodge_h="Alloggio", lodge_p="L’alloggio ufficiale del torneo è gestito da B2 Event, un’agenzia esterna. Prenota presto: a Pasqua le stanze vicino alla spiaggia finiscono in fretta.",
    lodge_a="Vedi le sistemazioni", lodge_m="Domande sugli hotel: info@b2event.it",
    food_h="Cibo", food_p="Il pranzo è compreso per tutti e tre i giorni: pasta e dolci italiani. Vegani o vegetariani? Diccelo all’iscrizione.",
    travel_h="Come arrivare", travel_p="Il Paga Village è sulla spiaggia del Lungomare Murri, davanti a Piazzale Alberto Marvelli, a circa 1 km in linea d’aria dalla stazione di Rimini.",
    map_title="Mappa del Paganello: Paga Village, campi, feste e come arrivare", map_link="Apri la mappa in Google Maps",
    route_t="Dalla stazione: circa 25 minuti a piedi, oppure il bus 11",
    modes=[("train","Treno","Da Bologna circa 1 ora (circa 12 €), da Milano circa 3 ore (circa 30 €), da Roma circa 4 ore (circa 50 €, di solito con cambio a Bologna). Dalla stazione di Rimini vai verso il mare e poi lungo il lungomare fino a Piazzale Marvelli: circa 2 km, 25 minuti."),
           ("bus","Bus 11","Il bus 11 direzione Riccione parte davanti alla stazione; si paga con carta contactless. Scendi alla fermata 12 e cammina verso il mare. Circa 10 minuti."),
           ("car","Auto","Esci dall’A14 a Rimini Sud e segui le indicazioni Mare. Arrivato al mare prosegui verso nord su Viale Regina Elena fino a Piazzale Marvelli."),
           ("plane","Aereo","L’aeroporto di Rimini Federico Fellini è a circa 5 km. L’aeroporto grande più vicino è Bologna: bus fino alla stazione (circa 30 minuti), poi treno per Rimini (circa 1 ora). Vanno bene anche Milano, Ancona, Venezia e Roma.")],
    prog_h="Programma dell’evento", prog_p="Sul modello del programma 2026: nomi e orari del 2027 sono da confermare.",
    days=[("Venerdì","26 marzo",[
            ("20:00–00:00","Welcome party","Paga Village","DJ Dedevil","Spaghetti, sardoncini e vino"),
            ("21:45–02:00","La festa continua","Main tent","DJ Muna",None)]),
          ("Sabato","27 marzo",[
            ("9:00–20:00","World Beach Ultimate Cup",None,None,None),
            ("11:30–13:30","World Freestyle Challenge","Riva del mare",None,None),
            ("18:30–20:30","Showgame for Galo","Arena","Cota Bronx contro Cota Viet",None),
            ("18:30–20:30","Paga aperitivo","Paga Village","The Moses, live band",None)]),
          ("Domenica","28 marzo",[
            ("9:00–19:00","Semifinali di beach ultimate",None,None,None),
            ("11:30–13:30","Finali della World Freestyle Challenge","Riva del mare",None,None),
            ("15:00–18:00","Giochi tradizionali in legno per tutti",None,"Ludobus Scombussolo",None),
            ("18:00–19:30","Golden hour",None,"Blitz, live band",None),
            ("22:30–tardi","Conspiracy party","Coconuts disco, Viale Cristoforo Colombo 7, Rimini","Sala principale: DJ Pigi · Saletta: DJ giocatori · Giardino: DJ Lollo","La festa finale del Paganello vuol dire una cosa sola: festa in maschera. Il costume migliore vince un ingresso gratuito all’edizione successiva.")]),
          ("Lunedì","29 marzo",[
            ("11:00–15:00","Giochi tradizionali in legno per tutti",None,"Ludobus Scombussolo",None),
            ("11:30–13:30","Freestyle","Riva del mare",None,None)])],
    finals_h="Finali di beach ultimate", finals=[("10:00","U15"),("11:00","U20"),("12:00","Loose Mixed"),("13:00","Women"),("14:00","Open"),("15:00","Real Mixed"),("16:00","Premiazione")],
    vol_h="Volontari", vol_p="Aiutaci a costruire il Paganello: in spiaggia, in cucina, alla direzione gara.",
    vol_card="Diventa volontario", vol_text="Le candidature aprono con la chiamata di questa edizione. Il modulo sarà qui.", vol_a="Candidati",
    vol_note="Il programma volontari non c’è tutti gli anni: si conferma edizione per edizione. Per il 2027: da confermare.",
    end_p="La lista ufficiale delle squadre 2027 esce in Squadre prima del torneo; partite, risultati e dirette sono in Schedule durante il torneo.",
    end_a="Squadre delle edizioni passate",
    foot_t="Il torneo", foot_i="Info", foot_w="Scrivici", foot_links=["FAQ","Come arrivare","Cibo e alloggio","Contatti","Stampa"],
    foot_s1="Iscrizioni, squadre e organizzazione", foot_s2="Hotel convenzionati", privacy="Privacy e cookie", langnav="Lingua",
    credits="© Paganello · Bozza di design, dicembre 2026. Moduli e link non ancora collegati. Testi da paganello.com; foto: Paganello.",
    dock_open=("Chiude il 6 dic","senza caparra"), dock_closed=("26–29 marzo","Rimini Beach"),
  ),
}

AC = ' aria-current="page"'
TI = ' tabindex="-1"'
SCHED = "https://schedule.paganello.com/"
NEWTAB = ' target="_blank" rel="noopener"'   # i link esterni (Schedule) si aprono in una nuova scheda
def ext(h): return NEWTAB if h.startswith("http") else ""
NAVH = ["2027.html", "rules.html", "teams.html", SCHED, "about.html"]
FOOTH = ["faq.html", "#", "#", "about.html#contact", "#"]   # FAQ: pagina a sé, solo dal footer; Contatti in About; Press: pagina pianificata, non ancora costruita
ICON_COPY = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 8V6.5A2.5 2.5 0 0 0 13.5 4h-7A2.5 2.5 0 0 0 4 6.5v7A2.5 2.5 0 0 0 6.5 16H8" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def page(k):
    t = T[k]; r = t["root"]
    home = "index.html"
    navlinks = "\n".join(f'      <a href="{NAVH[i]}"{ext(NAVH[i])}{AC if i==0 else ""}>{n}</a>' for i,n in enumerate(t["nav"]) if i != 3)
    menulinks = "".join(f'<a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a>' for i,n in enumerate(t["nav"]) if i != 3)
    chips = "\n".join(f'      <li><a href="#{a}">{b}</a></li>' for a,b in t["chips"])
    divs = "\n".join(f'''      <li><a class="ed-div" href="#">
        <span class="ed-div__name">{n}</span>
        <span class="ed-div__num">{c}<span> {t["teams"]}</span></span>
        <span class="ed-div__note">{note}</span>
      </a></li>''' for n,c,note in t["divs"])
    fees = "\n".join(f'''        <div><dt>{l}<span>{s}</span></dt><dd>{v}</dd></div>''' for v,l,s in t["fees"])
    incl = "\n".join(f"          <li>{x}</li>" for x in t["incl"])
    steps = "\n".join(f'''      <li class="ed-step" data-date="{d}">
        <time datetime="{d}">{dd}</time>
        <strong>{h}</strong>
        <span>{s}</span>
        <em class="ed-step__now">{t["now"]}</em>
      </li>''' for d,dd,h,s in t["steps"])
    status = " ".join(f'data-s-{a}="{b}"' for a,b in t["status"].items())
    divopts = "".join(f"<option>{n}</option>" for n,_,_ in t["divs"])
    kinds = "".join(f'<option value="{v}">{l}</option>' for v,l in t["kinds"])

    tabs = "\n".join(f'        <button type="button" role="tab" id="tab-{i}" aria-controls="mode-{i}" aria-selected="{"true" if n==0 else "false"}"{"" if n==0 else TI}>{l}</button>' for n,(i,l,_) in enumerate(t["modes"]))
    panels = "\n".join(f'      <p class="ed-mode" role="tabpanel" id="mode-{i}" aria-labelledby="tab-{i}"{"" if n==0 else " hidden"}>{x}</p>' for n,(i,_,x) in enumerate(t["modes"]))
    def ev(e):
        tm, ti, at, by, note = e
        meta = "".join(x for x in [f'<span>@ {at}</span>' if at else "", f'<span>/ {by}</span>' if by else ""])
        nt = f'<p class="ag__note">{note}</p>' if note else ""
        return f'<li class="ag"><time>{tm}</time><div class="ag__main"><strong>{ti}</strong>{nt}</div><div class="ag__meta">{meta}</div></li>'
    fin = ('<li class="ag ag--finals"><time>' + t["finals"][0][0] + '–' + t["finals"][-1][0] + '</time><div class="ag__main"><strong>' + t["finals_h"]
           + '</strong><ul class="ag__finals">' + "".join(f'<li><time>{a}</time> {b}</li>' for a,b in t["finals"]) + '</ul></div><div class="ag__meta"></div></li>')
    daytabs = "\n".join(f'        <button type="button" role="tab" id="dtab-{n}" aria-controls="day-{n}" aria-selected="{"true" if n==0 else "false"}"{"" if n==0 else TI}><span>{d}</span><span>{w}</span></button>' for n,(d,w,_) in enumerate(t["days"]))
    days = "\n".join(f'''    <ul class="ed-agenda" role="tabpanel" id="day-{n}" aria-labelledby="dtab-{n}"{"" if n==0 else " hidden"}>{"".join(ev(e) for e in items)}{fin if n==3 else ""}</ul>''' for n,(d,w,items) in enumerate(t["days"]))
    flinks = "".join(f'<li><a href="{FOOTH[i]}">{x}</a></li>' for i, x in enumerate(t["foot_links"]))
    tlinks = "".join(f'<li><a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a></li>' for i,n in enumerate(t["nav"]))
    it_href = "it/2027.html" if k=="en" else "2027.html"
    en_href = "2027.html" if k=="en" else "../2027.html"
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}" data-registrations="open">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="theme-color" content="#EAF4F7">
<link rel="preload" href="{r}fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}fonts/hanken-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<!-- Bozza: niente indicizzazione. Al lancio togliere robots e rimettere gli hreflang con gli indirizzi veri -->
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="{r}css/style.css?v=20261222d">
<link rel="stylesheet" href="{r}css/edition.css?v=20261222d">
<script src="{r}js/phase.js?v=20261222d"></script>
</head>
<body>
<!-- Generato da build-2027.py: modifica i testi lì, non qui -->

<a class="skip" href="#contenuto">{t["skip"]}</a>

<header class="nav" data-nav>
  <div class="nav__bar">
    <a class="nav__logo" href="{home}" aria-label="Paganello, home">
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

<main id="contenuto">

<!-- 1 · Testata dell'edizione (dal CMS: l'anno prossimo si duplica la voce) -->
<section class="ed-head" aria-labelledby="ed-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["kicker"]}</p>
      <h1 id="ed-title">{t["h1"]}</h1>
      <p class="ed-head__where">{t["where"]}</p>
      <p class="ed-head__theme">{t["theme"]}</p>
    </div>
    <aside class="ed-status" aria-label="{t["status_label"]}" data-status {status}>
      <img class="ed-status__ill" src="{r}img/figma/naive-pesce.svg" alt="" width="137" height="49">
      <p class="ed-status__label">{t["status_label"]}</p>
      <p class="ed-status__text" data-status-text>{t["status"]["pre"]}</p>
      <p class="ed-status__cta">
        <a class="btn btn--sm btn--line" href="https://forms.gle/" data-phase="open" data-cta>{t["cta"]}</a>
        <a class="link" href="#payment" data-phase="closed">{t["chips"][3][1]} {ARROW}</a>
      </p>
    </aside>
  </div>
</section>

<!-- 2 · Sotto-navigazione: fissa, nell'ordine della pagina; da telefono scorre in orizzontale -->
<nav class="ed-sub" aria-label="{t["sections_label"]}" data-subnav>
  <ul>
{chips}
  </ul>
</nav>

<!-- 3 · Divisioni e posti -->
<section class="ed-sec" id="divisions" aria-labelledby="h-div">
  <div class="ed-sec__head">
    <h2 id="h-div">{t["div_h"]}</h2>
    <p>{t["div_p"]}</p>
  </div>
  <ul class="ed-divs">
{divs}
  </ul>
  <p class="ed-sec__more"><a class="link" href="#">{t["div_link"]} {ARROW}</a></p>
</section>

<!-- 4 · Quote: la fascia azzurra della pagina -->
<section class="ed-fees" id="fees" aria-labelledby="h-fees">
  <div class="ed-fees__in">
    <div class="ed-fees__main">
      <h2 id="h-fees">{t["fee_h"]}</h2>
      <dl class="ed-fees__list">
{fees}
      </dl>
      <p class="ed-fees__noteam">{t["noteam"]}</p>
    </div>
    <div class="ed-fees__incl">
      <h3>{t["incl_h"]}</h3>
      <ul>
{incl}
      </ul>
    </div>
  </div>
</section>

<!-- 5 · Iscrizione e scadenze: una sola linea del tempo; il punto in cui siamo lo calcola main.js dalla data di oggi -->
<section class="ed-sec" id="registration" aria-labelledby="h-reg">
  <div class="ed-sec__head">
    <h2 id="h-reg">{t["reg_h"]}</h2>
    <p>{t["reg_p"]}</p>
  </div>
  <ol class="ed-steps" data-steps>
{steps}
  </ol>
  <div class="ed-reg">
    <a class="btn btn--line" href="https://forms.gle/" data-phase="open" data-cta>{t["cta"]}</a>
    <p class="ed-reg__note" data-phase="open">{t["reg_note"]}</p>
    <a class="link" href="#">{t["pickup"]} {ARROW}</a>
  </div>
</section>

<!-- 6 · Pagamento: dati del conto dal CMS; la causale si compone con l'anno giusto e si copia -->
<section class="ed-sec" id="payment" aria-labelledby="h-pay">
  <div class="ed-sec__head">
    <h2 id="h-pay">{t["pay_h"]}</h2>
    <p>{t["pay_p"]}</p>
  </div>
  <div class="ed-pay">
    <dl class="ed-bank">
      <div><dt>{t["holder"]}</dt><dd>COTA&amp;TEQUILA PRODUCTION srl</dd></div>
      <div><dt>{t["iban"]}</dt><dd><span data-copy-src>IT11 Y062 7024 200C C061 0280 045</span><button class="ed-copy" type="button" data-copy="IT11Y0627024200CC0610280045">{ICON_COPY}<span>{t["copy"]}</span></button></dd></div>
      <div><dt>{t["bic"]}</dt><dd><span>CRRAIT2RXXX</span><button class="ed-copy" type="button" data-copy="CRRAIT2RXXX">{ICON_COPY}<span>{t["copy"]}</span></button></dd></div>
      <div><dt>{t["address"]}</dt><dd>Via del Biancospino 8/b, 47921 Rimini RN</dd></div>
    </dl>
    <form class="ed-ref" data-ref onsubmit="return false">
      <h3>{t["ref_h"]}</h3>
      <p>{t["ref_p"]}</p>
      <div class="ed-ref__fields">
        <label><span>{t["team_l"]}</span><input type="text" name="team" placeholder="{t["team_ph"]}" autocomplete="organization"></label>
        <label><span>{t["div_l"]}</span><select name="div">{divopts}</select></label>
        <label><span>{t["kind_l"]}</span><select name="kind">{kinds}</select></label>
      </div>
      <p class="ed-ref__out"><output data-ref-out aria-live="polite">{t["team_ph"]} – Real Mixed – PAGANELLO 2027 – DEPOSIT</output><button class="ed-copy" type="button" data-copy-ref>{ICON_COPY}<span>{t["copy"]}</span></button></p>
    </form>
  </div>
  <div class="ed-reg">
    <a class="btn btn--line" href="https://forms.gle/p1wS92hx9DweUG669">{t["billing"]}</a>
    <a class="btn btn--line" href="https://forms.gle/3G5iu34FqbwofBFT6">{t["receipt"]}</a>
    <p class="ed-reg__note">{t["other_pay"]}</p>
  </div>
</section>

<!-- 7 · Alloggio e cibo -->
<section class="ed-sec" id="stay" aria-labelledby="h-stay">
  <div class="ed-sec__head"><h2 id="h-stay">{t["stay_h"]}</h2></div>
  <div class="ed-pair">
    <article class="ed-card">
      <img class="card__ill" src="{r}img/figma/naive-rana.svg" alt="" width="64" height="55">
      <h3>{t["lodge_h"]}</h3>
      <p>{t["lodge_p"]}</p>
      <p class="ed-card__links"><a class="link" href="https://b2event.it/paganello-2027-accommodation/">{t["lodge_a"]} {ARROW}</a><span>{t["lodge_m"]}</span></p>
    </article>
    <article class="ed-card">
      <img class="card__ill" src="{r}img/figma/naive-lisca.svg" alt="" width="64" height="64">
      <h3>{t["food_h"]}</h3>
      <p>{t["food_p"]}</p>
    </article>
  </div>
</section>

<!-- 8 · Come arrivare: un solo punto d'arrivo -->
<section class="ed-sec" id="travel" aria-labelledby="h-travel">
  <div class="ed-sec__head">
    <h2 id="h-travel">{t["travel_h"]}</h2>
    <p>{t["travel_p"]}</p>
  </div>
  <div class="ed-travel">
    <div class="ed-travel__info">
      <p class="ed-travel__lead">{t["route_t"]}</p>
      <div class="ed-modes" data-tabs>
        <div class="ed-modes__tabs" role="tablist" aria-label="{t["travel_h"]}">
{tabs}
        </div>
{panels}
      </div>
      <p><a class="link" href="https://www.google.com/maps/d/viewer?mid=1xBKeppp6bx_pMZIcPEAHdBSpFa6ax7EJ">{t["map_link"]} {ARROW}</a></p>
    </div>
    <figure class="ed-map">
      <iframe src="https://www.google.com/maps/d/embed?mid=1xBKeppp6bx_pMZIcPEAHdBSpFa6ax7EJ&amp;ehbc=2E312F" title="{t["map_title"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </figure>
  </div>
</section>

<!-- 9 · Programma: in fondo, serve a chi è già iscritto -->
<section class="ed-sec" id="programme" aria-labelledby="h-prog">
  <div class="ed-sec__head">
    <h2 id="h-prog">{t["prog_h"]}</h2>
    <p>{t["prog_p"]}</p>
  </div>
  <div class="ed-prog" data-tabs>
    <div class="ed-prog__tabs" role="tablist" aria-label="{t["prog_h"]}">
{daytabs}
    </div>
{days}
  </div>
</section>

<!-- 9b · Volontari: il programma non c'è tutti gli anni. Nel CMS è un interruttore dell'edizione: se spento, sezione e voce della barra spariscono -->
<section class="ed-sec" id="volunteers" aria-labelledby="h-vol" data-volunteers>
  <div class="ed-sec__head">
    <h2 id="h-vol">{t["vol_h"]}</h2>
    <p>{t["vol_p"]}</p>
  </div>
  <div class="ed-vol">
    <div>
      <h3>{t["vol_card"]}</h3>
      <p>{t["vol_text"]}</p>
    </div>
    <a class="btn btn--line" href="#">{t["vol_a"]}</a>
  </div>
  <p class="ed-vol__note">{t["vol_note"]}</p>
</section>

<!-- 10 · Rimandi a Squadre e Schedule -->
<section class="ed-end" aria-label="{t["nav"][2]}, {t["nav"][3]}">
  <p>{t["end_p"]}</p>
  <a class="link" href="teams.html">{t["end_a"]} {ARROW}</a>
</section>

</main>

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
          <a href="{it_href}" lang="it" hreflang="it"{AC if k=="it" else ""}>IT<span class="sr"> · Italiano</span></a>
          <a href="{en_href}" lang="en" hreflang="en"{AC if k=="en" else ""}>EN<span class="sr"> · English</span></a>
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

<script src="{r}js/main.js?v=20261222d" defer></script>
<script src="{r}js/edition.js?v=20261222d" defer></script>
</body>
</html>
'''

here = Path(__file__).parent
(here / "2027.html").write_text(page("en"), encoding="utf-8")
(here / "it" / "2027.html").write_text(page("it"), encoding="utf-8")
print("ok: 2027.html, it/2027.html")

# Programma anche in HOME, solo nei giorni prima e durante il torneo (fasi "near" e "live" di js/phase.js).
# Si copia la stessa sezione della pagina 2027 tra due segnaposto, così il testo resta uno solo.
import re
HOME = {"en": ["index.html", "index.tpl.html"], "it": ["it/index.html"]}
MORE = {"en": "All the information on Paganello 2027", "it": "Tutte le informazioni su Paganello 2027"}
for k, files in HOME.items():
    src = (here / ("2027.html" if k == "en" else "it/2027.html")).read_text(encoding="utf-8")
    sec = re.search(r'<section class="ed-sec" id="programme".*?</section>', src, re.S).group(0)
    sec = sec.replace('<section class="ed-sec" id="programme"', '<section class="ed-sec home-prog" id="programme" data-show="near live" hidden', 1)
    sec = sec[: sec.rindex("</section>")] + f'  <p class="ed-sec__more"><a class="link" href="2027.html#programme">{MORE[k]} {ARROW}</a></p>\n</section>'
    block = "<!-- PROGRAMMA: generato da build-2027.py, non modificare qui -->\n" + sec + "\n<!-- /PROGRAMMA -->"
    for f in files:
        p = here / f
        h = p.read_text(encoding="utf-8")
        h = re.sub(r"<!-- PROGRAMMA:.*?<!-- /PROGRAMMA -->", lambda m: block, h, flags=re.S)
        p.write_text(h, encoding="utf-8")
print("ok: programma copiato in home")
