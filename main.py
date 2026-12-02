"""Pandas EDA in three moves: head, describe, value_counts.

Load any CSV and get a quick exploratory summary — first rows, numeric
statistics, category counts and missing values. Synthetic sample data
only; no API keys, no personal data.
"""

import argparse

import numpy as np
import pandas as pd


def make_sample(path: str, rows: int = 60, seed: int = 42) -> pd.DataFrame:
    """Write a small synthetic sales CSV and return it as a DataFrame."""
    rng = np.random.default_rng(seed)
    cities = ["Karachi", "Lahore", "Islamabad", "Faisalabad"]
    products = ["laptop", "phone", "tablet", "monitor"]
    df = pd.DataFrame(
        {
            "city": rng.choice(cities, size=rows),
            "product": rng.choice(products, size=rows),
            "price": rng.integers(5000, 250000, size=rows),
            "units": rng.integers(1, 20, size=rows),
        }
    )
    df.to_csv(path, index=False)
    return df


def load_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def head_rows(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """Move 1 — look first: the first rows, before touching anything."""
    return df.head(n)


def describe_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Move 2 — summarise: counts, averages and ranges for numeric columns."""
    return df.describe(include="number")


def top_values(df: pd.DataFrame, column: str, n: int = 5) -> pd.Series:
    """Move 3 — count what matters: most frequent values in a column."""
    if column not in df.columns:
        raise KeyError(f"column {column!r} not in data; columns: {list(df.columns)}")
    return df[column].value_counts().head(n)


def missing_counts(df: pd.DataFrame) -> pd.Series:
    """Missing values per column (only columns that have any)."""
    counts = df.isna().sum()
    return counts[counts > 0]


def summarise(df: pd.DataFrame, count_column: str | None = None) -> str:
    """Full EDA report as text: shape, head, describe, counts, missing."""
    if count_column is None:
        non_numeric = [c for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])]
        count_column = non_numeric[0] if non_numeric else df.columns[0]
    lines = [
        f"Shape: {df.shape[0]} rows x {df.shape[1]} columns",
        "",
        "First rows (head):",
        head_rows(df).to_string(index=False),
        "",
        "Numeric summary (describe):",
        describe_numeric(df).to_string(),
        "",
        f"Top values in {count_column!r} (value_counts):",
        top_values(df, count_column).to_string(),
    ]
    missing = missing_counts(df)
    lines += ["", "Missing values: " + ("none" if missing.empty else "")]
    if not missing.empty:
        lines.append(missing.to_string())
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Quick Pandas EDA: head, describe, value_counts.")
    parser.add_argument("csv", nargs="?", help="CSV file to explore")
    parser.add_argument("--make-sample", metavar="PATH", help="write a synthetic sample CSV first")
    parser.add_argument("--count-column", help="column for value_counts (default: first text column)")
    args = parser.parse_args()

    if args.make_sample:
        make_sample(args.make_sample)
        print(f"Sample written to {args.make_sample}")
        if not args.csv:
            args.csv = args.make_sample
    if not args.csv:
        parser.error("give a CSV path, or use --make-sample PATH")
    df = load_csv(args.csv)
    print(summarise(df, count_column=args.count_column))


if __name__ == "__main__":
    main()
