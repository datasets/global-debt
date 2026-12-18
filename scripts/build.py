"""Build data/debt-by-country.csv from the IMF Global Debt Database series in archive/."""
import csv, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
SERIES = [("household_debt", "HH_ALL"), ("nonfinancial_corporate_debt", "NFC_ALL"),
          ("household_debt_loans_securities", "HH_LS"), ("nonfinancial_corporate_debt_loans_securities", "NFC_LS"), ("private_debt_loans_securities", "PVD_LS"),
          ("general_government_debt", "GG_DEBT_GDP"), ("central_government_debt", "CG_DEBT_GDP")]
names = {k: (v["label"] or k).strip() for k, v in json.load(open(os.path.join(A, "countries.json")))["countries"].items()}
vals = {}
for col, code in SERIES:
    for iso, years in json.load(open(os.path.join(A, f"{code}.json")))["values"][code].items():
        for y, v in years.items():
            if v is not None:
                vals.setdefault((iso, int(y)), {})[col] = v
with open(os.path.join(D, "debt-by-country.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["iso3", "country", "year"] + [c for c, _ in SERIES])
    for (iso, y), v in sorted(vals.items(), key=lambda kv: (names[kv[0][0]], kv[0][1])):
        w.writerow([iso, names[iso], y] + [f"{v[c]:.1f}" if c in v else "" for c, _ in SERIES])
print(len(vals), "rows;", len({k[0] for k in vals}), "economies")
