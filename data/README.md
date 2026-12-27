# Financial data

This folder is reserved for data files that are approved for use in the project.

The app currently uses fictional in-app demo data. Do not add scraped, confidential, or unlicensed financial data.

## CSV upload schema

Minimum required columns:

- `year`
- `revenue`
- `ebitda`
- `pat`

Optional columns supported by the ratio module include `total_equity`, `total_debt`, `finance_cost`, `total_assets`, `cfo`, and `capex`.

Keep all monetary values in one consistent unit (for example, INR crore) and document the source and unit before using real data.
