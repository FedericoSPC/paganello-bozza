# Genera site/rules.html (EN) e site/it/rules.html (IT): "Rules & format" / "Regole e formato".
# Uso: python3 build-rules.py   (dalla cartella site)
# Struttura dal wireframe Figma "Gioca · Formato" (nodo 21:622); testi da paganello.com/rules-format, dicembre 2026.

from pathlib import Path

V = "20261219v"   # versione di CSS e JS: cambiala quando cambiano, così il browser li ricarica
SCHED = "https://schedule.paganello.com/"
NEWTAB = ' target="_blank" rel="noopener"'   # i link esterni (Schedule) si aprono in una nuova scheda
def ext(h): return NEWTAB if h.startswith("http") else ""
NAVH = ["2027.html", "rules.html", "teams.html", SCHED, "about.html"]
FOOTH = ["faq.html", "#", "#", "about.html#contact", "#"]   # FAQ: pagina a sé, solo dal footer; Contatti in About; Press: pagina pianificata, non ancora costruita
ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# STEP = '<svg class="rf-flow__arrow" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

T = {
  "en": dict(
    lang="en", root="", title="Rules & format · Paganello 2027",
    desc="Paganello plays WFDF 5-on-5 beach ultimate: games to 13, 50-minute cap, one 75-second time-out. Format of each division, pools and brackets, mixed ratio rule.",
    skip="Skip to content", mainnav="Main", menu="Menu",
    nav=["2027", "Rules &amp; format", "Teams", "Schedule", "About"], cta="Register your team", sched="Schedule",
    kicker="XXXVI Edition · 26–29 March 2027 · Rimini Beach", h1="Rules &amp; format",
    lead="Paganello plays the WFDF rules of <span class='nowrap'>5-on-5</span> beach ultimate (2025–2028). Every team gets a rules booklet at the tournament; this page sums up what changes here and how each division plays.",
    wfdf="WFDF beach rules", sections="On this page",
    chips=[("brief","Rules in brief"),("pools","Pools and brackets"),("format","Format by division"),("pickup","Pick-up"),("junior","Junior"),("freestyle","Freestyle"),("details","Rules in detail")],
    brief_h="Rules in brief", brief_p="The numbers that decide every game.",
    stats=[("13","points to win"),("50′","time cap: play ends the point, +1 on the highest score"),("7","points at half time · 3′ break"),("1","time-out of 75″ per team")],
    except_h="Paganello exceptions",
    excepts=["Stoppages for Spirit of the Game and injuries are not added back to the game, except in the finals for 1st place.",
             "Late teams: every 2 minutes after the start the team on the field gets 2 points. After 14 minutes it’s a forfeit, 13–0.",
             "A player plays for one team only. Short of players? Write to us before the tournament."],
    format_h="Format by division", format_p="The format of each division depends on how many teams are accepted, so it can change from year to year.",
    games="games per team", teams="teams",
    # Formato: un blocco per divisione, testo semplice. Ogni anno si cambiano solo queste righe (nel CMS: un campo di testo per divisione).
    divs=[
      ("Real Mixed","48","8","Ratio rule B suggested",[
        "<strong>Pools</strong>: 16 pools of 3, single round robin.",
        "<strong>1st and 2nd</strong> go to 8 power pools of 4 for places 1–32; pool results carry over.",
        "<strong>Brackets</strong>: power-pool 1st and 2nd play for places 1–16, 3rd and 4th for 17–32.",
        "<strong>3rd</strong> of each pool go to 4 lower pools of 4 for places 33–48, then quarter-finals to finals for 33–40 and placement games for 41–48."]),
      ("Open","32","8",None,[
        "<strong>Pools</strong>: 8 pools of 4, round robin.",
        "<strong>1st and 2nd</strong> go to 4 power pools of 4 for places 1–16.",
        "<strong>Bracket</strong>: power-pool 1st and 2nd play for places 1–8; 9–16 to be confirmed.",
        "<strong>3rd and 4th</strong> go to 4 lower pools of 4 for places 17–32, then placement games."]),
      ("Loose Mixed","24","7–8","Ratio rule B suggested",[
        "<strong>Pools</strong>: 8 pools of 3, round robin.",
        "<strong>1st and 2nd</strong> go to 4 power pools of 4 for places 1–16.",
        "<strong>Bracket</strong>: power-pool 1st and 2nd play for places 1–8; 9–16 to be confirmed.",
        "<strong>3rd</strong> of each pool go to 2 lower pools of 4, then quarter-finals to finals for places 17–24."]),
      ("Women","14","6–8",None,[
        "<strong>Pools</strong>: 2 pools of 4 and 2 pools of 3, round robin.",
        "<strong>1st and 2nd</strong> go to 2 power pools of 4 for places 1–8; pool results carry over.",
        "<strong>Bracket</strong>: semi-finals and finals for places 1–4, quarter-finals for 5–8.",
        "<strong>3rd and 4th</strong> go to 2 lower pools of 3, then placement games for places 5–14."]),
      ("U20","18","7",None,[
        "<strong>Pools</strong>: 2 pools of 5 and 2 pools of 4; the 4-team pools add a seeding game.",
        "<strong>1st and 2nd</strong> play quarter-finals, semi-finals and finals for places 1–8.",
        "<strong>3rd and 4th</strong> of the 5-team pools and the seeding-game winners go to 2 pools of 3 for places 9–14.",
        "<strong>5th</strong> and the seeding-game losers play a pool of 4 for places 15–18."]),
      ("U15","20","7",None,[
        "<strong>Pools</strong>: 4 pools of 5, round robin.",
        "<strong>1st to 4th</strong> play a bracket of 16, from pre-quarters to finals, for places 1–16.",
        "<strong>5th</strong> of each pool play a pool of 4 for places 17–20."]),
    ],
    pools_h="Pools and brackets",
    pool_h="How a pool works", pool_p="Round robin, single or double. A win is 1 point, a loss 0. Ties are broken by, in order: head-to-head result, head-to-head point difference, overall point difference, then a draw.",
    bracket_h="How a bracket works", bracket_p="Groups of 4 or multiples, seeded by ranking (1&nbsp;v&nbsp;4 and 2&nbsp;v&nbsp;3, or 1&nbsp;v&nbsp;8, 2&nbsp;v&nbsp;7 and so on). Single elimination: winners play for the higher places, losers for the lower ones.",
    pickup_h="Pick-up players", pickup_p="Coming without a team? Register as a pick-up player. Then fill in the billing form and pay with the pick-up payment form.",
    pickup_note="How pick-up players are grouped into teams: details to be confirmed.",
    pickup_btns=[("Register as a pick-up player","#"),("Billing form","https://forms.gle/tFY6tGyLtY22GTgo8"),("Payment form","https://forms.gle/3CPNWbuDojUvqewW7")],
    junior_h="Junior U20 and U15", junior_p="Two junior divisions, for the youngest players.",
    junior_cols=[("Who plays","U20 and U15 teams, with no gender restriction."),("Fee","100 € per junior player, no team fee. Companions who don’t play: 90 €."),("Coaches and parents","Group lodging goes through B2 Event, the official agency. More information for coaches and parents: to be confirmed.")],
    free_h="Freestyle", free_p="The World Freestyle Challenge is played on the sea shore during the tournament weekend, with its own categories and registration.",
    free_cats_h="Categories", free_cats=["Open Pairs","Open Coop (3 players)","Super Pro (Turboshred)","Westerfield Challenge","Mixed Pairs"],
    free_fee_h="Fees and registration", free_fee="Write to <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    details_h="Rules in detail",
    details=[
      ("Time","Games go to 13 with a 50-minute cap. When time runs out, play finishes the point; if nobody has 13, the cap becomes the highest score plus 1. Half time comes when a team reaches 7, lasts 3 minutes and has its own cap at 25 minutes, with the same logic. Jingles announce time running, half time, 5 minutes left and time over."),
      ("Time-outs","One per team per game, 75 seconds, also usable after time runs out. Before the pull either team can call it; after the pull only the thrower holding the disc. Calling one with none left is not a turnover: the stall count goes up by 2. After a time-out play restarts at the pivot with the same thrower and the stall count at 9."),
      ("Continuation","On a foul or violation play stops without a turnover, unless the thrower is involved or the disc is in the air: then play goes on until possession is settled. The calling team can say “play on”. If both teams agree the call didn’t change the outcome, the play stands."),
      ("Mixed ratio rule","Ratio rule B is suggested; teams can agree another one. After the first disc flip a second flip decides End zone A: that team picks the gender ratio of each point in the first half, the other team in the second half."),
    ],
    end_p="Spirit of the Game is voted after every game in the Schedule app. Questions about the rules or the format: <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    end_a="Open Schedule",
    foot_t="The tournament", foot_i="Info", foot_w="Write to us", foot_links=["FAQ","Getting here","Food and accommodation","Contact","Press"],
    foot_s1="Registration, teams and organisation", foot_s2="Partner hotels", privacy="Privacy and cookies", langnav="Language",
    credits="© Paganello · Design draft, December 2026. Forms and links not yet connected. Texts from paganello.com; photos: Paganello.",
    dock_open=("Closes 6 Dec","no deposit"), dock_closed=("26–29 March","Rimini Beach"),
  ),
  "it": dict(
    lang="it", root="../", title="Regole e formato · Paganello 2027",
    desc="Al Paganello si gioca beach ultimate WFDF 5 contro 5: partite a 13, limite di 50 minuti, un time-out da 75 secondi. Formato di ogni divisione, gironi e tabelloni, ratio rule del mixed.",
    skip="Vai al contenuto", mainnav="Principale", menu="Menu",
    nav=["2027", "Regole e formato", "Squadre", "Schedule", "Chi siamo"], cta="Iscrivi la squadra", sched="Schedule",
    kicker="XXXVI edizione · 26–29 marzo 2027 · Rimini Beach", h1="Regole e formato",
    lead="Al Paganello si gioca con le regole WFDF del beach ultimate <span class='nowrap'>5 contro 5</span> (2025–2028). Ogni squadra riceve il regolamento al torneo; qui trovi cosa cambia da noi e come gioca ogni divisione.",
    wfdf="Regole beach WFDF", sections="In questa pagina",
    chips=[("brief","Regole in breve"),("pools","Gironi e tabelloni"),("format","Formato per divisione"),("pickup","Pick-up"),("junior","Junior"),("freestyle","Freestyle"),("details","Regole nel dettaglio")],
    brief_h="Regole in breve", brief_p="I numeri che decidono ogni partita.",
    stats=[("13","punti per vincere"),("50′","time cap: si chiude il punto, +1 sul punteggio più alto"),("7","punti a metà partita · 3′ di pausa"),("1","time-out da 75″ per squadra")],
    except_h="Eccezioni del Paganello",
    excepts=["Le interruzioni per Spirit of the Game e infortuni non vengono recuperate, tranne nelle finali per il 1° posto.",
             "Squadre in ritardo: ogni 2 minuti dall’inizio la squadra in campo riceve 2 punti. Dopo 14 minuti è forfait, 13–0.",
             "Si gioca in una sola squadra. Vi mancano giocatori? Scriveteci prima del torneo."],
    format_h="Formato per divisione", format_p="Il formato di ogni divisione dipende da quante squadre vengono accettate, quindi può cambiare da un anno all’altro.",
    games="partite a squadra", teams="squadre",
    divs=[
      ("Real Mixed","48","8","Ratio rule B consigliata",[
        "<strong>Gironi</strong>: 16 gironi da 3, sola andata.",
        "<strong>Prime e seconde</strong> passano a 8 power pool da 4 per i posti 1–32; i risultati dei gironi contano.",
        "<strong>Tabelloni</strong>: prime e seconde dei power pool giocano per i posti 1–16, terze e quarte per 17–32.",
        "<strong>Terze</strong> di ogni girone passano a 4 gironi bassi da 4 per i posti 33–48, poi da quarti a finali per 33–40 e piazzamenti per 41–48."]),
      ("Open","32","8",None,[
        "<strong>Gironi</strong>: 8 gironi da 4, sola andata.",
        "<strong>Prime e seconde</strong> passano a 4 power pool da 4 per i posti 1–16.",
        "<strong>Tabellone</strong>: prime e seconde dei power pool giocano per i posti 1–8; 9–16 da confermare.",
        "<strong>Terze e quarte</strong> passano a 4 gironi bassi da 4 per i posti 17–32, poi partite di piazzamento."]),
      ("Loose Mixed","24","7–8","Ratio rule B consigliata",[
        "<strong>Gironi</strong>: 8 gironi da 3, sola andata.",
        "<strong>Prime e seconde</strong> passano a 4 power pool da 4 per i posti 1–16.",
        "<strong>Tabellone</strong>: prime e seconde dei power pool giocano per i posti 1–8; 9–16 da confermare.",
        "<strong>Terze</strong> di ogni girone passano a 2 gironi bassi da 4, poi da quarti a finali per i posti 17–24."]),
      ("Women","14","6–8",None,[
        "<strong>Gironi</strong>: 2 gironi da 4 e 2 da 3, sola andata.",
        "<strong>Prime e seconde</strong> passano a 2 power pool da 4 per i posti 1–8; i risultati dei gironi contano.",
        "<strong>Tabellone</strong>: semifinali e finali per i posti 1–4, quarti per 5–8.",
        "<strong>Terze e quarte</strong> passano a 2 gironi bassi da 3, poi piazzamenti per i posti 5–14."]),
      ("U20","18","7",None,[
        "<strong>Gironi</strong>: 2 gironi da 5 e 2 da 4; nei gironi da 4 c’è una partita di spareggio per il seed.",
        "<strong>Prime e seconde</strong> giocano quarti, semifinali e finali per i posti 1–8.",
        "<strong>Terze e quarte</strong> dei gironi da 5 e chi vince lo spareggio passano a 2 gironi da 3 per i posti 9–14.",
        "<strong>Quinte</strong> e chi perde lo spareggio giocano un girone da 4 per i posti 15–18."]),
      ("U15","20","7",None,[
        "<strong>Gironi</strong>: 4 gironi da 5, sola andata.",
        "<strong>Dalla prima alla quarta</strong> giocano un tabellone da 16, dai pre-quarti alle finali, per i posti 1–16.",
        "<strong>Quinte</strong> di ogni girone giocano un girone da 4 per i posti 17–20."]),
    ],
    pools_h="Gironi e tabelloni",
    pool_h="Come funziona un girone", pool_p="Girone all’italiana, di sola andata o andata e ritorno. Vittoria 1 punto, sconfitta 0. In caso di parità contano, in ordine: scontro diretto, differenza punti nello scontro diretto, differenza punti totale, sorteggio.",
    bracket_h="Come funziona un tabellone", bracket_p="Gruppi da 4 o multipli, con incroci per classifica (1–4 e 2–3, oppure 1–8, 2–7 e così via). Eliminazione diretta: chi vince gioca per i posti più alti, chi perde per quelli più bassi.",
    pickup_h="Giocatori pick-up", pickup_p="Arrivi senza squadra? Iscriviti come giocatore pick-up. Poi compila il modulo di fatturazione e paga con il modulo di pagamento pick-up.",
    pickup_note="Come vengono formate le squadre pick-up: dettagli da confermare.",
    pickup_btns=[("Iscriviti come pick-up","#"),("Modulo di fatturazione","https://forms.gle/tFY6tGyLtY22GTgo8"),("Modulo di pagamento","https://forms.gle/3CPNWbuDojUvqewW7")],
    junior_h="Junior U20 e U15", junior_p="Due divisioni junior, per i giocatori più giovani.",
    junior_cols=[("Chi gioca","Squadre U20 e U15, senza vincoli di genere."),("Quota","100 € a giocatore junior, nessuna quota squadra. Accompagnatori che non giocano: 90 €."),("Allenatori e genitori","L’alloggio dei gruppi passa da B2 Event, l’agenzia ufficiale. Altre informazioni per allenatori e genitori: da confermare.")],
    free_h="Freestyle", free_p="La World Freestyle Challenge si gioca sulla riva del mare durante il weekend del torneo, con categorie e iscrizione proprie.",
    free_cats_h="Categorie", free_cats=["Open Pairs","Open Coop (3 giocatori)","Super Pro (Turboshred)","Westerfield Challenge","Mixed Pairs"],
    free_fee_h="Quote e iscrizione", free_fee="Scrivi a <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    details_h="Regole nel dettaglio",
    details=[
      ("Tempo","Si gioca a 13 con limite di 50 minuti. Allo scadere si chiude il punto; se nessuno è a 13, il nuovo obiettivo è il punteggio più alto più 1. La metà partita arriva quando una squadra fa 7, dura 3 minuti e ha un suo limite a 25 minuti, con la stessa logica. Un jingle segnala tempo in scadenza, metà partita, 5 minuti alla fine e tempo scaduto."),
      ("Time-out","Uno per squadra a partita, da 75 secondi, valido anche dopo lo scadere del tempo. Prima del pull può chiamarlo ciascuna squadra; dopo il pull solo chi lancia con il disco in mano. Chiamarlo senza averne più non è un turnover: lo stall count sale di 2. Dopo il time-out si riparte dal pivot, stesso lanciatore, stall count a 9."),
      ("Continuazione","Su fallo o violazione il gioco si ferma senza turnover, a meno che sia coinvolto chi lancia o il disco sia in aria: allora si gioca fino a possesso stabilito. Chi chiama può dire “play on”. Se le squadre concordano che la chiamata non ha cambiato l’esito, l’azione resta valida."),
      ("Ratio rule del mixed","È consigliata la ratio rule B; le squadre possono accordarsi su un’altra. Dopo il primo lancio della moneta, un secondo lancio decide la End zone A: quella squadra sceglie il rapporto uomini/donne di ogni punto nel primo tempo, l’altra nel secondo."),
    ],
    end_p="Lo Spirit of the Game si vota dopo ogni partita nell’app Schedule. Domande su regole o formato: <a href='mailto:info@paganello.com'>info@paganello.com</a>",
    end_a="Apri Schedule",
    foot_t="Il torneo", foot_i="Info", foot_w="Scrivici", foot_links=["FAQ","Come arrivare","Cibo e alloggio","Contatti","Stampa"],
    foot_s1="Iscrizioni, squadre e organizzazione", foot_s2="Hotel convenzionati", privacy="Privacy e cookie", langnav="Lingua",
    credits="© Paganello · Bozza di design, dicembre 2026. Moduli e link non ancora collegati. Testi da paganello.com; foto: Paganello.",
    dock_open=("Chiude il 6 dic","senza caparra"), dock_closed=("26–29 marzo","Rimini Beach"),
  ),
}

AC = ' aria-current="page"'
TI = ' tabindex="-1"'

def page(k):
    t = T[k]; r = t["root"]
    navlinks = "\n".join(f'      <a href="{NAVH[i]}"{ext(NAVH[i])}{AC if i == 1 else ""}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    menulinks = "".join(f'<a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    chips = "\n".join(f'      <li><a href="#{a}">{b}</a></li>' for a, b in t["chips"])
    stats = "\n".join(f'    <li class="rf-stat"><strong>{v}</strong><span>{l}</span></li>' for v, l in t["stats"])
    excepts = "\n".join(f"      <li>{x}</li>" for x in t["excepts"])
    # Una scheda per divisione (come i giorni del programma nella pagina 2027); dentro, solo testo semplice
    tabs = "\n".join(f'      <button type="button" role="tab" id="dv-tab-{n}" aria-controls="dv-{n}" aria-selected="{"true" if n == 0 else "false"}"{"" if n == 0 else TI}><span>{d[0]}</span><span>{d[1]} {t["teams"]}</span></button>' for n, d in enumerate(t["divs"]))
    def panel(n, d):
        name, teams, games, note, steps = d
        meta = f'{teams} {t["teams"]} · {games} {t["games"]}' + (f' · {note}' if note else "")
        items = "".join(f"<li><span>{x}</span></li>" for x in steps)
        return (f'    <div class="rf-format" role="tabpanel" tabindex="0" id="dv-{n}" aria-labelledby="dv-tab-{n}"{"" if n == 0 else " hidden"}>'
                f'<p class="rf-format__meta">{meta}</p><ol>{items}</ol></div>')
    blocks = "\n".join(panel(n, d) for n, d in enumerate(t["divs"]))
    details = "\n".join(f'    <details class="rf-acc"{" open" if i == 0 else ""}><summary>{h}</summary><p>{p}</p></details>' for i, (h, p) in enumerate(t["details"]))
    tlinks = "".join(f'<li><a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a></li>' for i, n in enumerate(t["nav"]))
    flinks = "".join(f'<li><a href="{FOOTH[i]}">{x}</a></li>' for i, x in enumerate(t["foot_links"]))
    it_href = "it/rules.html" if k == "en" else "rules.html"
    en_href = "rules.html" if k == "en" else "../rules.html"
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
<link rel="stylesheet" href="{r}css/style.css?v={V}">
<link rel="stylesheet" href="{r}css/edition.css?v={V}">
<link rel="stylesheet" href="{r}css/rules.css?v={V}">
<script src="{r}js/phase.js?v={V}"></script>
</head>
<body>
<!-- Generato da build-rules.py: modifica i testi lì, non qui -->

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
    {menulinks}
  </div>
</header>

<main id="contenuto">

<!-- 1 · Testata -->
<section class="ed-head rf-head" aria-labelledby="rf-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["kicker"]}</p>
      <h1 id="rf-title">{t["h1"]}</h1>
      <p class="rf-lead">{t["lead"]}</p>
      <p class="rf-head__link"><a class="link" href="#">{t["wfdf"]} {ARROW}</a></p>
    </div>
    <img class="rf-head__ill" src="{r}img/figma/naive-pesce-palla.svg" alt="" width="160" height="130">
  </div>
</section>

<!-- 2 · Barra delle sezioni: fissa sotto la nav -->
<nav class="ed-sub" aria-label="{t["sections"]}" data-subnav>
  <ul>
{chips}
  </ul>
</nav>

<!-- 3 · Regole in breve: i numeri chiave al posto dei lunghi estratti del regolamento -->
<section class="ed-sec" id="brief" aria-labelledby="h-brief">
  <div class="ed-sec__head">
    <h2 id="h-brief">{t["brief_h"]}</h2>
    <p>{t["brief_p"]}</p>
  </div>
  <ul class="rf-stats">
{stats}
  </ul>
  <div class="rf-except">
    <h3>{t["except_h"]}</h3>
    <ul>
{excepts}
    </ul>
  </div>
</section>

<!-- 5 · Gironi e tabelloni -->
<section class="ed-sec" id="pools" aria-labelledby="h-pools">
  <div class="ed-sec__head"><h2 id="h-pools">{t["pools_h"]}</h2></div>
  <div class="rf-plain">
    <div><h3>{t["pool_h"]}</h3><p>{t["pool_p"]}</p></div>
    <div><h3>{t["bracket_h"]}</h3><p>{t["bracket_p"]}</p></div>
  </div>
</section>

<!-- 4 · Formato per divisione: una scheda per divisione, il percorso a passi -->
<section class="ed-sec" id="format" aria-labelledby="h-format">
  <div class="ed-sec__head">
    <h2 id="h-format">{t["format_h"]}</h2>
    <p>{t["format_p"]}</p>
  </div>
  <div class="rf-divs" data-tabs>
    <div class="ed-prog__tabs rf-tabs" role="tablist" aria-label="{t["format_h"]}">
{tabs}
    </div>
{blocks}
  </div>
</section>

<!-- 5b · Pick-up, Junior, Freestyle: sezioni brevi, testo semplice -->
<section class="ed-sec" id="pickup" aria-labelledby="h-pickup">
  <div class="ed-sec__head">
    <h2 id="h-pickup">{t["pickup_h"]}</h2>
    <p>{t["pickup_note"]}</p>
  </div>
  <div class="rf-pickup">
    <p class="rf-pickup__text">{t["pickup_p"]}</p>
    <p class="rf-pickup__btns">{"".join(f'<a class="btn btn--line" href="{h}">{l}</a>' for l, h in t["pickup_btns"])}</p>
  </div>
</section>

<section class="ed-sec" id="junior" aria-labelledby="h-junior">
  <div class="ed-sec__head">
    <h2 id="h-junior">{t["junior_h"]}</h2>
    <p>{t["junior_p"]}</p>
  </div>
  <div class="rf-plain rf-plain--3">
{"".join(f'    <div><h3>{h}</h3><p>{x}</p></div>' + chr(10) for h, x in t["junior_cols"])}  </div>
</section>

<section class="ed-sec" id="freestyle" aria-labelledby="h-free">
  <div class="ed-sec__head">
    <h2 id="h-free">{t["free_h"]}</h2>
    <p>{t["free_p"]}</p>
  </div>
  <div class="rf-plain">
    <div><h3>{t["free_cats_h"]}</h3><ul class="rf-cats">{"".join(f"<li>{c}</li>" for c in t["free_cats"])}</ul></div>
    <div><h3>{t["free_fee_h"]}</h3><p>{t["free_fee"]}</p></div>
  </div>
</section>

<!-- 6 · Dettagli del regolamento -->
<section class="ed-sec" id="details" aria-labelledby="h-details">
  <div class="ed-sec__head"><h2 id="h-details">{t["details_h"]}</h2></div>
  <div class="rf-accs">
{details}
  </div>
</section>

<section class="ed-end" aria-label="Spirit of the Game">
  <p>{t["end_p"]}</p>
  <a class="link" href="{SCHED}"{NEWTAB}>{t["end_a"]} {ARROW}</a>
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
</body>
</html>
'''

here = Path(__file__).parent
(here / "rules.html").write_text(page("en"), encoding="utf-8")
(here / "it" / "rules.html").write_text(page("it"), encoding="utf-8")
print("ok: rules.html, it/rules.html")
