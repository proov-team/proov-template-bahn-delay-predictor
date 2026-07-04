"""Starter tests for leakage: the mistake that inflates every downstream number.

These are intentionally SKELETAL. Fill them in as you build src/load_clean.py and
src/features.py. The repository craft criterion rewards a real test suite, and the feature
engineering criterion specifically rewards catching leakage, so test the negatives (what
must NOT happen), not just that the pipeline runs.

Run:  pytest
"""

import pytest

# from src.features import LEAKY_COLUMNS, make_features
# from src.load_clean import clean, load_raw


@pytest.mark.skip(reason="TODO: implement once src.load_clean.clean is built")
def test_cancellations_are_not_counted_as_on_time():
    """A cancelled train must be dropped/flagged, never treated as delay_in_min == 0."""
    # TODO: build a tiny DataFrame with a cancelled row (is_canceled=1, delay_in_min=NaN),
    # run it through clean(), and assert the row is excluded from late_gt_5 (or explicitly
    # flagged) rather than counted as on-time.
    ...


@pytest.mark.skip(reason="TODO: implement once src.load_clean.clean is built")
def test_late_threshold_is_strictly_greater_than_five():
    """late_gt_5 must be delay_in_min > 5, not >= 5 and not > 6."""
    # TODO: build rows with delay_in_min = 5 and delay_in_min = 6, run clean(), and assert
    # the 5-minute row is on-time (late_gt_5 is False) and the 6-minute row is late (True).
    ...


@pytest.mark.skip(reason="TODO: implement once src.features.make_features is built")
def test_feature_matrix_has_no_leaky_columns():
    """The feature matrix passed to the model must never contain a leaky column."""
    # TODO: run make_features() on a cleaned sample and assert
    # set(X.columns) & LEAKY_COLUMNS == set().
    ...


@pytest.mark.skip(reason="TODO: implement once src.features.make_features is built")
def test_holiday_flag_is_present():
    """The public-holiday flag is a required feature an agent commonly forgets to add."""
    # TODO: assert "is_public_holiday" (or your chosen column name) is in X.columns, and
    # that it's True for a known German public holiday date in your sample.
    ...
