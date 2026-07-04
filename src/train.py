"""TRAIN: fit a classifier on a TIME-ORDERED split with the baseline stated next to it.

Stage 3 of the pipeline, and the core of the challenge. This is where the third common
AI-agent mistake happens: an agent will often default to scikit-learn's `train_test_split`
with `shuffle=True` (the default), a RANDOM split. For a time-series problem like this,
that is wrong: it lets the model train on rows from after the test period and evaluate on
rows from before it, silently leaking the future into training and inflating every number
that follows.

The only honest split here is CHRONOLOGICAL: sort by date, train on the earlier period,
test on the later period. This mirrors how the model will actually be used: predicting
tomorrow's trains from yesterday's history, never the other way around.

TODO:
  1. Load the feature matrix from data/processed/features.csv (needs the row dates;
     make sure load_clean.py / features.py preserve a date/datetime column through to here).
  2. Sort by date and split chronologically (e.g. last ~20% of the date range as test).
  3. Compute the baseline: "always predict on-time" accuracy, and the historical late-rate.
  4. Fit a scikit-learn classifier (LogisticRegression or RandomForestClassifier are good
     starting points) on the TRAIN split only.
  5. Persist the trained model to models/ via joblib.
  6. Hand off (model, X_test, y_test, baseline_accuracy) to evaluate.py.
"""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd

PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"
MODELS_DIR = Path(__file__).resolve().parent.parent / "models"

TEST_FRACTION = 0.2  # last 20% of the date range, by time, is held out


def load_features() -> pd.DataFrame:
    """Load the feature matrix written by features.py. Must retain a date column."""
    return pd.read_csv(PROCESSED_DIR / "features.csv")


def time_ordered_split(df: pd.DataFrame, date_col: str = "date", test_fraction: float = TEST_FRACTION):
    """Split chronologically: earlier dates train, later dates test.

    TODO: sort by date_col, then take the LAST `test_fraction` of rows (by date, not by
    row order) as the test set. Do NOT use sklearn's train_test_split with shuffle=True;
    that is the random split this stage exists to reject.

    Returns:
        (train_df, test_df)
    """
    raise NotImplementedError(
        "Implement time_ordered_split(): sort by date and hold out the LAST "
        f"{test_fraction:.0%} chronologically as the test set. No shuffling."
    )


def baseline_accuracy(y: pd.Series) -> float:
    """The 'always predict on-time' baseline: the bar the real model must beat."""
    return float((~y.astype(bool)).mean())


def fit_classifier(X_train: pd.DataFrame, y_train: pd.Series):
    """Fit a scikit-learn classifier on the TRAIN split only.

    TODO: pick a classifier (LogisticRegression / RandomForestClassifier are reasonable
    starting points), fit it on X_train/y_train, and return the fitted model.
    """
    raise NotImplementedError(
        "Implement fit_classifier(): fit a scikit-learn classifier on the training split."
    )


if __name__ == "__main__":
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    features = load_features()
    train_df, test_df = time_ordered_split(features)

    y_train = train_df["late_gt_5"]
    X_train = train_df.drop(columns=["late_gt_5", "date"], errors="ignore")

    print(f"Baseline ('always on-time') accuracy: {baseline_accuracy(train_df['late_gt_5']):.1%}")

    model = fit_classifier(X_train, y_train)
    joblib.dump(model, MODELS_DIR / "late_predictor.joblib")
    print(f"Trained model saved to {MODELS_DIR / 'late_predictor.joblib'}")
    print("Run `python -m src.evaluate` next for the honest test-set numbers.")
