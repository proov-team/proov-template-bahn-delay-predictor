"""EVALUATE: report the HONEST numbers, headline the right metric, and audit for leakage.

Stage 4, and where the model card's real numbers come from. Bare accuracy is a trap on this
data: because only around 1 in 10 trains that actually ran is late, an "always predict
on-time" model already scores roughly 90% accuracy while catching zero late trains. Reporting
that number alone, or worse, calling it "99% accuracy" the way a fast agent's README draft
sometimes does, is the third common mistake on this problem.

What to report instead:
    - recall on "late": of the trains that were ACTUALLY late, how many did the model
                             catch? This is what a worried commuter cares about most.
    - precision on "late": of the trains the model WARNED about, how many were actually
                             late? This is what determines how often the app cries wolf.
    - an honest baseline comparison: state the always-on-time base rate next to your numbers
      and own the accuracy tradeoff (catching late trains usually costs raw accuracy here)
                             computed in train.py?
    - a leakage audit: confirm (again) that no leaky column made it into the feature
                             matrix that trained this model.

TODO:
  1. Load the trained model from models/late_predictor.joblib and the held-out test split.
  2. Predict on X_test; compute recall, precision (and optionally ROC-AUC) on the "late"
     class.
  3. Compare against the baseline accuracy/recall computed in train.py.
  4. Re-assert the leakage guard: no leaky column in the trained model's feature set.
  5. Print a clear summary. This is what goes into your README + model card, and what your
     Findings & Decisions brief should quote directly (with real numbers, not adjectives).
"""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import precision_score, recall_score

from src.features import LEAKY_COLUMNS
from src.train import PROCESSED_DIR, load_features, time_ordered_split

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"


def evaluate(model, X_test: pd.DataFrame, y_test: pd.Series) -> dict:
    """Compute recall/precision on the 'late' class and return a results dict.

    TODO: call model.predict(X_test), then sklearn's recall_score / precision_score with
    pos_label matching your "late" encoding (e.g. True or 1). Also assert no LEAKY_COLUMNS
    made it into X_test.columns before you trust the numbers.
    """
    raise NotImplementedError(
        "Implement evaluate(): predict, then compute recall_score / precision_score on the "
        "'late' class. Assert no leaky column is present in X_test.columns first."
    )


if __name__ == "__main__":
    model = joblib.load(MODELS_DIR / "late_predictor.joblib")
    features = load_features()
    _, test_df = time_ordered_split(features)

    y_test = test_df["late_gt_5"]
    X_test = test_df.drop(columns=["late_gt_5", "date"], errors="ignore")

    assert not (set(X_test.columns) & LEAKY_COLUMNS), "Leaky column found at evaluation time!"

    results = evaluate(model, X_test, y_test)
    print("Honest evaluation on the time-ordered test split:")
    for key, value in results.items():
        print(f"  {key}: {value}")
    print(
        "\nHeadline recall/precision on 'late' in your README and model card, "
        "never bare accuracy alone."
    )
