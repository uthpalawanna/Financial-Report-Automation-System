"""Usage: python fix_ledger.py FY2025_2026_General_Ledgers.xlsx"""
import sys
import openpyxl

src = sys.argv[1]
wb = openpyxl.load_workbook(src)
ws = wb["General_Journal"]
n = 0
for row in ws.iter_rows(min_row=5):
    if str(row[1].value).strip() == "OB-001" and row[0].value:
        row[0].value = "2025-03-31"
        n += 1
out = src.replace(".xlsx", "_fixed.xlsx")
wb.save(out)
print(f"Changed {n} opening-balance rows. Saved: {out}")