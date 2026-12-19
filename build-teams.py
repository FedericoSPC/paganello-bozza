# Genera site/teams.html (EN) e site/it/teams.html (IT): "Teams" / "Squadre".
# Uso: python3 build-teams.py   (dalla cartella site)
# Struttura dal wireframe "Wireframe Paganello" su Claude (scheda Squadre e Schedule).
# Dati delle edizioni passate in data/teams-archive.json (in futuro dal CMS/DB):
#   2026 da schedule.paganello.com/api, video delle finali dal canale YouTube dell'anno.
# Anno in corso: niente lista finché non è ufficiale; lo stato segue la fase di js/phase.js.

import json
from pathlib import Path

V = "20261219c"
SCHED = "https://schedule.paganello.com/"
NEWTAB = ' target="_blank" rel="noopener"'   # i link esterni (Schedule) si aprono in una nuova scheda
def ext(h): return NEWTAB if h.startswith("http") else ""
NAVH = ["2027.html", "rules.html", "teams.html", SCHED, "about.html"]
FOOTH = ["faq.html", "#", "#", "about.html#contact", "#"]
ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="m16 16 4 4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
DIVS = ["Real Mixed", "Loose Mixed", "Open", "Women", "U20", "U15"]
FORM = "https://forms.gle/"
SCHEDULE = "https://schedule.paganello.com/"

here = Path(__file__).parent
ARCHIVE = json.loads((here / "data" / "teams-archive.json").read_text(encoding="utf-8"))["years"]
CURRENT = {"year": 2027, "edition": "XXXVI"}

T = {
  "en": dict(
    lang="en", root="", title="Teams · Paganello", skip="Skip to content", mainnav="Main", menu="Menu",
    desc="The teams of every Paganello edition, with final placements and the finals on video. The 2027 list goes up when it is official, before the tournament.",
    nav=["2027", "Rules &amp; format", "Teams", "Schedule", "About"], cta="Register your team", sched="Schedule",
    kicker="Every edition, every team", h1="Teams",
    lead="Final placements of every division and the finals on video. The list of the current edition goes up only when it is official.",
    years="Edition", now="now", all="All", search_l="Search a team or a nation", search_ph="Search a team or a nation…",
    none="No team matches your search.", pos="Pos.", team="Team", nation="Nation", teams="teams",
    finals_h="The finals", finals_more="See all on YouTube", final="final",
    finals_part="The other finals of this edition aren’t on video.", finals_none="No videos for this edition.",
    teams_none="The teams of this edition aren’t in the archive yet.",
    intl="Intl", intl_t="International team",
    # Anno in corso: uno stato per fase (vedi js/phase.js e CONTESTO.md, "Stati per fase")
    cur_label="Paganello 2027", cur_rule="The 2027 list goes up here only when it is official, before the tournament.",
    states=[
      ("before", "Pre-registration opens on 30 October.", [("line", "Registration and deadlines", "2027.html#registration")]),
      ("pre", "Pre-registration is open until 6 December, with no deposit.", [("main", "Register your team", FORM), ("text", "No team? Register as a pick-up player", "rules.html#pickup")]),
      ("selection", "Pre-registration is closed and we’re choosing the teams. Selected teams hear from us by email on 13 December.", [("line", "How registration works", "2027.html#registration")]),
      ("deposit", "Selected teams: confirm your spot with the deposit by 27 December.", [("line", "Payment details", "2027.html#payment")]),
      ("balance", "Spot confirmed: the balance is due by 1 February.", [("line", "Payment details", "2027.html#payment")]),
      ("ready", "The teams are confirmed. The official list goes up here before the tournament.", [("line", "Paganello 2027", "2027.html")]),
      ("official soon", "The official 2027 list is out.", [("line", "Event schedule", "2027.html#programme")]),
      ("live", "Paganello 2027 is on: games, results and live streams are in Schedule.", [("main", "Follow Schedule", SCHEDULE)]),
      ("done", "Paganello 2027 is over. Placements and finals will be here soon.", [("line", "Finals on YouTube", "https://www.youtube.com/@ULTIdotTV")]),
    ],
    list_ph="Here goes the official list of the 2027 teams, by division (from the CMS once it’s official).",
    foot_t="The tournament", foot_i="Info", foot_w="Write to us", foot_links=["FAQ","Getting here","Food and accommodation","Contact","Press"],
    foot_s1="Registration, teams and organisation", foot_s2="Partner hotels", privacy="Privacy and cookies", langnav="Language",
    credits="© Paganello · Design draft, December 2026. Forms and links not yet connected. 2026 teams from schedule.paganello.com; videos: ULTI.TV; photos: Paganello.",
    dock_open=("Closes 6 Dec","no deposit"), dock_closed=("26–29 March","Rimini Beach"),
  ),
  "it": dict(
    lang="it", root="../", title="Squadre · Paganello", skip="Vai al contenuto", mainnav="Principale", menu="Menu",
    desc="Le squadre di ogni edizione del Paganello, con i piazzamenti finali e le finali in video. La lista 2027 esce quando è ufficiale, prima del torneo.",
    nav=["2027", "Regole e formato", "Squadre", "Schedule", "Chi siamo"], cta="Iscrivi la squadra", sched="Schedule",
    kicker="Ogni edizione, ogni squadra", h1="Squadre",
    lead="I piazzamenti finali di ogni divisione e le finali in video. La lista dell’edizione in corso esce solo quando è ufficiale.",
    years="Edizione", now="in corso", all="Tutte", search_l="Cerca una squadra o una nazione", search_ph="Cerca una squadra o una nazione…",
    none="Nessuna squadra corrisponde alla ricerca.", pos="Pos.", team="Squadra", nation="Nazione", teams="squadre",
    finals_h="Le finali", finals_more="Vedi tutti su YouTube", final="finale",
    finals_part="Le altre finali di questa edizione non sono in video.", finals_none="Nessun video per questa edizione.",
    teams_none="Le squadre di questa edizione non sono ancora nell’archivio.",
    intl="Int.", intl_t="Squadra internazionale",
    cur_label="Paganello 2027", cur_rule="La lista 2027 esce qui solo quando è ufficiale, prima del torneo.",
    states=[
      ("before", "La pre-iscrizione apre il 30 ottobre.", [("line", "Iscrizione e scadenze", "2027.html#registration")]),
      ("pre", "Pre-iscrizione aperta fino al 6 dicembre, senza caparra.", [("main", "Iscrivi la squadra", FORM), ("text", "Senza squadra? Iscriviti come pick-up", "rules.html#pickup")]),
      ("selection", "La pre-iscrizione è chiusa e stiamo scegliendo le squadre. Le squadre selezionate ricevono una mail il 13 dicembre.", [("line", "Come funziona l’iscrizione", "2027.html#registration")]),
      ("deposit", "Squadre selezionate: confermate il posto con la caparra entro il 27 dicembre.", [("line", "Dati per il pagamento", "2027.html#payment")]),
      ("balance", "Posto confermato: il saldo va versato entro il 1° febbraio.", [("line", "Dati per il pagamento", "2027.html#payment")]),
      ("ready", "Le squadre sono confermate. La lista ufficiale esce qui prima del torneo.", [("line", "Paganello 2027", "2027.html")]),
      ("official soon", "È uscita la lista ufficiale 2027.", [("line", "Programma dell’evento", "2027.html#programme")]),
      ("live", "Il Paganello 2027 è in corso: partite, risultati e dirette sono in Schedule.", [("main", "Segui lo Schedule", SCHEDULE)]),
      ("done", "Il Paganello 2027 è finito. Piazzamenti e finali arrivano qui a breve.", [("line", "Finali su YouTube", "https://www.youtube.com/@ULTIdotTV")]),
    ],
    list_ph="Qui va la lista ufficiale delle squadre 2027, per divisione (dal CMS, quando è ufficiale).",
    foot_t="Il torneo", foot_i="Info", foot_w="Scrivici", foot_links=["FAQ","Come arrivare","Cibo e alloggio","Contatti","Stampa"],
    foot_s1="Iscrizioni, squadre e organizzazione", foot_s2="Hotel convenzionati", privacy="Privacy e cookie", langnav="Lingua",
    credits="© Paganello · Bozza di design, dicembre 2026. Moduli e link non ancora collegati. Squadre 2026 da schedule.paganello.com; video: ULTI.TV; foto: Paganello.",
    dock_open=("Chiude il 6 dic","senza caparra"), dock_closed=("26–29 marzo","Rimini Beach"),
  ),
}

AC = ' aria-current="page"'
TI = ' tabindex="-1"'
POD = ' class="is-podium"'
LIST_PHASES = "official soon live done"   # fasi in cui la lista 2027 è pubblica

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
        f'      <button type="button" role="tab" id="yt-{y["year"]}" aria-controls="y{y["year"]}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else TI}>'
        f'<span>{y["year"]}</span><span>{y["edition"]}{" · " + t["now"] if i == 0 else ""}</span></button>'
        for i, y in enumerate(years))

    # --- anno in corso: uno stato per fase, tutti nascosti; phase.js mostra quello giusto
    def action(kind, label, href):
        # Dentro la pagina niente giallo: l'unico bottone giallo è la CTA principale della nav (data-main-cta)
        if kind == "main": return f'<a class="btn btn--line" href="{href}"{NEWTAB if href == SCHED else ""}>{label}</a>'
        if kind == "line": return f'<a class="btn btn--line" href="{href}">{label}</a>'
        return f'<a class="link" href="{href}">{label} {ARROW}</a>'
    states = "\n".join(
        f'      <div class="tm-state" data-show="{ph}" hidden><p class="tm-state__text">{txt}</p><p class="tm-state__cta">{"".join(action(*a) for a in acts)}</p></div>'
        for ph, txt, acts in t["states"])
    cur = f'''    <div class="tm-year" role="tabpanel" tabindex="0" id="y{CURRENT["year"]}" aria-labelledby="yt-{CURRENT["year"]}">
      <div class="tm-now">
        <img class="tm-now__ill" src="{r}img/figma/naive-pesce.svg" alt="" width="137" height="49">
        <h2 class="tm-now__label">{t["cur_label"]}</h2>
{states}
        <p class="tm-now__rule">{t["cur_rule"]}</p>
      </div>
      <p class="tm-listph" data-show="{LIST_PHASES}" hidden>{t["list_ph"]}</p>
    </div>'''

    # --- anni passati
    def nation(c):
        if c == "INT": return f'<span class="tm-nat" title="{t["intl_t"]}">{t["intl"]}</span>'
        return f'<span class="tm-nat">{c}</span>' if c else '<span class="tm-nat tm-nat--none">–</span>'
    def finals(y):
        if not y["finals"]:
            return f'      <p class="tm-note">{t["finals_none"]}</p>'
        cards = "\n".join(
            f'''        <li><a class="tm-final" href="https://www.youtube.com/watch?v={f["video"]}" rel="noopener">
          <span class="tm-final__thumb"><img src="https://i.ytimg.com/vi/{f["video"]}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy"><span class="tm-final__play">{PLAY}</span></span>
          <span class="tm-final__div">{f["div"]} · {t["final"]}</span>
          <span class="tm-final__match">{esc(f["team1"])} – {esc(f["team2"])}{(" · " + f["score"]) if f.get("score") else ""}</span>
        </a></li>''' for f in sorted(y["finals"], key=lambda f: DIVS.index(f["div"])))
        part = f'\n      <p class="tm-note">{t["finals_part"]}</p>' if len(y["finals"]) < len(DIVS) else ""
        return f'      <ul class="tm-finals">\n{cards}\n      </ul>{part}'
    def teams_block(y):
        if not y["teams"]:
            return f'      <p class="tm-empty">{t["teams_none"]}</p>'
        filters = f'<button type="button" aria-pressed="true" data-div="all">{t["all"]}</button>' + "".join(
            f'<button type="button" aria-pressed="false" data-div="{d}">{d}</button>' for d in DIVS)
        blocks = []
        for d in DIVS:
            rows = [x for x in y["teams"] if x["div"] == d]
            if not rows: continue
            trs = "".join(f'<tr{POD if x["pos"] <= 3 else ""}><td>{x["pos"]}</td><td>{esc(x["team"])}</td><td>{nation(x["nation"])}</td></tr>' for x in rows)
            blocks.append(f'''        <div class="tm-div" data-div="{d}">
          <h3>{d} <span>{len(rows)} {t["teams"]}</span></h3>
          <table><thead><tr><th scope="col">{t["pos"]}</th><th scope="col">{t["team"]}</th><th scope="col">{t["nation"]}</th></tr></thead><tbody>{trs}</tbody></table>
        </div>''')
        return f'''      <div class="tm-tools">
        <div class="ab-faq__filters" role="group" aria-label="{t["years"]} {y["year"]}">{filters}</div>
        <label class="ab-faq__search"><span class="sr">{t["search_l"]}</span>{SEARCH}<input type="search" placeholder="{t["search_ph"]}" autocomplete="off" data-team-search></label>
      </div>
      <div class="tm-divs">
{chr(10).join(blocks)}
      </div>
      <p class="tm-note" data-team-none hidden>{t["none"]}</p>'''
    def past(y):
        dates = (y.get("dates") or {}).get(k)
        more = f'<a class="link" href="{y["channel"]}" rel="noopener">{t["finals_more"]} {ARROW}</a>' if y.get("channel") and y["finals"] else ""
        return f'''    <div class="tm-year" role="tabpanel" tabindex="0" id="y{y["year"]}" aria-labelledby="yt-{y["year"]}" data-archive hidden>
      <h2 class="tm-year__meta">Paganello {y["year"]} · {y["edition"]}{" · " + dates if dates else ""}</h2>
{teams_block(y)}
      <div class="tm-finals__head"><h3>{t["finals_h"]} {y["year"]}</h3>{more}</div>
{finals(y)}
    </div>'''
    panels = cur + "\n" + "\n".join(past(y) for y in ARCHIVE)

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
<link rel="stylesheet" href="{r}css/about.css?v={V}">
<link rel="stylesheet" href="{r}css/teams.css?v={V}">
<script src="{r}js/phase.js?v={V}"></script>
</head>
<body>
<!-- Generato da build-teams.py: modifica testi e dati lì e in data/teams-archive.json, non qui -->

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
    {menulinks}
  </div>
</header>

<main id="contenuto">

<!-- 1 · Testata -->
<section class="ed-head rf-head" aria-labelledby="tm-title" data-hero>
  <div class="ed-head__in">
    <div class="ed-head__copy">
      <p class="rf-kicker">{t["kicker"]}</p>
      <h1 id="tm-title">{t["h1"]}</h1>
      <p class="rf-lead">{t["lead"]}</p>
    </div>
    <img class="rf-head__ill" src="{r}img/figma/naive-lisca.svg" alt="" width="140" height="140">
  </div>
</section>

<!-- 2 · Un anno alla volta: l'anno in corso segue la fase; gli altri sono l'archivio (in futuro un URL per anno, /teams/2026) -->
<section class="ed-sec tm" aria-label="{t["years"]}">
  <div class="tm-years" data-tabs>
    <div class="ed-prog__tabs tm-tabs" role="tablist" aria-label="{t["years"]}">
{tabs}
    </div>
{panels}
  </div>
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
<script src="{r}js/teams.js?v={V}" defer></script>
</body>
</html>
'''

(here / "teams.html").write_text(page("en"), encoding="utf-8")
(here / "it" / "teams.html").write_text(page("it"), encoding="utf-8")
print("ok: teams.html, it/teams.html")
