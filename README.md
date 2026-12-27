# Fundtrinsic

**Fundamental × Intrinsic**  
*Invest in understanding.*

Fundtrinsic is an Indian equity research workspace focused on making company fundamentals easier to explore. The first milestone is a clean, research-oriented dashboard for company financials, key ratios and trends.

## Product direction

A modern, professional dashboard: polished enough to feel like a fintech product, but simple enough that the numbers and business analysis remain the focus.

## MVP roadmap

- [x] Streamlit application shell and dashboard layout
- [x] Illustrative demo company to demonstrate the experience
- [x] CSV upload pathway for bringing in structured financial data
- [ ] Build a verified financial data pipeline for Indian listed companies
- [ ] Add five-year financial statements and calculated ratios
- [ ] Add peer comparison and valuation tools

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Start the app:
   `streamlit run app.py`

## Data and research disclaimer

The built-in company figures are **fictional illustrative demo data** used only to demonstrate the interface. They are not actual company financials, market prices, forecasts or investment recommendations. Do not use them for investment decisions.

Before using or redistributing real company financial data, verify the source's licence and permitted use. Fundtrinsic will only connect to data sources whose terms allow the intended use.

## Project structure

```
Fundtrinsic/
├── app.py
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   └── financial_ratios.py
└── data/
    └── README.md
```

## Current scope

This is an early MVP foundation, not a production investment platform. Data validation, source attribution, security, testing and deployment hardening will be added as the product develops.
