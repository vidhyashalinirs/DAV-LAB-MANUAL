"""
Generates the supporting datasets for Experiment 2:
  - data.csv                : generic numeric/category dataset for Pandas DataFrame demo (2B)
  - google_data.csv         : app-store style dataset (App, Category, Rating, Reviews, ...) for reading-data demo (2C)
  - product_data.xlsx       : small product/price/quantity Excel file for reading-data demo (2C)
All data is synthetically generated (seeded, reproducible) since the manual's
original proprietary source files were not provided.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# ---- data.csv : generic dataset used in 2B (Pandas DataFrame operations) ----
n = 60
categories = rng.choice(["A", "B", "C"], size=n)
df_generic = pd.DataFrame({
    "existing_column": rng.integers(0, 150, size=n),
    "another_column": rng.integers(0, 150, size=n),
    "numeric_column": rng.normal(100, 25, size=n).round(2),
    "category_column": categories,
    "column1": rng.integers(1, 100, size=n),
    "column2": rng.choice(["X", "Y", "Z"], size=n),
})
# introduce a few missing values, like a real messy dataset
df_generic.loc[rng.choice(n, 5, replace=False), "numeric_column"] = np.nan
df_generic.loc[rng.choice(n, 3, replace=False), "existing_column"] = np.nan
df_generic.to_csv("/home/claude/dav-lab/exp2_data_handling/data/data.csv", index=False)

# ---- google_data.csv : app-store style dataset used in 2C ----
apps = [f"App {i}" for i in range(1, 41)]
cats = ["ART_AND_DESIGN", "GAME", "PHOTOGRAPHY", "PRODUCTIVITY", "SOCIAL", "TOOLS"]
df_apps = pd.DataFrame({
    "App": apps,
    "Category": rng.choice(cats, size=len(apps)),
    "Rating": rng.uniform(3.0, 5.0, size=len(apps)).round(1),
    "Reviews": rng.integers(10, 200000, size=len(apps)),
    "Size": [f"{s}M" for s in rng.integers(2, 90, size=len(apps))],
    "Installs": rng.choice(["1,000+", "10,000+", "100,000+", "1,000,000+"], size=len(apps)),
    "Type": "Free",
    "Price": 0,
    "Content Rating": rng.choice(["Everyone", "Teen", "Mature 17+"], size=len(apps)),
    "Genres": rng.choice(cats, size=len(apps)),
    "Last Updated": pd.to_datetime("2018-01-01") + pd.to_timedelta(rng.integers(0, 300, len(apps)), unit="D"),
    "Current Ver": [f"{rng.integers(1,5)}.{rng.integers(0,9)}.{rng.integers(0,9)}" for _ in apps],
    "Android Ver": rng.choice(["4.0.3 and up", "4.2 and up", "4.4 and up"], size=len(apps)),
})
df_apps.to_csv("/home/claude/dav-lab/exp2_data_handling/data/google_data.csv", index=False)

# ---- product_data.xlsx : small product dataset used in 2C ----
df_products = pd.DataFrame({
    "Product": ["Laptop", "Smartphone", "Tablet", "Headphones"],
    "Price": [1000, 800, 500, 100],
    "Quantity": [5, 8, 10, 15],
})
df_products.to_excel("/home/claude/dav-lab/exp2_data_handling/data/product_data.xlsx", index=False, sheet_name="Sheet1")

print("Created data.csv, google_data.csv, product_data.xlsx")
print(df_generic.head())
print(df_apps.head())
print(df_products)
