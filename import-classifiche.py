# Importa le classifiche finali 2017–2026 dal file Excel dell'organizzazione in data/teams-archive.json.
# Uso: python3 import-classifiche.py "<percorso del file .xlsx>"   (dalla cartella prototipo/sito)
# Legge un foglio per anno (colonne Categoria, Pos., Squadra, Nazionalità) e il blocco "Vincitori Spirit of the Game".
# Tiene dell'archivio esistente i video delle finali e il canale YouTube di ogni anno.
# Le note tecniche del file (come sono state ricostruite le classifiche) NON vanno nel sito.
# Nessuna libreria esterna: il file .xlsx si legge come zip di XML.

import json, re, sys, zipfile, xml.etree.ElementTree as E
from pathlib import Path

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"

def sheets(path):
    z = zipfile.ZipFile(path)
    ss = [''.join(t.text or '' for t in si.iter(M + 't')) for si in E.fromstring(z.read('xl/sharedStrings.xml'))]
    rels = {r.get('Id'): r.get('Target') for r in E.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out = {}
    for s in E.fromstring(z.read('xl/workbook.xml')).iter(M + 'sheet'):
        target = rels[s.get(RID)].lstrip('/')
        target = target if target.startswith('xl/') else 'xl/' + target
        rows = []
        for r in E.fromstring(z.read(target)).iter(M + 'row'):
            row = {}
            for c in r:
                col = re.match(r'[A-Z]+', c.get('r')).group(); v = c.find(M + 'v')
                x = v.text if v is not None else ''
                if c.get('t') == 's': x = ss[int(x)]
                elif c.get('t') == 'inlineStr': x = ''.join(t.text or '' for t in c.iter(M + 't'))
                row[col] = x
            rows.append([row.get(k, '') for k in 'ABCDE'])
        out[s.get('name')] = rows
    return out

DIV = {"Under 20": "U20", "Under 17": "U17", "Under 15": "U15"}
NATION = {"Italia": "IT", "Germania": "DE", "Internazionale": "INT", "Svizzera": "CH", "Regno Unito": "GB",
          "Stati Uniti": "US", "Austria": "AT", "Rep. Ceca": "CZ", "Francia": "FR", "Svezia": "SE", "Spagna": "ES",
          "Ucraina": "UA", "Irlanda": "IE", "Finlandia": "FI", "Polonia": "PL", "Belgio": "BE", "Paesi Bassi": "NL",
          "Singapore": "SG", "Slovacchia": "SK", "Danimarca": "DK", "Libano": "LB", "Colombia": "CO", "Slovenia": "SI",
          "Turchia": "TR", "Canada": "CA", "Egitto": "EG", "Lettonia": "LV"}
MONTHS = {"gennaio": "January", "febbraio": "February", "marzo": "March", "aprile": "April", "maggio": "May",
          "giugno": "June", "luglio": "July", "agosto": "August", "settembre": "September", "ottobre": "October",
          "novembre": "November", "dicembre": "December"}
# Premi Spirit su cui il file stesso segnala due vincitori possibili: da confermare con l'organizzazione
SOTG_CHECK = {(2017, "Mixed"), (2021, "U17"), (2023, "Mixed")}

# Stessa squadra con un nome diverso tra il blocco Spirit e la classifica
ALIAS = {(2023, "Werfwölfe and Friends"): "Werfwölfe", (2023, "Bologna Flying Disc All Inclusive"): "BFD All Inclusive",
         (2019, "German Master National Team (Meehr)"): "German Master"}

def clean(s): return re.sub(r"\s+", " ", s.replace("\u2060", "")).strip()
def key(s): return re.sub(r"[^a-z0-9]", "", clean(s).lower())

def year_of(name, rows):
    year = int(name)
    title = rows[0][0]
    m = re.search(r"\((?:Pasqua, |Edizione speciale autunnale, )([^)]*)\)", title)
    dates = None
    if m:
        it = m.group(1).replace(" – ", "–")
        en = it
        for a, b in MONTHS.items(): en = en.replace(a, b)
        dates = {"it": f"{it} {year}", "en": f"{en} {year}"}
    special = "autunnale" in title
    sotg = {}
    if "Vincitori Spirit of the Game (SOTG)" in [r[0] for r in rows]:
        i = [r[0] for r in rows].index("Vincitori Spirit of the Game (SOTG)")
        for r in rows[i + 1:]:
            if not r[0]: break
            team = re.sub(r"\s*\((?:\d|da |su )[^()]*(?:\([^()]*\)[^()]*)*\)\s*$", "", r[1]).strip()
            sotg[DIV.get(r[0], r[0])] = ALIAS.get((year, team), team)
    teams = []
    for r in rows:
        if not (r[1] and r[1][0].isdigit()) or not r[2]: continue
        div = DIV.get(r[0], r[0])
        p = r[1].replace("°", "")
        lo = int(p.split("–")[0])
        t = {"div": div, "pos": lo, "team": clean(r[2]), "nation": NATION.get(r[3], "")}
        if r[3] and r[3] not in NATION: print(f"  {year}: nazione sconosciuta {r[3]!r}")
        if "–" in p: t["tie"] = p   # pari merito, es. "17–18"
        teams.append(t)
    for d, name in sotg.items():
        hit = [t for t in teams if t["div"] == d and key(t["team"]) == key(name)] or \
              [t for t in teams if t["div"] == d and key(t["team"]).startswith(key(name))]
        if not hit: print(f"  {year} {d}: premio Spirit a {name!r} non trovato nella classifica"); continue
        hit[0]["sotg"] = True
        if (year, d) in SOTG_CHECK: hit[0]["sotg_check"] = True
    return {"year": year, "dates": dates, "special": special, "teams": teams}

def main(path):
    here = Path(__file__).parent
    dest = here / "data" / "teams-archive.json"
    prev = json.loads(dest.read_text(encoding="utf-8"))
    old = {y["year"]: y for y in prev["years"]}
    years = []
    for name, rows in sheets(path).items():
        if not name.isdigit(): continue
        y = year_of(name, rows)
        o = old.get(y["year"], {})
        if not y["dates"] and o.get("dates"): y["dates"] = o["dates"]
        years.append({"year": y["year"], "dates": y["dates"], "special": y["special"],
                      "channel": o.get("channel"), "finals": o.get("finals") or [], "teams": y["teams"]})
        print(f"{y['year']}: {len(y['teams'])} squadre, {sum(1 for t in y['teams'] if t.get('sotg'))} premi Spirit")
    years.append({"year": 2020, "cancelled": True, "finals": [], "teams": []})
    years.sort(key=lambda y: -y["year"])
    data = {
        "_note": ("Archivio delle edizioni passate (in futuro dal CMS/DB). Squadre, piazzamenti, nazioni e premi Spirit "
                  "2017–2026 dal file dell'organizzazione 'Classifiche_Finali_Paganello_2017_2026.xlsx' (dicembre 2026), "
                  "importati con import-classifiche.py. Nazione vuota = non rilevata. tie = pari merito. "
                  "sotg_check = premio Spirit da confermare. 2020: edizione annullata. Video delle finali da youtube.com/@ULTIdotTV."),
        "years": years,
    }
    # L'albo d'oro 1991–2016 (solo vincitori) non viene dal file Excel: si conserva com'è
    for k in ("_note_honours", "honours"):
        if k in prev: data[k] = prev[k]
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok:", dest)

if __name__ == "__main__":
    main(sys.argv[1])
