# Pandas EDA — Raw Data to Insight

Explore any CSV with **Pandas** in three moves: `head()` to look first, `describe()` to summarise, and `value_counts()` to count what matters — plus a missing-values check. No API keys; the bundled sample is synthetic.

## How it works

1. **Look first** — `df.head()` shows the first rows so you know what you actually have.
2. **Summarise** — `df.describe()` gives counts, averages and ranges for every numeric column.
3. **Count it** — `df[column].value_counts()` shows which values appear most.
4. **Check gaps** — missing values per column, reported only where they exist.

## Tech used

- Python
- [Pandas](https://pandas.pydata.org/) — data loading + EDA
- [NumPy](https://numpy.org/) — synthetic sample generation

## How to run

```bash
pip install -r requirements.txt

# 1) Make a synthetic sample CSV (no real data needed)
python main.py --make-sample sample.csv

# 2) Explore it
python main.py sample.csv

# 3) Explore your own CSV, counting a specific column
python main.py my-data.csv --count-column city
```

## Tests

```bash
pip install pytest
pytest
```

## Related

- 30-second explainer of Pandas EDA: [Watch on TikTok](https://www.tiktok.com/@tensoricaisolutions/video/7714395884154326293)
- More daily AI skills videos: [@tensoricaisolutions](https://www.tiktok.com/@tensoricaisolutions)
