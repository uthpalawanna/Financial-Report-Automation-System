"""FRAS - Financial Reporting and Reconciliation.   Run:  python -m streamlit run app.py
This file only builds the sidebar menu; the pages are dashboard.py and the files in the pages/ folder."""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent


def _page(*names):
    """First page file that exists (accepts both the numbered and the plain file names)."""
    return next((n for n in names if (ROOT / n).exists()), names[0])


pages = [
    st.Page("dashboard.py", title="Dashboard", icon="🏠", default=True),
    st.Page(_page("pages/2_Bank_Reconciliation.py", "pages/bank_reconcilation.py", "pages/bank_reconciliation.py"),
            title="Bank Reconciliation", icon="🏦"),
    st.Page(_page("pages/1_Financial_Statements.py", "pages/financial_statements.py"),
            title="Financial Statements", icon="📊"),
]
st.navigation(pages).run()