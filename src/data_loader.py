"""Load and validate structured financial data for Fundtrinsic."""

from __future__ import annotations

from io import BytesIO

import pandas as pd

REQUIRED_COLUMNS = {"year", "revenue", "ebitda", "pat"}


def load_financials(source: str | BytesIO) -> pd.DataFrame:
    """Load a CSV file and validate the minimum financial data schema."""
    frame = pd.read_csv(source)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(sorted(missing))
        )

    frame["year"] = pd.to_numeric(frame["year"], errors="coerce")
    for column in frame.columns:
        if column != "year":
            frame[column] = pd.to_numeric(frame[column], errors="coerce")

    frame = frame.dropna(subset=["year"]).sort_values("year").reset_index(drop=True)
    if frame.empty:
        raise ValueError("The uploaded file does not contain any valid financial years.")

    return frame
