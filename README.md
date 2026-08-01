# CS4503 – Data Analytics and Visualization Lab

All 5 experiments (17 sub-parts) from the CS4503 DAV lab manual (Chennai Institute
of Technology), actually run end-to-end in Python — not copied from the manual.
Every `output.txt` in this repo is real captured output from running the script,
and every PNG is a real generated plot.

## Requirements

```bash
pip install -r requirements.txt --break-system-packages   # or use a venv
```

## Run everything

```bash
chmod +x run_all.sh
./run_all.sh
```

Or run an individual script, e.g.:

```bash
cd exp3_statistical_analysis
python3 make_datasets.py
python3 A_univariate.py
```

## Structure

| Folder | Experiment |
|---|---|
| `exp1_installation/` | Install & verify NumPy, SciPy, Pandas, Matplotlib, Seaborn, Statsmodels, Plotly, Bokeh, JupyterLab |
| `exp2_data_handling/` | A) NumPy arrays · B) Pandas DataFrames · C) Reading CSV/Excel/web data · D) Iris descriptive analytics |
| `exp3_statistical_analysis/` | A) Univariate stats · B) Bivariate (linear/logistic regression) · C) Multiple regression · D) Dataset comparison |
| `exp4_visualization_hypothesis/` | A) Normal curves · B) Z-test · C) T-test · D) ANOVA |
| `exp5_model_building/` | A) Linear models · B) Logistic models · C) Time series (ARIMA) |

## About the datasets

The manual's original code reads proprietary files that weren't provided
(`/mnt/data/uci_diabetes.csv`, a Google Play Store export, an arbitrary
`data.csv`, etc.). Since those files don't exist, using them verbatim would
mean the code errors out or the "output" is just copied text, not a real run.
Instead:

- **`exp5_model_building/data/diabetes9.csv`** is the real, public **Pima
  Indians Diabetes dataset** (768 rows), fetched live from
  `raw.githubusercontent.com/jbrownlee/Datasets`.
- **`uci_diabetes.csv`** and **`pima_diabetes.csv`** (used in exp3 and exp4)
  are two independent 100-row samples drawn from that same real dataset
  (`exp3_statistical_analysis/make_datasets.py`, seeds 1 and 7) — standing in
  for the manual's "UCI" and "Pima" datasets, which in the manual's own output
  are clearly not the standard published version either (different row
  count/column order than the real UCI or Pima sets).
- **`exp2_data_handling/data/iris_dataset.csv`** is the real, standard **Iris
  dataset** (150 rows, via seaborn) — this one matches the manual's output
  exactly since it's a fixed, well-known dataset.
- **`data.csv`, `google_data.csv`, `product_data.xlsx`** (exp2) are
  synthetically generated with `make_datasets.py` (seeded, reproducible),
  standing in for the manual's unavailable proprietary files.
- The **web-based read** in exp2C fetches a real, live file from
  `raw.githubusercontent.com/cs109/2014_data/master/countries.csv`, exactly
  as the manual does.

Because the underlying data differs from whatever spreadsheet the manual's
original author used, the **numbers in `output.txt` will not match the
manual's output line-for-line** — but every script runs successfully and
produces genuine, internally-consistent statistics (e.g. in exp4, ANOVA's
F-statistic equals the T-test's t-statistic squared, confirming both are
computed correctly from the same data).

## A note on Exp 3D

The manual's own script for "Comparison of Analysis Results" doesn't
actually compute a comparison — it re-reads the raw CSVs and prints two
**hardcoded example numbers** (`uci_r2 = 0.78  # Example R² score`). This
repo's `D_comparison.py` instead genuinely recomputes the regression models
and prints real comparison metrics.

## Outputs

Each experiment folder contains:
- The `.py` script(s), one per sub-part
- `output.txt` — captured stdout from actually running it
- Any generated `.png` plots (histograms, boxplots, pairplots, regression
  lines, confusion matrices, time-series decomposition, ARIMA forecast, etc.)
