"""Starter tests for the train/test split: a random split is the second common mistake.

These are intentionally SKELETAL. Fill them in as you build src/train.py. The model-quality
criterion is a HARD GATE on a time-ordered split, so this is worth getting right and worth
testing explicitly, not just eyeballing it once.

Run:  pytest
"""

import pytest

# from src.train import time_ordered_split


@pytest.mark.skip(reason="TODO: implement once src.train.time_ordered_split is built")
def test_train_dates_all_precede_test_dates():
    """Every date in the train split must be <= every date in the test split."""
    # TODO: build a small DataFrame with a `date` column spanning a few months, call
    # time_ordered_split(), and assert train_df["date"].max() <= test_df["date"].min().
    ...


@pytest.mark.skip(reason="TODO: implement once src.train.time_ordered_split is built")
def test_split_is_not_shuffled():
    """The split must not be a random sample: no row from the test period leaks into train."""
    # TODO: assert no overlap between the set of dates in train_df and test_df, and that
    # the test set is drawn from the END of the date range, not a random subset.
    ...


@pytest.mark.skip(reason="TODO: implement once src.train.baseline_accuracy is built")
def test_model_beats_baseline_on_recall():
    """The trained classifier's recall on 'late' must exceed the baseline's recall on 'late'."""
    # TODO: the "always on-time" baseline has recall 0 on the "late" class by construction
    # (it never predicts late). Assert your trained model's recall on the test split is
    # meaningfully greater than 0 and reported alongside precision, not accuracy alone.
    ...
