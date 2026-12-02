import pandas as pd
import pytest

from main import (
    describe_numeric,
    head_rows,
    make_sample,
    missing_counts,
    summarise,
    top_values,
)


@pytest.fixture()
def sample_df(tmp_path):
    path = tmp_path / "sample.csv"
    return make_sample(str(path), rows=60, seed=42)


def test_sample_shape_and_columns(sample_df):
    assert sample_df.shape == (60, 4)
    assert list(sample_df.columns) == ["city", "product", "price", "units"]


def test_sample_is_reproducible(tmp_path):
    a = make_sample(str(tmp_path / "a.csv"), rows=10, seed=7)
    b = make_sample(str(tmp_path / "b.csv"), rows=10, seed=7)
    pd.testing.assert_frame_equal(a, b)


def test_head_returns_first_rows(sample_df):
    assert len(head_rows(sample_df, n=3)) == 3


def test_describe_covers_numeric_columns(sample_df):
    desc = describe_numeric(sample_df)
    assert "price" in desc.columns and "units" in desc.columns
    assert desc.loc["count", "price"] == 60


def test_top_values_counts_sum_to_rows(sample_df):
    counts = top_values(sample_df, "city", n=10)
    assert counts.sum() == 60
    assert counts.index[0] in {"Karachi", "Lahore", "Islamabad", "Faisalabad"}


def test_top_values_unknown_column_raises(sample_df):
    with pytest.raises(KeyError):
        top_values(sample_df, "nope")


def test_missing_counts_empty_for_clean_data(sample_df):
    assert missing_counts(sample_df).empty


def test_summarise_mentions_all_three_moves(sample_df):
    report = summarise(sample_df)
    assert "head" in report and "describe" in report and "value_counts" in report
