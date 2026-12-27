"""Transparent, reusable calculations for common fundamental ratios."""

from __future__ import annotations

import pandas as pd


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    """Divide two series while returning NaN for zero or missing denominators."""
    denominator = denominator.replace(0, float("nan"))
    return numerator / denominator


def calculate_ratios(financials: pd.DataFrame) -> pd.DataFrame:
    """Calculate a small set of ratios from annual financial statement columns.

    Expected columns (where available): year, revenue, ebitda, pat, total_equity,
    total_debt, finance_cost, total_assets, cfo, capex.
    Values should use a consistent unit, such as INR crore.
    """
    result = financials.copy()

    if {"ebitda", "revenue"}.issubset(result.columns):
        result["ebitda_margin"] = safe_divide(result["ebitda"], result["revenue"]) * 100

    if {"pat", "revenue"}.issubset(result.columns):
        result["pat_margin"] = safe_divide(result["pat"], result["revenue"]) * 100

    if {"pat", "total_equity"}.issubset(result.columns):
        result["roe"] = safe_divide(result["pat"], result["total_equity"]) * 100

    if {"total_debt", "total_equity"}.issubset(result.columns):
        result["debt_to_equity"] = safe_divide(result["total_debt"], result["total_equity"])

    if {"ebitda", "finance_cost"}.issubset(result.columns):
        result["interest_coverage"] = safe_divide(result["ebitda"], result["finance_cost"])

    if {"cfo", "pat"}.issubset(result.columns):
        result["cfo_to_pat"] = safe_divide(result["cfo"], result["pat"])

    if {"cfo", "capex"}.issubset(result.columns):
        result["free_cash_flow"] = result["cfo"] - result["capex"]

    return result


def calculate_cagr(start_value: float, end_value: float, periods: int) -> float | None:
    """Calculate CAGR; return None when the inputs do not support a valid CAGR."""
    if periods <= 0 or start_value <= 0 or end_value < 0:
        return None
    return ((end_value / start_value) ** (1 / periods) - 1) * 100
