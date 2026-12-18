"""Usage: python run_tb.py ledger.xlsx --as-at 2026-03-31 [--start 2025-04-01] [--out Trial_Balance.xlsx]"""
import argparse
from pathlib import Path
from fsgen.ingest import load_ledger
from fsgen.trial_balance import trial_balance

ap = argparse.ArgumentParser()
ap.add_argument("ledger")
ap.add_argument("--as-at", help="include entries up to this date (YYYY-MM-DD)")
ap.add_argument("--start", help="include entries from this date (optional)")
ap.add_argument("--out", default="Trial_Balance.xlsx")
a = ap.parse_args()

if not Path(a.ledger).exists():
    raise SystemExit(f"File not found: {a.ledger}")
df, errors, warnings = load_ledger(a.ledger)
for w in warnings:
    print("WARNING:", w)
if errors:
    for e in errors:
        print("ERROR:", e)
    raise SystemExit(1)

tb = trial_balance(df, as_at=a.as_at, start=a.start)
tb.to_excel(a.out, index=False)
print(tb.to_string(index=False))
print("Saved:", a.out)