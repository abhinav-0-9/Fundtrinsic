# Fundtrinsic

**Fundamental + Intrinsic**  
*Understand the business. Evaluate the evidence. Track what changes.*

Fundtrinsic is an early-stage Indian equity research and thesis-tracking workspace. Its purpose is to help researchers understand a business, evaluate disclosed evidence, and monitor how the evidence changes over time.

## Product principles

- Evidence before interpretation.
- Separate reported facts, management commentary and Fundtrinsic analysis.
- Link material claims to original documents and, where possible, page or transcript-section references.
- Preserve publication dates, retrieval timestamps and reporting periods.
- Do not silently fill missing financial data or present estimates as reported facts.
- Use sector-appropriate metrics rather than applying one ratio checklist to every business.
- Track thesis history, execution against management commentary, watch items and thesis-invalidating conditions.
- The initial product is a research and thesis-tracking tool, not a personalised investment-advice or buy/sell/hold recommendation service.

## Research workspace

The company page is organised into:

1. About the company and company history
2. Growth and revenue drivers
3. Industry analysis
4. Competitive advantage
5. Financial performance, red flags and green flags
6. MD&A and earnings-call insights
7. Our thesis: what is working, what is not, what needs monitoring and what could invalidate the thesis
8. Sources and evidence register

The current application is a **UI scaffold**. It does not yet retrieve live company data, exchange filings, market prices, news, annual reports or transcripts. Placeholder sections are intentional; company-specific facts must not be invented to make the page look complete.

## Technology foundation

- Python 3.11
- Streamlit for the first local interface
- Pandas and NumPy for data handling and calculations
- Plotly for interactive charts (to be introduced with verified datasets)
- SQLite for initial local persistence, with PostgreSQL considered later
- Modular source connectors so that data providers can be changed without rewriting the research interface

## Build roadmap

- [x] Initial Streamlit application shell
- [x] Company research page and agreed research-section scaffold
- [x] Evidence-first product principles and source-register requirements
- [ ] Company master and NSE/BSE identifier mapping
- [ ] Source-document ingestion and document storage
- [ ] Historical financial statements with validation and provenance
- [ ] Delayed/end-of-day market data from a provider whose licence permits intended display
- [ ] Corporate announcements, filings and news ingestion
- [ ] MD&A and earnings-call extraction with source references
- [ ] Evidence-backed red/green flags and dated thesis tracking
- [ ] Peer analysis and valuation workspace
- [ ] User accounts, deployment, security and compliance review

## Run locally

In the project's VS Code terminal, use the dedicated Conda environment:

```powershell
& "$env:USERPROFILE\anaconda3\Scripts\conda.exe" run -n fundtrinsic python -m pip install -r requirements.txt
& "$env:USERPROFILE\anaconda3\Scripts\conda.exe" run -n fundtrinsic python -m streamlit run app.py
```

If Anaconda is installed in a non-default folder, replace the path with the actual Anaconda installation location.

## Data rights and compliance

Access to an API does not automatically grant the right to publicly display or redistribute its data. Every market-data, news and document source must be checked for permitted use, attribution requirements, caching limits and redistribution rights before public release.

The product's intended scope does not by itself determine its regulatory status. Before a public or commercial launch, review the applicable SEBI requirements and obtain appropriate compliance advice for the actual features, content, distribution and business model.

## Project status

This is an early-stage foundation, not a production research platform. Data connectors, source validation, auditability, tests, security, deployment and compliance controls remain to be built.
