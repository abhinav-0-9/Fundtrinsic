from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_loader import load_financials
from src.financial_ratios import calculate_ratios, calculate_cagr

st.set_page_config(
    page_title="Fundtrinsic | Equity Research",
    page_icon="F",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Lightweight styling: clean surfaces, restrained accents and readable data.
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
      html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
      .stApp { background: #f5f7fa; }
      [data-testid="stSidebar"] { background: #101d32; }
      [data-testid="stSidebar"] * { color: #e8eef7 !important; }
      .brand { font-family: 'Manrope', sans-serif; font-size: 1.45rem; font-weight: 800; color: #ffffff; letter-spacing: -0.7px; }
      .brand span { color: #55c5b2; }
      .muted { color: #718096; font-size: .88rem; }
      .eyebrow { color: #688096; text-transform: uppercase; letter-spacing: 1.2px; font-size: .72rem; font-weight: 700; }
      .metric-card { background: #ffffff; border: 1px solid #e7edf3; border-radius: 13px; padding: 17px 18px; min-height: 108px; }
      .metric-label { color: #718096; font-size: .8rem; font-weight: 600; }
      .metric-value { color: #14243a; font-family: 'Manrope', sans-serif; font-size: 1.55rem; font-weight: 800; margin-top: 7px; }
      .metric-note { color: #8493a5; font-size: .75rem; margin-top: 2px; }
      .section-title { color: #17283e; font-family: 'Manrope', sans-serif; font-size: 1.08rem; font-weight: 800; margin: .2rem 0 .15rem; }
      .notice { background: #fff8e8; border: 1px solid #f4e3b8; color: #765b20; padding: 11px 14px; border-radius: 9px; font-size: .82rem; }
      div[data-testid="stDataFrame"] { border: 1px solid #e7edf3; border-radius: 10px; overflow: hidden; }
      .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1440px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Fictional data used only to demonstrate the dashboard. Replace with verified data.
DEMO = pd.DataFrame(
    {
        "year": [2021, 2022, 2023, 2024, 2025, 2026],
        "revenue": [420, 485, 560, 642, 735, 842],
        "ebitda": [105, 126, 151, 180, 213, 253],
        "pat": [48, 57, 70, 84, 101, 121],
        "total_equity": [260, 302, 355, 421, 498, 590],
        "total_debt": [90, 82, 76, 68, 61, 54],
        "finance_cost": [12, 11, 10, 9, 8, 7],
        "cfo": [58, 62, 83, 96, 118, 139],
        "capex": [22, 25, 29, 33, 37, 42],
    }
)

if "financials" not in st.session_state:
    st.session_state.financials = DEMO.copy()
if "company_name" not in st.session_state:
    st.session_state.company_name = "Northstar Consumer Products (Demo)"
if "is_demo" not in st.session_state:
    st.session_state.is_demo = True

with st.sidebar:
    st.markdown('<div class="brand">fund<span>trinsic</span></div>', unsafe_allow_html=True)
    st.caption("FUNDAMENTAL × INTRINSIC")
    st.markdown("---")
    page = st.radio(
        "WORKSPACE",
        ["Company overview", "Financial statements", "Key ratios", "Data workspace"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.caption("EARLY ACCESS · MVP")
    st.caption("Built for fundamental investors.")

financials = st.session_state.financials
ratios = calculate_ratios(financials)
company = st.session_state.company_name
latest = ratios.iloc[-1]
previous = ratios.iloc[-2] if len(ratios) > 1 else latest
unit = "INR crore"

st.markdown('<div class="eyebrow">INDIAN EQUITY RESEARCH WORKSPACE</div>', unsafe_allow_html=True)
st.title(company)
st.markdown(
    '<div class="muted">A clear view of business performance, financial quality and operating trends.</div>',
    unsafe_allow_html=True,
)
st.write("")

if st.session_state.is_demo:
    st.markdown(
        '<div class="notice">DEMO MODE · All displayed company names and financial figures are fictional and illustrative. They are not actual market data.</div>',
        unsafe_allow_html=True,
    )
    st.write("")

if page == "Company overview":
    rev_cagr = calculate_cagr(float(financials.iloc[0]["revenue"]), float(latest["revenue"]), len(financials) - 1)
    pat_cagr = calculate_cagr(float(financials.iloc[0]["pat"]), float(latest["pat"]), len(financials) - 1)
    cards = [
        ("Revenue", f"₹{latest['revenue']:,.0f} Cr", f"FY {int(latest['year'])}"),
        ("EBITDA", f"₹{latest['ebitda']:,.0f} Cr", f"Margin {latest.get('ebitda_margin', float('nan')):.1f}%"),
        ("Profit after tax", f"₹{latest['pat']:,.0f} Cr", f"PAT margin {latest.get('pat_margin', float('nan')):.1f}%"),
        ("Revenue CAGR", f"{rev_cagr:.1f}%" if rev_cagr is not None else "—", f"{len(financials)-1}-year growth"),
        ("PAT CAGR", f"{pat_cagr:.1f}%" if pat_cagr is not None else "—", f"{len(financials)-1}-year growth"),
    ]
    cols = st.columns(5)
    for col, (label, value, note) in zip(cols, cards):
        with col:
            st.markdown(
                f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    left, right = st.columns([1.55, 1])
    with left:
        st.markdown('<div class="section-title">Growth & profitability</div>', unsafe_allow_html=True)
        chart_data = financials.melt(
            id_vars="year", value_vars=["revenue", "ebitda", "pat"],
            var_name="metric", value_name="value",
        )
        fig = px.line(
            chart_data, x="year", y="value", color="metric", markers=True,
            labels={"year": "Financial year", "value": f"Amount ({unit})", "metric": ""},
            color_discrete_map={"revenue": "#245b86", "ebitda": "#2b9d91", "pat": "#8a78bd"},
        )
        fig.update_layout(
            paper_bgcolor="white", plot_bgcolor="white", margin=dict(l=10, r=10, t=20, b=10),
            legend=dict(orientation="h", y=1.12, x=0), height=330,
            font=dict(family="DM Sans", color="#526276"),
        )
        fig.update_xaxes(showgrid=False, dtick=1)
        fig.update_yaxes(gridcolor="#edf1f5", zeroline=False)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown('<div class="section-title">Financial snapshot</div>', unsafe_allow_html=True)
        snapshot = ratios[["year", "ebitda_margin", "pat_margin", "roe", "debt_to_equity"]].tail(4).copy()
        snapshot.columns = ["Year", "EBITDA margin (%)", "PAT margin (%)", "ROE (%)", "Debt / equity (x)"]
        st.dataframe(snapshot.round(2), hide_index=True, use_container_width=True)
        st.caption("Ratios are calculated from the data loaded into this workspace.")

elif page == "Financial statements":
    st.markdown('<div class="section-title">Annual financials</div>', unsafe_allow_html=True)
    st.caption(f"All values in {unit}. Upload your own CSV in Data workspace to replace the demo dataset.")
    display_cols = [c for c in ["year", "revenue", "ebitda", "pat", "total_equity", "total_debt", "cfo", "capex"] if c in financials.columns]
    statement = financials[display_cols].sort_values("year", ascending=False).copy()
    statement.columns = [c.replace("_", " ").title() for c in statement.columns]
    st.dataframe(statement, hide_index=True, use_container_width=True)

elif page == "Key ratios":
    st.markdown('<div class="section-title">Operating and financial quality</div>', unsafe_allow_html=True)
    st.caption("Ratios are calculated only where the required input fields are available.")
    ratio_cols = [c for c in ["year", "ebitda_margin", "pat_margin", "roe", "debt_to_equity", "interest_coverage", "cfo_to_pat", "free_cash_flow"] if c in ratios.columns]
    ratio_view = ratios[ratio_cols].sort_values("year", ascending=False).copy()
    ratio_view.columns = [c.replace("_", " ").title() for c in ratio_view.columns]
    st.dataframe(ratio_view.round(2), hide_index=True, use_container_width=True)
    st.info("ROCE, valuation multiples and market-based ratios will be added after we establish a verified source for the required inputs.")

else:
    st.markdown('<div class="section-title">Bring your financial data</div>', unsafe_allow_html=True)
    st.write("Upload a structured CSV to explore your own company financials in the dashboard.")
    uploaded = st.file_uploader("Upload annual financials (CSV)", type=["csv"])
    company_name = st.text_input("Company name", value=company)
    st.caption("Required columns: year, revenue, ebitda, pat. Optional: total_equity, total_debt, finance_cost, cfo, capex.")
    if uploaded is not None:
        try:
            uploaded_data = load_financials(uploaded)
            st.success(f"Validated {len(uploaded_data)} annual records.")
            st.dataframe(uploaded_data, hide_index=True, use_container_width=True)
            if st.button("Use this dataset", type="primary"):
                st.session_state.financials = uploaded_data
                st.session_state.company_name = company_name.strip() or "Uploaded company"
                st.session_state.is_demo = False
                st.rerun()
        except Exception as exc:
            st.error(f"Could not load this file: {exc}")
    if st.button("Restore illustrative demo"):
        st.session_state.financials = DEMO.copy()
        st.session_state.company_name = "Northstar Consumer Products (Demo)"
        st.session_state.is_demo = True
        st.rerun()

st.markdown("---")
st.caption("Fundtrinsic is an early-stage research tool. Demo data is fictional. Always verify source data and calculations independently.")
