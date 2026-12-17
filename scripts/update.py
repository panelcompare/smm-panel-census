"""Refresh this mirror from panelcompare.com and rebuild the tables in README.md.

Usage: python scripts/update.py   (standard library only)
"""
import csv
import io
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://panelcompare.com/data/panel-census"
COUNTRY = {
    "IN": "India", "TR": "Turkey", "BR": "Brazil", "BD": "Bangladesh", "KR": "South Korea", "ID": "Indonesia",
    "PK": "Pakistan", "RU": "Russia", "EG": "Egypt", "NG": "Nigeria", "GB": "United Kingdom", "VN": "Vietnam",
    "TH": "Thailand", "MY": "Malaysia", "PH": "Philippines",
}
SOFTWARE = {
    "perfectpanel": "Perfect Panel", "custom": "Own software", "smartpanel": "SmartPanel", "socpanel": "Socpanel",
    "myrentalpanel": "My Rental Panel", "wordpress": "WordPress", "excelpanel": "ExcelPanel",
    "officialrentalpanel": "Official Rental Panel", "rentalpanel": "Rental Panel", "paneln": "PanelN",
}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "smm-panel-census-mirror"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---:" if i else "---" for i in range(len(head))) + "|"]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in row) + " |" for row in rows])


def put(text, name, body):
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"README marker {name} is missing")
    return pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


def main():
    doc = json.loads(get(BASE + ".json"))
    raw_csv = get(BASE + ".csv").decode("utf-8")
    t, day = doc["totals"], doc["totals"]["computedAt"][:10]
    rows = list(csv.DictReader(io.StringIO(raw_csv)))
    if len(rows) < 2000:
        raise SystemExit(f"only {len(rows)} rows, refusing to overwrite")

    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "snapshots").mkdir(exist_ok=True)
    (ROOT / "data/panel-census.csv").write_text(raw_csv, encoding="utf-8", newline="")
    (ROOT / f"snapshots/{day}.csv").write_text(raw_csv, encoding="utf-8", newline="")
    (ROOT / "data/totals.json").write_text(json.dumps(t, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    known, soft = t["countryKnown"], t["softwareKnown"]
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    text = put(text, "head", (
        f"**{t['live']:,} SMM panels were working on {day}**, out of {t['namesRead']:,} domains read. "
        f"Another {t['gone']:,} had closed, moved or been switched off."))
    text = put(text, "countries", table(["Market", "Live panels", f"Share of {known:,}"],
        [(COUNTRY.get(c["key"], c["key"]), c["n"], f"{100 * c['n'] / known:.1f}%") for c in t["countries"][:12]]))
    text = put(text, "software", table(["Software", "Live panels", f"Share of {soft:,}"],
        [(SOFTWARE.get(c["key"], c["key"]), f"{c['n']:,}", f"{100 * c['n'] / soft:.1f}%") for c in t["software"][:8]]))
    path.write_text(text, encoding="utf-8", newline="\n")
    print(day, t["live"], len(rows), "rows")


if __name__ == "__main__":
    main()
