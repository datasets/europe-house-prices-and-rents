#!/usr/bin/env python3
"""House prices and rents in 29 European countries, by quarter since 2005, from Eurostat (tables prc_hpi_q and
prc_hicp_minr).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
# prices: all homes, new and existing, 2015 = 100; rents: what tenants pay (CP041) in the consumer price index, 2015 = 100
TABLES = {"prices": ("prc_hpi_q/Q.TOTAL.I15_Q./?format=TSV", "prc_hpi_q.tsv.gz", "freq,purchase,unit,geo", "Q,TOTAL,I15_Q"),
          "rents": ("prc_hicp_minr/M.I15.CP041./?format=TSV", "prc_hicp_minr-cp041.tsv.gz", "freq,unit,coicop18,geo", "M,I15,CP041")}
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "EA21": ("EA21", "Euro area"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), 
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IS": ("IS", "Iceland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "NO": ("NO", "Norway"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), "TR": ("TR", "Turkey")}
LEFT_OUT = {"EA", "EA19", "EA20", "EU", "EU28", "UK"}   # older make-ups of the areas; the UK stops in 2020
NOTE = {"b": "break", "d": "definition differs", "e": "estimate", "p": "provisional"}
live = "--offline" not in sys.argv; V = {}; flags = {}
for t, (path, raw, head, fixed) in TABLES.items():
    f = ROOT / "archive" / raw
    if live:
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(head.encode()) and b.count(b"\n") > 30, ("not the table", t, b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0)); time.sleep(2)
    r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == head + "\\TIME_PERIOD", h[0]
    for line in r:
        key, geo = line[0].rsplit(",", 1); assert key == fixed and (t, geo) not in V, line[0]; V[t, geo] = {}
        for p, v in zip(h[1:], line[1:]):
            v = v.split()
            if v and v[0] != ":":
                V[t, geo][p.strip()] = float(v[0]); assert set("".join(v[1:])) <= set(NOTE), ("new flag", v)
                if t == "prices" and v[1:]: flags[geo, p.strip()] = "; ".join(NOTE[x] for x in sorted("".join(v[1:])))
got = {g for t, g in V if t == "prices"}; assert got == set(GEO) | LEFT_OUT, ("countries changed", got ^ (set(GEO) | LEFT_OUT))
num = lambda q: int(q[:4]) * 4 + int(q[-1]); rows = []
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] not in ("EU27", "EA21"), t[1][1])):
    p, r = V["prices", g], V.get(("rents", g), {}); k = sorted(p)
    assert k and all(num(b) - num(a) == 1 for a, b in zip(k, k[1:])) and all(20 < v < 5000 for v in p.values()) and abs(sum(p[f"2015-Q{i}"] for i in (1, 2, 3, 4)) / 4 - 100) < .2, ("quarter missing or not 2015 = 100", g)
    if live and code in ("EU27", "EA21", "DE", "FR", "IT", "ES", "PL"): assert (datetime.date.today() - datetime.date(int(k[-1][:4]), int(k[-1][-1]) * 3 - 2, 1)).days <= 320, ("source has stopped", g, k[-1])
    for q in k:
        m = [r.get(f"{q[:4]}-{int(q[-1]) * 3 - i:02d}") for i in (2, 1, 0)]; b = f"{int(q[:4]) - 1}{q[4:]}"
        rows.append({"quarter": f"{q[:4]}-{int(q[-1]) * 3 - 2:02d}-01", "country_code": code, "country": name, "house_price_index": f"{p[q]:.2f}", "house_price_change_1_year_percent": f"{100 * p[q] / p[b] - 100:.1f}" if b in p else "", "rent_index": f"{sum(m) / 3:.2f}" if None not in m else "", "house_price_note": flags.get((g, q), "")})
with open(ROOT / "data" / "quarterly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["quarter"] for x in rows))
