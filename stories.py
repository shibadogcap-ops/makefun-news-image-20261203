"""THE THURSDAY LEDGER - 3 DECEMBER 2026 edition story data."""

ALLOWED = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 # % & + , - . / : · !")

STORIES = [
    # LEADS
    {
        "n": 1, "region": "MIDDLE EAST", "field": "CONFLICT",
        "headline": ["BLAST OVER", "RIYADH"],
        "body": ["A LOUD BOOM SHOOK CENTRAL RIYADH", "AS AIR DEFENCES DOWNED A HOUTHI", "CRUISE MISSILE. SMOKE OVER OLAYA."],
        "summary": "", "outlet": "REUTERS + SPA", "tag": "REUTERS + SPA · DEVELOPING",
        "status": "DEVELOPING", "hour_utc": 23, "pin": "ASIA",
    },
    {
        "n": 2, "region": "N AMERICA", "field": "JUSTICE",
        "headline": ["EXECUTION TODAY"],
        "body": ["FORT HOOD GUNMAN FACES", "FIRING SQUAD AT 1 PM CT"],
        "summary": "", "outlet": "NBC + PBS", "tag": "NBC + PBS · DEVELOPING",
        "status": "DEVELOPING", "hour_utc": 19, "pin": "N AMERICA",
    },
    {
        "n": 3, "region": "N AMERICA", "field": "TECHNOLOGY",
        "headline": ["HUANG TESTIFIES"],
        "body": ["NVIDIA CHIEF FACES SENATE", "OVER AI EXPORT CURBS"],
        "summary": "", "outlet": "PBS + NPR", "tag": "PBS + NPR · DEVELOPING",
        "status": "DEVELOPING", "hour_utc": 15, "pin": "N AMERICA",
    },
    # CARDS
    {
        "n": 4, "region": "MIDDLE EAST", "field": "CONFLICT",
        "headline": ["HORMUZ", "FLARES UP"],
        "body": [], "summary": "SEA WAR GROWS", "outlet": "INN + CNN", "tag": "INN + CNN",
        "status": "DEVELOPING", "hour_utc": 0, "pin": "ASIA",
    },
    {
        "n": 5, "region": "N AMERICA", "field": "POLITICS",
        "headline": ["HEGSETH", "UNDER FIRE"],
        "body": [], "summary": "TRUMP PROBING", "outlet": "JPOST + HT", "tag": "JPOST + HT",
        "status": "REPORTED", "hour_utc": 1, "pin": "N AMERICA",
    },
    {
        "n": 6, "region": "ASIA-PACIFIC", "field": "POLITICS",
        "headline": ["KIM HEADS", "HOME"],
        "body": [], "summary": "AFTER XI SUMMIT", "outlet": "JOONGANG + KYODO", "tag": "JOONGANG",
        "status": "CONFIRMED", "hour_utc": 23, "pin": "ASIA",
    },
    {
        "n": 7, "region": "AFRICA", "field": "POLITICS",
        "headline": ["GHANA", "SUMMIT"],
        "body": [], "summary": "13 LEADERS MEET", "outlet": "MODERN GHANA + CITI", "tag": "MODERN GHANA",
        "status": "CONFIRMED", "hour_utc": None, "pin": "AFRICA",
    },
    {
        "n": 8, "region": "ASIA-PACIFIC", "field": "ECONOMY",
        "headline": ["BANK", "STRIKE"],
        "body": [], "summary": "15,000 WALK OUT", "outlet": "ET + TIPRANKS", "tag": "ET + TIPRANKS",
        "status": "CONFIRMED", "hour_utc": None, "pin": "ASIA",
    },
    {
        "n": 9, "region": "EUROPE", "field": "SPORT",
        "headline": ["NEWCASTLE", "DUMP UTD"],
        "body": [], "summary": "2-1 AT ST JAMES", "outlet": "GUARDIAN + SKY", "tag": "GUARDIAN",
        "status": "CONFIRMED", "hour_utc": 22, "pin": "EUROPE",
    },
    {
        "n": 10, "region": "EUROPE", "field": "ECONOMY",
        "headline": ["RAIL ORDER", "RECORD 149"],
        "body": [], "summary": "149 NEW TRAINS", "outlet": "BBC + GOV.UK", "tag": "BBC + GOV.UK",
        "status": "CONFIRMED", "hour_utc": 22, "pin": "EUROPE",
    },
    {
        "n": 11, "region": "EUROPE", "field": "CLIMATE",
        "headline": ["HYDROGEN", "AUCTION"],
        "body": [], "summary": "EUR 500M OPENS", "outlet": "FUELCELLWORKS + BOTH2NIA", "tag": "FUELCELLWORKS",
        "status": "CONFIRMED", "hour_utc": None, "pin": "EUROPE",
    },
    {
        "n": 12, "region": "ASIA-PACIFIC", "field": "ECONOMY",
        "headline": ["YEN TALKS", "TONIGHT"],
        "body": [], "summary": "YEN PAST 160", "outlet": "TV ASAHI + MITRADE", "tag": "TV ASAHI",
        "status": "CONFIRMED", "hour_utc": 14, "pin": "ASIA",
    },
    {
        "n": 13, "region": "ASIA-PACIFIC", "field": "ECONOMY",
        "headline": ["SEBI EASES", "KYC RULES"],
        "body": [], "summary": "NRIS GO DIGITAL", "outlet": "ET + TAXUPDATE", "tag": "TAXUPDATE",
        "status": "CONFIRMED", "hour_utc": None, "pin": "ASIA",
    },
    # ALSO-ON
    {
        "n": 14, "region": "ASIA-PACIFIC", "field": "SOCIETY",
        "headline": "BHOPAL 42 YEARS", "body": [], "summary": "",
        "outlet": "FREE PRESS + JAGRAN", "tag": "FREE PRESS", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 15, "region": "EUROPE", "field": "CULTURE",
        "headline": "LONDON TREE LIT", "body": [], "summary": "",
        "outlet": "LONDON FOR CHEAP + LONDON XMAS", "tag": "LONDON FOR CHEAP", "status": "CONFIRMED",
        "hour_utc": 18, "pin": None,
    },
    {
        "n": 16, "region": "EUROPE", "field": "SPORT",
        "headline": "BARCA WIN 2-1", "body": [], "summary": "",
        "outlet": "ESPN + PITCHLAB", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 17, "region": "EUROPE", "field": "SPORT",
        "headline": "LIVERPOOL WIN", "body": [], "summary": "",
        "outlet": "ESPN + METROPUNCH", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 18, "region": "EUROPE", "field": "SPORT",
        "headline": "MAN CITY WIN 2-0", "body": [], "summary": "",
        "outlet": "ESPN + BBC", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 19, "region": "EUROPE", "field": "SPORT",
        "headline": "CHELSEA WIN 2-1", "body": [], "summary": "",
        "outlet": "ESPN + BEIN SPORTS", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 20, "region": "EUROPE", "field": "SPORT",
        "headline": "VILLA END SLUMP", "body": [], "summary": "",
        "outlet": "ESPN + SKY", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 21, "region": "EUROPE", "field": "SPORT",
        "headline": "ARSENAL HELD 1-1", "body": [], "summary": "",
        "outlet": "ESPN + BBC", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 22, "region": "EUROPE", "field": "SPORT",
        "headline": "HULL HOLD FOREST", "body": [], "summary": "",
        "outlet": "ESPN + BBC", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": 22, "pin": None,
    },
    {
        "n": 23, "region": "MIDDLE EAST", "field": "POLITICS",
        "headline": "IRAQ-IRAN CALL", "body": [], "summary": "",
        "outlet": "AL ARABIYA + APA.AZ", "tag": "AL ARABIYA", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 24, "region": "ASIA-PACIFIC", "field": "WEATHER",
        "headline": "SNOW SNARLS JETS", "body": [], "summary": "",
        "outlet": "DEEP ARRIVAL + TABINOMEMO", "tag": "DEEP ARRIVAL", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 25, "region": "ASIA-PACIFIC", "field": "WEATHER",
        "headline": "SAPPORO SNOWFALL", "body": [], "summary": "",
        "outlet": "RUSTOURISM + WEATHERNEWS", "tag": "RUSTOURISM", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 26, "region": "EUROPE", "field": "POLITICS",
        "headline": "EU COUNCIL MEETS", "body": [], "summary": "",
        "outlet": "CONSILIUM", "tag": "CONSILIUM", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 27, "region": "EUROPE", "field": "POLITICS",
        "headline": "EU LEFT CORNERED", "body": [], "summary": "",
        "outlet": "POLITICO + MEZHA", "tag": "POLITICO", "status": "REPORTED",
        "hour_utc": 23, "pin": None,
    },
    {
        "n": 28, "region": "N AMERICA", "field": "SCIENCE",
        "headline": "BUTTERFLY HUES", "body": [], "summary": "",
        "outlet": "PHYS.ORG + PARALLAX", "tag": "PHYS.ORG", "status": "CONFIRMED",
        "hour_utc": 19, "pin": None,
    },
    {
        "n": 29, "region": "ASIA-PACIFIC", "field": "POLITICS",
        "headline": "US PRESSES JAPAN", "body": [], "summary": "",
        "outlet": "MAINICHI + NHK WORLD", "tag": "MAINICHI", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
    {
        "n": 30, "region": "N AMERICA", "field": "SPORT",
        "headline": "CHIEFS AT RAMS", "body": [], "summary": "",
        "outlet": "ESPN + PFR", "tag": "ESPN", "status": "CONFIRMED",
        "hour_utc": None, "pin": None,
    },
]

LEADS = STORIES[0:3]
CARDS = STORIES[3:13]
ALSO_ON = STORIES[13:30]

NUMBERS = [
    {"value": "15,000", "label": "IDBI STRIKERS", "story_n": 8},
    {"value": "EUR 500M", "label": "EU HYDROGEN FUND", "story_n": 11},
    {"value": "161", "label": "YEN PER DOLLAR", "story_n": 12},
    {"value": "42", "label": "BHOPAL YEARS ON", "story_n": 14},
    {"value": "11", "label": "UTD WINLESS RUN", "story_n": 9},
]

EXCLUSIONS = [
    {"name": "WAKAYAMA QUAKE", "note": "DATED 3 DEC 2021"},
    {"name": "SANDERS AI SPEECH", "note": "DATED 2 DEC"},
    {"name": "HAITI HOSPITAL", "note": "DATED 2 DEC"},
    {"name": "RUBIO ON IRAN", "note": "DATED 2 DEC"},
]

DATE_CHECK_LINES = [
    "DATE CHECK - NOT IN: WAKAYAMA QUAKE, 3 DEC 2021. SANDERS AI, 2 DEC.",
    "HAITI HOSPITAL, 2 DEC. RUBIO ON IRAN, 2 DEC. ALL ELSE DATED 3 DEC 2026.",
]


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from _strings(v)


def validate():
    assert len(STORIES) == 30, "story count"
    for i, s in enumerate(STORIES, 1):
        assert s["n"] == i, f"n order at {i}"
        for k in ("region", "field", "outlet", "status"):
            assert s[k], f"missing {k} on {i}"
        assert s["status"] in ("CONFIRMED", "REPORTED", "DEVELOPING"), f"status {i}"
        assert s["hour_utc"] is None or 0 <= s["hour_utc"] <= 23, f"hour {i}"
        assert s["pin"] in ("ASIA", "N AMERICA", "EUROPE", "AFRICA", None), f"pin {i}"
    # lead A
    a = STORIES[0]
    assert len(a["headline"]) == 2 and all(len(h) <= 12 for h in a["headline"]), "lead A headline"
    assert len(a["body"]) == 3 and all(len(b) <= 33 for b in a["body"]), "lead A body"
    # leads B/C
    for s in STORIES[1:3]:
        assert len(s["headline"]) == 1 and len(s["headline"][0]) <= 15, f"lead headline {s['n']}"
        assert len(s["body"]) == 2 and all(len(b) <= 26 for b in s["body"]), f"lead body {s['n']}"
    # cards
    for s in STORIES[3:13]:
        assert len(s["headline"]) == 2 and all(len(h) <= 10 for h in s["headline"]), f"card headline {s['n']}"
        assert len(s["summary"]) <= 15, f"card summary {s['n']}"
    # also-on
    for s in STORIES[13:30]:
        assert isinstance(s["headline"], str) and len(s["headline"]) <= 16, f"also-on {s['n']}"
    # numbers
    assert len(NUMBERS) == 5
    for d in NUMBERS:
        assert len(d["value"]) <= 8 and len(d["label"]) <= 16, "numbers"
    # exclusions / date check
    assert len(EXCLUSIONS) == 4
    assert len(DATE_CHECK_LINES) == 2 and all(len(l) <= 78 for l in DATE_CHECK_LINES), "date check"
    for st in _strings([STORIES, NUMBERS, EXCLUSIONS, DATE_CHECK_LINES]):
        bad = set(st) - ALLOWED
        assert not bad, f"bad chars {bad} in {st!r}"


if __name__ == "__main__":
    validate()
    outlets = {s["outlet"].split(" + ")[0] for s in STORIES}
    outlets |= {p for s in STORIES for p in s["outlet"].split(" + ")}
    print("VALIDATE OK")
    print(f"stories={len(STORIES)} outlets={len(outlets)} regions={len({s['region'] for s in STORIES})} fields={len({s['field'] for s in STORIES})} pinned={sum(1 for s in STORIES if s['pin'])}")
