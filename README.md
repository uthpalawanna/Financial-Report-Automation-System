# FRAS - System 1: Financial Statement Generator

Upload a company ledger -> get four Excel files in a fixed standard format:
`Profit_and_Loss.xlsx`, `Statement_of_Financial_Position.xlsx`, `Cash_Flow_Statement.xlsx`, `Notes_to_Financial_Statements.xlsx`.

## Run
    pip install -r requirements.txt
    python sample_data/make_sample.py                       # creates the sample ledger
    python run.py sample_data/sample_ledger.xlsx --out output
    python run.py my_ledger.xlsx --start 2026-01-01 --end 2026-12-31 --company "My Company (Pvt) Ltd"
    python -m pytest -q

## Ledger format (one row per entry)
Date | Account Code | Account Name | Description | Reference | Debit | Credit
Other common headings (Dr, Cr, GL Code, Txn Date, Narration ...) are mapped automatically - see fsgen/ingest.py.

## How it works
1. `ingest.py` - read .xlsx/.csv, map columns, validate (dates, codes, numbers, debits = credits)
2. `ledger.py` - balances by account-code group (ranges in `config/account_groups.json`)
3. `statements.py` - P&L, financial position, indirect cash flow, equity movement
4. `excel_export.py` - writes the four files; totals are Excel formulas
5. `pipeline.py` - runs everything and stops if a cross-check fails

## Assumptions to confirm
- Account-code ranges (config/account_groups.json) must match the company's chart of accounts.
- The ledger must contain the previous period (or opening balances dated before the period start) so the comparative column and cash flow movements are correct.
- Borrowings are all shown as non-current; interest paid = finance costs; tax is in "Income tax payable".
- Note 1 text is template wording and must be edited by the company.
