"""Usage: python run.py ledger.xlsx [--start 2025-04-01 --end 2026-03-31] [--out output] [--company "NAME"] [--date "10th November 2026"]"""
import argparse
from pathlib import Path
from fsgen.pipeline import generate

ap = argparse.ArgumentParser()
ap.add_argument("ledger")
ap.add_argument("--start"), ap.add_argument("--end")
ap.add_argument("--out", default="output")
ap.add_argument("--company", required=True)
ap.add_argument("--place")
ap.add_argument("--date", default="", help="approval date text printed under the statements")
a = ap.parse_args()
if not Path(a.ledger).exists():
    raise SystemExit(f"File not found: {a.ledger}  (put the ledger next to run.py or give the full path)")
res = generate(a.ledger, a.out, a.start, a.end, company=a.company, approval_date=a.date, place=a.place)
for w in res["warnings"]:
    print("WARNING:", w)
if not res["ok"]:
    for e in res["errors"]:
        print("ERROR:", e)
    raise SystemExit(1)
print("Generated:", res["paths"]["workbook"])