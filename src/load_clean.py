"""LOAD + CLEAN: load the real delay data and make the on-time rate honest.

Stage 1 of the pipeline. Your job here is to load the raw Deutsche Bahn punctuality data
(see data/SOURCES.md for where to get it) and produce a clean DataFrame with a correctly
defined target. This is where the first, most common AI-agent mistake on this problem
happens; do not let it slide.

IMPORTANT, the target rule:
    Deutsche Bahn counts anything under 6 minutes as on time. So the correct rule is:
        late_gt_5 = delay_in_min > 5
    NOT `>= 5` (wrongly counts an exactly-5-minute train as late) and NOT `> 6` (wrongly
    drops exactly-6-minute trains, which ARE late). A one-character off-by-one here quietly
    shifts your whole class balance.

IMPORTANT, cancellations:
    A cancelled train (is_canceled == 1) has NO actual arrival time and therefore no
    delay_in_min. An agent will often default to treating a missing delay as 0 (on-time);
    this is wrong and inflates the on-time rate. Cancelled trains must be DROPPED from the
    late-prediction target (or explicitly flagged and reported separately), never silently
    counted as on-time.

TODO:
  1. Start with the bundled practice slice (data/bahn_delays.csv) to get the pipeline
     running, then point this at your real pull in data/raw/ for the final numbers.
  2. Parse scheduled_departure / planned_arrival / actual_arrival into real datetimes.
  3. Drop or flag cancellations correctly, see the docstring above.
  4. Define late_gt_5 = delay_in_min > 5 for every non-cancelled row.
  5. Report the honest on-time rate (this number should be believable; if it looks too
     good, you probably still have a leak).
  6. Write the cleaned DataFrame to data/processed/ for the features stage to read.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

LATE_THRESHOLD_MIN = 5  # late_gt_5 = delay_in_min > LATE_THRESHOLD_MIN (Deutsche Bahn's own line)


def load_raw(path: Path | None = None) -> pd.DataFrame:
    """Load the raw delay data pulled per data/SOURCES.md.

    TODO: point this at your actual raw file(s) in data/raw/. Handle whatever format your
    pull produced (CSV / Parquet / a Hugging Face `datasets` object saved to disk).
    """
    raise NotImplementedError(
        "Implement load_raw(): read your raw pull from data/raw/ into a DataFrame with at "
        "least scheduled_departure, planned_arrival, actual_arrival, delay_in_min, "
        "is_canceled, train_type, station."
    )


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the raw data and define the target honestly.

    TODO: implement the cleaning + target definition described in the module docstring.
    Do NOT count cancellations as on-time. Do NOT use actual_arrival as a feature later;
    it is fine to keep here for auditing, but features.py must not read it as an input.

    Returns:
        A DataFrame with (at least) a `late_gt_5` boolean column and cancellations either
        dropped or explicitly flagged in a separate column (e.g. `is_canceled`).
    """
    raise NotImplementedError(
        "Implement clean(): drop/flag cancellations correctly, define "
        "late_gt_5 = delay_in_min > 5, and report the honest on-time rate."
    )


def report_on_time_rate(df: pd.DataFrame) -> float:
    """Print and return the honest on-time rate after cleaning (sanity check)."""
    rate = 1.0 - df["late_gt_5"].mean()
    print(f"Honest on-time rate: {rate:.1%} (n={len(df)})")
    return rate


if __name__ == "__main__":
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    raw = load_raw()
    cleaned = clean(raw)
    report_on_time_rate(cleaned)
    cleaned.to_csv(PROCESSED_DIR / "cleaned.csv", index=False)
    print(f"Wrote {len(cleaned)} cleaned rows to {PROCESSED_DIR / 'cleaned.csv'}")
