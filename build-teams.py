# Genera teams.html (EN) e it/teams.html (IT): "Teams" / "Squadre".
# Uso: python3 build-teams.py   (dalla cartella prototipo/sito, la copia di lavoro del prototipo)
# Layout dal Figma "wireframe-Paga", pagina Teams (nodo 676:431), dicembre 2026.
# Dati: data/teams-archive.json (anni passati: piazzamento, nazione, premio Spirit, finali in video;
#       classifiche 2017–2026 importate dal file dell'organizzazione con import-classifiche.py)
#       data/teams-2027-esempio.json (DATI DI ESEMPIO: lista 2027 in ordine di seeding, da sostituire).
# Anno in corso: lo stato segue le 7 fasi di js/phase.js. La lista compare solo quando è ufficiale
# (fase "Squadre confermate" a lista pubblicata e dopo), sempre intera e in ordine di seeding.
# Il seeding iniziale resta, con i numeri, finché dopo il torneo non viene sostituito dalla classifica
# finale (interruttore dell'edizione, in anteprima ?classifica=1 nella fase post; classifica 2027 DI ESEMPIO).

import json, random
from pathlib import Path

V = "20261223a"
SCHED = "https://schedule.paganello.com/"
FORM = "https://forms.gle/"
YT = "https://www.youtube.com/@ULTIdotTV"
NEWTAB = ' target="_blank" rel="noopener"'   # i link esterni (Schedule) si aprono in una nuova scheda
def ext(h): return NEWTAB if h.startswith("http") else ""
NAVH = ["2027.html", "rules.html", "teams.html", SCHED, "about.html"]
FOOTH = ["faq.html", "#", "#", "about.html#contact", "#"]
ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
DIVS = ["Real Mixed", "Loose Mixed", "Open", "Women", "U20", "U15"]   # divisioni dell'edizione in corso
# Ordine delle divisioni nell'archivio: negli anni sono cambiate (Mixed unica fino al 2023, U17 e Junior)
ORDER = ["Real Mixed", "Loose Mixed", "Mixed", "Open", "Women", "U20", "U17", "Junior", "U15", "Middle School"]

here = Path(__file__).parent
_DATA = json.loads((here / "data" / "teams-archive.json").read_text(encoding="utf-8"))
ARCHIVE = _DATA["years"]
HONOURS = _DATA.get("honours", [])   # albo d'oro 1991–2016: solo vincitori e premi Spirit (vecchio paganello.com)
HON_ORDER = ["Open", "Women", "Mixed", "Junior", "Middle School"]
SAMPLE = json.loads((here / "data" / "teams-2027-esempio.json").read_text(encoding="utf-8"))
CURRENT = {"year": 2027, "edition": "XXXVI", "teams": SAMPLE["teams"]}
# Classifica finale 2027 DI ESEMPIO, ricavata dalla lista di esempio: piazzamenti mescolati e un premio Spirit per divisione
def sample_ranking():
    rnd = random.Random(2027); out = []
    for d in DIVS:
        rows = [dict(x) for x in SAMPLE["teams"] if x["div"] == d]
        rnd.shuffle(rows)
        for i, x in enumerate(rows, 1): x["pos"] = i
        if len(rows) > 3: rnd.choice(rows[3:])["sotg"] = True
        out += rows
    return out
RANKING = {"year": 2027, "teams": sample_ranking()}

T = {
  "en": dict(
    lang="en", root="", title="Teams · Paganello", skip="Skip to content", mainnav="Main", menu="Menu",
    desc="The teams of every Paganello edition, with final placements and the finals on video. The 2027 list goes up when it is official, before the tournament.",
    nav=["2027", "Rules &amp; format", "Teams", "Schedule", "About"], cta="Register your team",
    kicker="Every edition, every team", h1="Teams",
    lead="Final placements of every division and the finals on video. The list of the current edition goes up only when it is official.",
    years="Edition", divs="Division", search_l="Search a team or a nation", search_ph="Search a team or a nation…",
    none="No team matches your search.", teams="teams", editions="editions", pos="Position", seed="Seed",
    placement="Final placement", seeding="Initial seeding",
    more="See the full placement", less="Show the podium only",
    finals_h="The finals", finals_more="See all on YouTube", final="final",
    finals_part="The other finals of this edition aren’t on video.", finals_none="No videos for this edition.",
    teams_none="The teams of this edition aren’t in the archive yet.",
    cancelled="Paganello 2020 was cancelled because of the pandemic.",
    special="Special autumn edition, two days only: {d}.",
    nopos="For some teams this year the final placement isn’t known.",
    tie="tied", sotg_check="Spirit award to be confirmed", sotg_note="Spirit award to be confirmed: {d}.",
    intl="Intl", intl_t="International team", sotg="SOTG", sotg_t="Spirit of the Game award",
    sample="Sample data for the draft: the real list will replace it.",
    sample_sotg="SOTG awards are sample data for the draft.",
    sample_rank="Sample data for the draft: the final ranking replaces the initial seeding when it is published after the tournament.",
    cur_label="Paganello 2027", cur_rule="The 2027 list goes up here only when it is official, before the tournament.",
    # Scheda grande (lista non ancora pubblica): una per fase
    states=[
      ("save", "Pre-registration opens on 30 October.", [("line", "Registration and deadlines", "2027.html#registration")]),
      ("pre", "Pre-registration is open until 6 December, with no deposit.", [("line", "Register your team", FORM), ("text", "No team? Register as a pick-up player", "rules.html#pickup")]),
      ("closed", "We’re selecting the teams.|Results, deposit and balance arrive by email; the waiting list runs by email too.", [("line", "How registration works", "2027.html#registration")]),
      ("conf", "The teams are confirmed. The official list goes up here before the tournament.", [("line", "Paganello 2027", "2027.html")]),
    ],
    # Scheda a lato della lista (lista pubblica): una per fase
    side=[
      ("conf", "No team? Sign up as a pick-up player and we’ll find you one.", [("line", "Pick-up players", "rules.html#pickup")]),
      ("near", "Almost there: the match schedule comes out in a few days.", [("line", "Open Schedule", SCHED), ("text", "Event schedule", "2027.html#programme")]),
      ("live", "Paganello 2027 is on: games, results and live streams are in Schedule.", [("line", "Follow Schedule", SCHED)]),
      ("post", "Paganello 2027 is over.|Results and final placements are in Schedule; the finals on video go up on YouTube.", [("line", "Results in Schedule", SCHED), ("text", "Finals on YouTube", YT)]),
    ],
    foot_t="The tournament", foot_i="Info", foot_w="Write to us", foot_links=["FAQ","Getting here","Food and accommodation","Contact","Press"],
    foot_s1="Registration, teams and organisation", foot_s2="Partner hotels", privacy="Privacy and cookies", langnav="Language",
    hon_tab="1991–2016", hon_h="Roll of honour 1991–2016",
    hon_lead="Before 2017 the archive keeps only the winners and the Spirit awards of each division. Divisions changed over the years: Women from 1993, Mixed from 2000, Junior from 2006.",
    hon_src="From the History page of the old paganello.com.",
    hon_nosotg="Spirit awards not recorded.", hon_check="To be confirmed: the 2016 divisions are read from the old table.",
    hon_divs={"Middle School": "Middle school"}, hon_winner="Winner",
    credits="© Paganello · Design draft, December 2026. Forms and links not yet connected. Placements 2017–2026 from the organisers’ final standings; roll of honour 1991–2016 from the old paganello.com; videos: ULTI.TV; photos: Paganello.",
    dock_open=("Closes 6 Dec","no deposit"), dock_closed=("26–29 March","Rimini Beach"),
  ),
  "it": dict(
    lang="it", root="../", title="Squadre · Paganello", skip="Vai al contenuto", mainnav="Principale", menu="Menu",
    desc="Le squadre di ogni edizione del Paganello, con i piazzamenti finali e le finali in video. La lista 2027 esce quando è ufficiale, prima del torneo.",
    nav=["2027", "Regole e formato", "Squadre", "Schedule", "Chi siamo"], cta="Iscrivi la squadra",
    kicker="Ogni edizione, ogni squadra", h1="Squadre",
    lead="I piazzamenti finali di ogni divisione e le finali in video. La lista dell’edizione in corso esce solo quando è ufficiale.",
    years="Edizione", divs="Divisione", search_l="Cerca una squadra o una nazione", search_ph="Cerca una squadra o una nazione…",
    none="Nessuna squadra corrisponde alla ricerca.", teams="squadre", editions="edizioni", pos="Posizione", seed="Seed",
    placement="Classifica finale", seeding="Seeding iniziale",
    more="Vedi tutta la classifica", less="Mostra solo il podio",
    finals_h="Le finali", finals_more="Vedi tutti su YouTube", final="finale",
    finals_part="Le altre finali di questa edizione non sono in video.", finals_none="Nessun video per questa edizione.",
    teams_none="Le squadre di questa edizione non sono ancora nell’archivio.",
    cancelled="Il Paganello 2020 è stato annullato per la pandemia.",
    special="Edizione speciale d’autunno, di soli due giorni: {d}.",
    nopos="Per alcune squadre di quest’anno la posizione finale non è nota.",
    tie="pari merito", sotg_check="Premio Spirit da confermare", sotg_note="Premio Spirit da confermare: {d}.",
    intl="Int.", intl_t="Squadra internazionale", sotg="SOTG", sotg_t="Premio Spirit of the Game",
    sample="Dati di esempio della bozza: verranno sostituiti dalla lista vera.",
    sample_sotg="I premi SOTG sono dati di esempio della bozza.",
    sample_rank="Dati di esempio della bozza: la classifica finale prende il posto del seeding iniziale quando viene pubblicata, dopo il torneo.",
    cur_label="Paganello 2027", cur_rule="La lista 2027 esce qui solo quando è ufficiale, prima del torneo.",
    states=[
      ("save", "La pre-iscrizione apre il 30 ottobre.", [("line", "Iscrizione e scadenze", "2027.html#registration")]),
      ("pre", "Pre-iscrizione aperta fino al 6 dicembre, senza caparra.", [("line", "Iscrivi la squadra", FORM), ("text", "Senza squadra? Iscriviti come pick-up", "rules.html#pickup")]),
      ("closed", "Stiamo selezionando le squadre.|Esito, caparra e saldo arrivano via email; anche la lista d’attesa si gestisce via email.", [("line", "Come funziona l’iscrizione", "2027.html#registration")]),
      ("conf", "Le squadre sono confermate. La lista ufficiale esce qui prima del torneo.", [("line", "Paganello 2027", "2027.html")]),
    ],
    side=[
      ("conf", "Senza squadra? Iscriviti come pick-up: una squadra te la troviamo noi.", [("line", "Giocatori pick-up", "rules.html#pickup")]),
      ("near", "Manca poco: il calendario delle partite esce tra pochi giorni.", [("line", "Apri lo Schedule", SCHED), ("text", "Programma dell’evento", "2027.html#programme")]),
      ("live", "Il Paganello 2027 è in corso: partite, risultati e dirette sono in Schedule.", [("line", "Segui lo Schedule", SCHED)]),
      ("post", "Il Paganello 2027 è finito.|Risultati e piazzamenti sono nello Schedule; le finali in video escono su YouTube.", [("line", "Risultati nello Schedule", SCHED), ("text", "Finali su YouTube", YT)]),
    ],
    foot_t="Il torneo", foot_i="Info", foot_w="Scrivici", foot_links=["FAQ","Come arrivare","Cibo e alloggio","Contatti","Stampa"],
    foot_s1="Iscrizioni, squadre e organizzazione", foot_s2="Hotel convenzionati", privacy="Privacy e cookie", langnav="Lingua",
    hon_tab="1991–2016", hon_h="Albo d’oro 1991–2016",
    hon_lead="Prima del 2017 l’archivio conserva solo i vincitori e i premi Spirit di ogni divisione. Le divisioni sono cambiate negli anni: Women dal 1993, Mixed dal 2000, Junior dal 2006.",
    hon_src="Dalla pagina History del vecchio paganello.com.",
    hon_nosotg="Premi Spirit non registrati.", hon_check="Da confermare: le divisioni del 2016 sono lette dalla vecchia tabella.",
    hon_divs={"Middle School": "Scuole medie"}, hon_winner="Vincitore",
    credits="© Paganello · Bozza di design, dicembre 2026. Moduli e link non ancora collegati. Piazzamenti 2017–2026 dalle classifiche finali dell’organizzazione; albo d’oro 1991–2016 dal vecchio paganello.com; video: ULTI.TV; foto: Paganello.",
    dock_open=("Chiude il 6 dic","senza caparra"), dock_closed=("26–29 marzo","Rimini Beach"),
  ),
}

AC = ' aria-current="page"'
TI = ' tabindex="-1"'
LIST_PHASES = "conf near live post"   # fasi in cui la lista 2027 può essere pubblica (conf solo a lista uscita)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("&amp;amp;", "&amp;")

def page(k):
    t = T[k]; r = t["root"]
    navlinks = "\n".join(f'      <a href="{NAVH[i]}"{ext(NAVH[i])}{AC if i == 2 else ""}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    menulinks = "".join(f'<a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a>' for i, n in enumerate(t["nav"]) if i != 3)
    tlinks = "".join(f'<li><a href="{NAVH[i]}"{ext(NAVH[i])}>{n}</a></li>' for i, n in enumerate(t["nav"]))
    flinks = "".join(f'<li><a href="{FOOTH[i]}">{x}</a></li>' for i, x in enumerate(t["foot_links"]))
    years = [CURRENT] + ARCHIVE
    tabs = "\n".join(
        f'      <button type="button" role="tab" id="yt-{y["year"]}" aria-controls="y{y["year"]}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else TI}>{y["year"]}</button>'
        for i, y in enumerate(years))
    if HONOURS:   # una sola scheda per gli anni con i soli vincitori, in fondo alle annate
        tabs += f'\n      <button type="button" role="tab" id="yt-albo" aria-controls="yalbo" aria-selected="false"{TI}>{t["hon_tab"]}</button>'

    def action(kind, label, href):
        # Dentro la pagina niente giallo: l'unico bottone giallo è la CTA principale (data-main-cta)
        if kind == "line": return f'<a class="btn btn--line" href="{href}"{ext(href)}>{label}</a>'
        return f'<a class="link" href="{href}"{ext(href)}>{label} {ARROW}</a>'
    def state(ph, txt, acts, cls):
        head, _, sub = txt.partition("|")   # "Titolo|testo che segue" = titolo grande e una riga di testo
        sub = f'<p class="tm-card__sub">{sub}</p>' if sub else ""
        return f'<div class="{cls}" data-show="{ph}" hidden><p class="tm-card__text">{head}</p>{sub}<p class="tm-card__cta">{"".join(action(*a) for a in acts)}</p></div>'

    def nation(c):
        if c == "INT": return f'<span class="tm-nat" title="{t["intl_t"]}">{t["intl"]}</span>'
        return f'<span class="tm-nat">{c}</span>' if c else '<span class="tm-nat tm-nat--none">–</span>'

    # Strumenti comuni: divisioni (una alla volta, come in Figma). La ricerca è unica, nella testata (sopra le annate).
    def tools(y, divs):
        pills = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-pick="{d}">{d}</button>' for i, d in enumerate(divs))
        return f'''      <div class="tm-tools">
        <div class="tm-pills" role="group" aria-label="{t["divs"]} {y["year"]}">{pills}</div>
      </div>'''

    def block(y, d, rows, current, sfx=""):
        # Una divisione: lista a righe. Archivio: piazzamento, podio e SOTG; su telefono compressa al podio (+ SOTG).
        n = len(rows); lid = f'l{y["year"]}{sfx}-{d.replace(" ", "").lower()}'
        items = []
        for x in rows:
            if current:
                cls = "tm-row"
                pos_html = f'<span class="sr">{t["seed"]} </span>{x["seed"]}'
            else:
                p = x.get("pos")
                pod = isinstance(p, int) and p <= 3
                nopos = p is None
                cls = "tm-row" + (" is-podium" if pod else "") + (" is-nopos" if nopos else "") + (" is-sotg" if x.get("sotg") else "")
                if x.get("tie"):
                    pos_html = f'<span class="sr">{t["pos"]} </span>{x["tie"]}<span class="sr"> ({t["tie"]})</span>'
                elif nopos:
                    pos_html = ""
                else:
                    pos_html = f'<span class="sr">{t["pos"]} </span>{p}'
            chk = x.get("sotg_check")
            sotg = (f' <span class="tm-sotg{" tm-sotg--check" if chk else ""}" title="{t["sotg_check"] if chk else t["sotg_t"]}">{t["sotg"]}{"?" if chk else ""}</span>'
                    if (not current and x.get("sotg")) else "")
            items.append(f'<li class="{cls}" data-row><span class="tm-row__pos">{pos_html}</span><span class="tm-row__team">{esc(x["team"])}{sotg}</span>{nation(x["nation"])}</li>')
        title = t["seeding"] if current else t["placement"]
        hidden_rows = sum(1 for x in rows if not current and not (isinstance(x.get("pos"), int) and x["pos"] <= 3) and not x.get("sotg"))
        more = (f'\n          <button type="button" class="tm-more" aria-expanded="false" aria-controls="{lid}" data-more data-less="{t["less"]}">{t["more"]}</button>'
                if hidden_rows else "")
        return f'''        <div class="tm-block{" tm-block--seed" if current else ""}" data-block="{d}">
          <h2 class="tm-block__head"><span class="tm-block__title">{title}<span class="tm-block__div"> · {d}</span></span><span class="tm-block__n">{n} {t["teams"]}</span></h2>
          <ol class="tm-rank" id="{lid}">{"".join(items)}</ol>{more}
        </div>'''

    # --- anno in corso
    cur_divs = [d for d in DIVS if any(x["div"] == d for x in CURRENT["teams"])]
    cur_blocks = "\n".join(block(CURRENT, d, sorted([x for x in CURRENT["teams"] if x["div"] == d], key=lambda x: x["seed"]), True) for d in cur_divs)
    rank_blocks = "\n".join(block(RANKING, d, sorted([x for x in RANKING["teams"] if x["div"] == d], key=lambda x: x["pos"]), False, "r") for d in cur_divs)
    big = "\n".join("        " + state(ph, txt, acts, "tm-state") for ph, txt, acts in t["states"])
    side = "\n".join("          " + state(ph, txt, acts, "tm-state") for ph, txt, acts in t["side"])
    cur = f'''    <div class="tm-year" role="tabpanel" tabindex="0" id="y{CURRENT["year"]}" aria-labelledby="yt-{CURRENT["year"]}">
      <div class="tm-card tm-card--wide" data-show="save pre closed conf" data-list="no" hidden>
        <img class="tm-card__ill" src="{r}img/figma/naive-pesce.svg" alt="" width="137" height="49">
        <h2 class="tm-card__label">{t["cur_label"]}</h2>
{big}
        <p class="tm-card__rule">{t["cur_rule"]}</p>
      </div>
      <div class="tm-cur" data-show="{LIST_PHASES}" data-list="out" data-rank="no" data-teamlist hidden>
{tools(CURRENT, cur_divs)}
        <div class="tm-cols">
          <div class="tm-main">
            <p class="tm-sample">{t["sample"]}</p>
{cur_blocks}
            <p class="tm-note" data-team-none hidden>{t["none"]}</p>
          </div>
          <aside class="tm-card tm-card--side" aria-label="{t["cur_label"]}">
            <img class="tm-card__ill" src="{r}img/figma/naive-pesce.svg" alt="" width="137" height="49">
            <h2 class="tm-card__label">{t["cur_label"]}</h2>
{side}
          </aside>
        </div>
      </div>
      <div class="tm-cur" data-show="post" data-rank="out" data-archive data-teamlist hidden>
{tools(RANKING, cur_divs)}
        <div class="tm-cols">
          <div class="tm-main">
            <p class="tm-sample">{t["sample_rank"]}</p>
{rank_blocks}
            <p class="tm-note" data-team-none hidden>{t["none"]}</p>
          </div>
          <aside class="tm-card tm-card--side" aria-label="{t["cur_label"]}">
            <img class="tm-card__ill" src="{r}img/figma/naive-pesce.svg" alt="" width="137" height="49">
            <h2 class="tm-card__label">{t["cur_label"]}</h2>
{side}
          </aside>
        </div>
      </div>
    </div>'''

    # --- anni passati
    def finals(y):
        more = f'<a class="link" href="{y["channel"]}" rel="noopener">{t["finals_more"]} {ARROW}</a>' if y.get("channel") and y["finals"] else ""
        head = f'<div class="tm-finals__head"><h2>{t["finals_h"]} {y["year"]}</h2>{more}</div>'
        if not y["finals"]:
            return f'{head}\n          <p class="tm-note">{t["finals_none"]}</p>'
        cards = "\n".join(
            f'''            <li><a class="tm-final" href="https://www.youtube.com/watch?v={f["video"]}" rel="noopener">
              <span class="tm-final__thumb"><img src="https://i.ytimg.com/vi/{f["video"]}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy"><span class="tm-final__play">{PLAY}</span></span>
              <span class="tm-final__div">{f["div"]} · {t["final"]}</span>
              <span class="tm-final__match">{esc(f["team1"])} – {esc(f["team2"])}{(" · " + f["score"]) if f.get("score") else ""}</span>
            </a></li>''' for f in sorted(y["finals"], key=lambda f: ORDER.index(f["div"])))
        ndiv = len({x["div"] for x in y["teams"]}) or len(DIVS)
        part = f'\n          <p class="tm-note">{t["finals_part"]}</p>' if len(y["finals"]) < ndiv else ""
        return f'{head}\n          <ul class="tm-finals">\n{cards}\n          </ul>{part}'
    def past(y):
        if y.get("cancelled"):
            return f'''    <div class="tm-year" role="tabpanel" tabindex="0" id="y{y["year"]}" aria-labelledby="yt-{y["year"]}" hidden>
      <p class="tm-empty">{t["cancelled"]}</p>
    </div>'''
        if y["teams"]:
            divs = [d for d in ORDER if any(x["div"] == d for x in y["teams"])]
            blocks = "\n".join(block(y, d, sorted([x for x in y["teams"] if x["div"] == d], key=lambda x: (x.get("pos") is None, x.get("pos") or 0)), False) for d in divs)
            notes = []
            if y.get("special") and y.get("dates"): notes.append(t["special"].format(d=y["dates"][k]))
            if any("pos" not in x for x in y["teams"]): notes.append(t["nopos"])
            chk = [x["div"] for x in y["teams"] if x.get("sotg_check")]
            if chk: notes.append(t["sotg_note"].format(d=", ".join(f'{x} {y["year"]}' for x in chk)))
            sample = "".join(f'\n            <p class="tm-sample">{n}</p>' for n in notes)
            main = f'''{tools(y, divs)}
        <div class="tm-cols">
          <div class="tm-main">{sample}
{blocks}
            <p class="tm-note" data-team-none hidden>{t["none"]}</p>
          </div>
          <div class="tm-side">
          {finals(y)}
          </div>
        </div>'''
        else:
            main = f'''        <div class="tm-cols">
          <div class="tm-main"><p class="tm-empty">{t["teams_none"]}</p></div>
          <div class="tm-side">
          {finals(y)}
          </div>
        </div>'''
        return f'''    <div class="tm-year" role="tabpanel" tabindex="0" id="y{y["year"]}" aria-labelledby="yt-{y["year"]}" data-archive{" data-teamlist" if y["teams"] else ""} hidden>
{main}
    </div>'''
    # --- albo d'oro (1991–2016): un anno per riga, vincitore e premio Spirit di ogni divisione
    def honours():
        if not HONOURS: return ""
        def cell(w):
            div = t["hon_divs"].get(w["div"], w["div"])
            s = w.get("sotg")
            nat = lambda c: nation(c) if c else ""   # nell'albo d'oro la nazione mancante non si segna
            spirit = (f'<span class="tm-hon__sotg"><span class="tm-sotg" title="{t["sotg_t"]}">{t["sotg"]}</span>'
                      f'<span class="tm-hon__name">{esc(s["team"])}</span>{nat(s["nation"])}</span>') if s else ""
            # Su desktop ogni divisione ha la sua colonna, uguale in tutti gli anni
            col = HON_ORDER.index(w["div"]) + 1
            return (f'<li class="tm-hon__cell" style="--col: {col}"><span class="tm-hon__div">{div}</span>'
                    f'<span class="tm-hon__team"><span class="sr">{t["hon_winner"]}: </span><span class="tm-hon__name">{esc(w["team"])}</span>{nat(w["nation"])}</span>{spirit}</li>')
        rows = []
        for y in HONOURS:
            ws = sorted(y["winners"], key=lambda w: HON_ORDER.index(w["div"]))
            notes = ([t["hon_check"]] if y.get("check") else []) + ([] if any(w.get("sotg") for w in ws) else [t["hon_nosotg"]])
            note = "".join(f'<p class="tm-hon__note">{n}</p>' for n in notes)
            cells = "".join(cell(w) for w in ws)
            rows.append(f'        <li class="tm-hon__year"><h3 class="tm-hon__y">{y["year"]}</h3><div class="tm-hon__body"><ul class="tm-hon__cells">{cells}</ul>{note}</div></li>')
        body = "\n".join(rows)
        return f'''
    <div class="tm-year tm-hon" role="tabpanel" tabindex="0" id="yalbo" aria-labelledby="yt-albo" hidden>
      <div class="tm-hon__head">
        <h2>{t["hon_h"]}</h2>
        <p>{t["hon_lead"]} {t["hon_src"]}</p>
      </div>
      <ol class="tm-hon__list">
{body}
      </ol>
    </div>'''
    panels = cur + "\n" + "\n".join(past(y) for y in ARCHIVE) + honours()

    it_href = "it/teams.html" if k == "en" else "teams.html"
    en_href = "teams.html" if k == "en" else "../teams.html"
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
<link rel="stylesheet" href="{r}css/teams.css?v={V}">
<script src="{r}js/phase.js?v={V}"></script>
</head>
<body>
<!-- Generato da build-teams.py: modifica testi e dati lì e in data/, non qui -->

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
      <a class="btn btn--sm" href="{FORM}" data-main-cta>{t["cta"]}</a>
      <button class="nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>
        <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 8h16M4 16h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        <span class="sr">{t["menu"]}</span>
      </button>
    </div>
  </div>
  <div class="menu" id="menu" hidden>
    {menulinks}<a class="btn menu__cta" href="{FORM}" data-main-cta>{t["cta"]}</a>
  </div>
</header>

<main id="contenuto">

<!-- 1 · Testata con le annate a schede (in futuro un URL per anno, /teams/2026) -->
<section class="ed-head rf-head tm-head" aria-labelledby="tm-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["kicker"]}</p>
      <h1 id="tm-title">{t["h1"]}</h1>
      <p class="rf-lead">{t["lead"]}</p>
    </div>
    <div class="tm-headaside">
      <img class="rf-head__ill" src="{r}img/figma/naive-lisca.svg" alt="" width="140" height="140">
      <label class="tm-search tm-search--global"><span class="sr">{t["search_l"]}</span>{SEARCH}<input type="search" placeholder="{t["search_ph"]}" autocomplete="off" data-global-search aria-controls="tm-results"></label>
    </div>
  </div>
  <div class="tm-yearbar">
    <div class="tm-years" role="tablist" aria-label="{t["years"]}" data-tabs>
{tabs}
    </div>
  </div>
</section>

<!-- 2 · Un anno alla volta: l'anno in corso segue la fase; gli altri sono l'archivio -->
<section class="tm" aria-labelledby="tm-title">
  <div class="tm-results" id="tm-results" data-results data-l-teams="{t["teams"]}" data-l-editions="{t["editions"]}" aria-live="polite" hidden>
    <p class="tm-results__count" data-results-count></p>
    <div class="tm-results__body" data-results-body></div>
    <p class="tm-note tm-results__none" data-results-none hidden>{t["none"]}</p>
  </div>
{panels}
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
  <a class="btn btn--sm" href="{FORM}" data-main-cta>{t["cta"]}</a>
</div>

<script src="{r}js/main.js?v={V}" defer></script>
<script src="{r}js/edition.js?v={V}" defer></script>
<script src="{r}js/teams.js?v={V}" defer></script>
</body>
</html>
'''

(here / "teams.html").write_text(page("en"), encoding="utf-8")
(here / "it" / "teams.html").write_text(page("it"), encoding="utf-8")
print("ok: teams.html, it/teams.html")
