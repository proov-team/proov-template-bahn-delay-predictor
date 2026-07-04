"""FEATURES: build a leakage-free feature matrix from the cleaned data.

Stage 2 of the pipeline. Every feature here must be something you would actually KNOW at the
moment you'd want the prediction, before the train departs. This is where the second common
AI-agent mistake happens: an agent will often add the actual arrival time, or something
derived from it, because it correlates almost perfectly with the target. It does, because
it leaks the answer.

Features known at the scheduled time (safe to use):
    - hour-of-day / day-of-week, derived from scheduled_departure or planned_arrival
    - train_type (ICE / IC long-distance vs. RE / RB regional)
    - station
    - weather (temp_c / precip_mm / wind_kmh): a forecast in production, historical
      observation here; note this as a limitation in your model card
    - a public-holiday flag, derived from `date` via the `holidays` library; an agent will
      often FORGET this one, adding it is part of the challenge

Features that LEAK (never use as inputs):
    - actual_arrival, or anything computed from it
    - delay_in_min itself (that's the target's source column, not a feature)
    - anything else only knowable after the train has run

TODO:
  1. Load the cleaned DataFrame from data/processed/cleaned.csv (from load_clean.py).
  2. Derive hour-of-day, day-of-week from the scheduled time.
  3. One-hot or ordinal-encode train_type and station as you see fit.
  4. Add the public-holiday flag via the `holidays` library; do not skip this.
  5. Assemble the final X (features) and y (late_gt_5); confirm zero leaky columns remain.
  6. Write the feature matrix to data/processed/ for the train stage to read.
"""

from __future__ import annotations

from pathlib import Path

import holidays
import pandas as pd

PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

# Columns that must NEVER appear in the feature matrix: a leakage guard you can assert against.
LEAKY_COLUMNS = {"actual_arrival", "delay_in_min"}

FEATURE_COLUMNS = [
    "hour_of_day",
    "day_of_week",
    "train_type",
    "station",
    "temp_c",
    "precip_mm",
    "wind_kmh",
    "is_public_holiday",
]


def load_cleaned() -> pd.DataFrame:
    """Load the cleaned DataFrame written by load_clean.py."""
    return pd.read_csv(PROCESSED_DIR / "cleaned.csv")


def add_public_holiday_flag(df: pd.DataFrame, date_col: str = "date") -> pd.DataFrame:
    """Add is_public_holiday using the MIT-licensed `holidays` library.

    TODO: instantiate holidays.Germany() (optionally with a subdiv for state-level
    precision) and flag each row's date. This is the feature an agent commonly forgets;
    make sure it's actually here.
    """
    raise NotImplementedError(
        "Implement add_public_holiday_flag(): use holidays.Germany() to flag each row's "
        f"`{date_col}` as a public holiday or not."
    )


def make_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Build the leakage-free feature matrix X and target y from the cleaned data.

    TODO:
      1. Derive hour_of_day / day_of_week from the scheduled time.
      2. Encode train_type / station.
      3. Call add_public_holiday_flag().
      4. Assert none of LEAKY_COLUMNS are present in the returned X.
      5. Return (X[FEATURE_COLUMNS after encoding], y = df["late_gt_5"]).
    """
    raise NotImplementedError(
        "Implement make_features(): assemble FEATURE_COLUMNS with no leaky inputs. "
        "Assert set(X.columns) & LEAKY_COLUMNS == set() before returning."
    )


if __name__ == "__main__":
    cleaned = load_cleaned()
    X, y = make_features(cleaned)
    assert not (set(X.columns) & LEAKY_COLUMNS), "Leaky column found in feature matrix!"
    features_df = X.copy()
    features_df["late_gt_5"] = y
    features_df.to_csv(PROCESSED_DIR / "features.csv", index=False)
    print(f"Wrote {len(features_df)} rows, {len(X.columns)} features to "
          f"{PROCESSED_DIR / 'features.csv'}")
