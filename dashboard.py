"""FRAS - Dashboard (home page).  Run the app with:  python -m streamlit run app.py"""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent


def _page(*names):
    """First page file that exists (accepts both the numbered and the plain file names)."""
    return next((n for n in names if (ROOT / n).exists()), names[0])


FS_PAGE = _page("pages/1_Financial_Statements.py", "pages/financial_statements.py")
BR_PAGE = _page("pages/2_Bank_Reconciliation.py", "pages/bank_reconcilation.py", "pages/bank_reconciliation.py")

st.set_page_config(page_title="FRAS - Dashboard", page_icon="📚", layout="centered")
st.title("📚 Dashboard")
st.subheader("Financial statements and bank reconciliation in one system")
st.write("Work from the company ledger. Reconcile the bank first, post the adjusting entries, then generate the statements.")

c1, c2 = st.columns(2)
with c1:
    st.markdown("### 📊 Financial Statements")
    st.write("Upload the general ledger. Get the Statement of Financial Position, Profit & Loss, Cash Flow, "
             "Changes in Equity and Notes as one Word document or separate Excel files.")
    st.page_link(FS_PAGE, label="Open Financial Statements", icon="📊")
with c2:
    st.markdown("### 🏦 Bank Reconciliation")
    st.write("Upload the general ledger (or a cash ledger) and the bank statement. Get matched, unmatched and review "
             "items, the reconciliation statement and proposed adjusting entries.")
    st.page_link(BR_PAGE, label="Open Bank Reconciliation", icon="🏦")

st.divider()
st.markdown("""
**Recommended order**
1. **Bank Reconciliation** - upload the general ledger and the bank statement. The system takes the bank account lines out of the ledger itself.
2. Review the unmatched and review items. Download **Proposed Adjusting Entries** (bank charges, interest and other items missing from the books).
3. Add the approved entries to the general ledger.
4. **Financial Statements** - upload the updated general ledger and generate the statements.
""")