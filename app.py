"""Fundtrinsic: evidence-backed Indian equity research workspace.

This first research-page scaffold intentionally uses placeholders instead of
inventing company facts. Connect verified source documents before publishing
company-specific analysis.
"""
from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Fundtrinsic | Company Research",
    page_icon="F",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
      html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
      .stApp { background: #f5f7fa; }
      [data-testid="stSidebar"] { background: #101d32; }
      [data-testid="stSidebar"] * { color: #e8eef7 !important; }
      .brand { font-family: 'Manrope', sans-serif; font-size: 1.45rem; font-weight: 800; color: #ffffff; letter-spacing: -.7px; }
      .brand span { color: #55c5b2; }
      .eyebrow { color: #688096; text-transform: uppercase; letter-spacing: 1.2px; font-size: .72rem; font-weight: 700; }
      .muted { color: #718096; font-size: .9rem; }
      .panel { background: white; border: 1px solid #e7edf3; border-radius: 12px; padding: 18px 20px; margin: 8px 0 14px; }
      .panel h3 { margin: 0 0 8px; color: #17283e; font-size: 1.02rem; }
      .placeholder { color: #718096; font-size: .9rem; }
      .notice { background: #fff8e8; border: 1px solid #f4e3b8; color: #765b20; padding: 11px 14px; border-radius: 9px; font-size: .84rem; }
      .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1440px; }
    </style>
    """,
    unsafe_allow_html=True,
)

def section(title: str, purpose: str, status: str = "Not connected yet") -> None:
    st.markdown(
        f'<div class="panel"><h3>{title}</h3>'
        f'<div class="placeholder">{purpose}</div>'
        f'<div class="muted" style="margin-top:10px">Status: {status}</div></div>',
        unsafe_allow_html=True,
    )

with st.sidebar:
    st.markdown('<div class="brand">fund<span>trinsic</span></div>', unsafe_allow_html=True)
    st.caption("FUNDAMENTAL × INTRINSIC")
    st.markdown("---")
    st.caption("RESEARCH WORKSPACE")
    st.write("Company research")
    st.markdown("---")
    st.caption("EARLY ACCESS · FOUNDATION")
    st.caption("Evidence first. Interpretation second.")

st.markdown('<div class="eyebrow">INDIAN EQUITY RESEARCH WORKSPACE</div>', unsafe_allow_html=True)
st.title("Company research")
st.markdown(
    '<div class="muted">Understand the business. Evaluate the evidence. Track what changes.</div>',
    unsafe_allow_html=True,
)
st.write("")

company_query = st.text_input(
    "Search an Indian listed company",
    placeholder="Enter a company name or NSE symbol (e.g. Five-Star Business Finance)",
)
if company_query.strip():
    st.subheader(company_query.strip())
    st.caption("Company identity matching and verified company data will be connected in a later milestone.")
else:
    st.info("Search for a company to open its research workspace. Company facts will appear only after they are linked to verifiable sources.")

st.markdown(
    '<div class="notice">FOUNDATION BUILD · This version is a user-interface scaffold. '
    'It does not yet fetch live filings, prices, news, or company financials. '
    'No company-specific facts or investment recommendations are generated.</div>',
    unsafe_allow_html=True,
)
st.write("")

tabs = st.tabs([
    "Overview",
    "Business",
    "Industry",
    "Fundamentals",
    "Management commentary",
    "Our thesis",
    "Sources",
])

with tabs[0]:
    section("About the company", "Company description, listing details, key businesses and operating footprint will be populated from official company disclosures.")
    section("Company history", "A dated timeline of important milestones, acquisitions, capacity additions and strategic changes.")
    section("Business snapshot", "Revenue mix, segment contribution and operating metrics, each linked to its reporting period and source.")

with tabs[1]:
    section("Growth and revenue drivers", "Identify volume, pricing, distribution, product, geography and capacity-led growth drivers.")
    section("Competitive advantage", "Assess customer relationships, cost position, distribution, brand, switching costs and other evidence-backed advantages.")

with tabs[2]:
    section("Industry analysis", "Industry structure, demand drivers, regulation, value chain, capacity, cyclicality and relevant sector-specific metrics.")
    section("Peer context", "Compare the company with relevant listed peers using consistent definitions and reporting periods.")

with tabs[3]:
    section("Financial performance", "Historical income statement, balance sheet and cash-flow analysis with period labels and source references.")
    section("Green flags and red flags", "Each observation will include the evidence, interpretation, severity, trend and source—not just a generic ratio threshold.")
    section("Valuation workspace", "Valuation tools will be added after reliable financial and market-data inputs and their usage rights are established.")

with tabs[4]:
    section("Management discussion and analysis", "Extract key points from annual-report MD&A, preserving document, page and reporting-period references.")
    section("Earnings-call insights", "Track management commentary, guidance, changes in tone and follow-through across quarterly calls.")

with tabs[5]:
    section("What is working", "Evidence-backed developments supporting the current business thesis.")
    section("What is not working", "Execution gaps, deteriorating indicators and evidence that challenges the thesis.")
    section("What needs monitoring", "A dated watchlist of operating, financial, governance and industry indicators.")
    section("What could invalidate the thesis", "Explicit conditions that would require the research view to be reconsidered.")
    st.caption("The thesis is a research synthesis, not a buy, sell or hold recommendation.")

with tabs[6]:
    section("Source register", "Original annual reports, results, investor presentations, exchange filings, transcripts and other permitted sources.")
    section("Evidence standards", "Material claims should retain the source URL, document title, publication date, page or transcript section, retrieval timestamp and extraction status.")

st.markdown("---")
st.caption(
    "Fundtrinsic is an early-stage research tool. This build contains no live data. "
    "Verify source accuracy and data-use permissions before relying on or redistributing information."
)
