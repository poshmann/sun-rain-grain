"""
This script processes raw agricultural data for further analysis.
It performs the following tasks:
- Loads raw CSV data from 'data/raw/Agricultural_data.csv'.
- Cleans column names (standardizes to lowercase, replaces spaces, removes special characters).
- Removes rows with missing 'value' entries.
- Filters the data to retain only 'area' and 'yield' measures.
- Pivots the data from long to wide format, combining variable and measure as column names.
- Saves the cleaned dataset to 'results/agriculture_clean.csv'.

The output is prepared for use in downstream analysis such as correlation modeling or visualization.
"""

import pandas as pd
import os

# === Load raw data ===
df = pd.read_csv("data/raw/Agricultural_data.csv")

# === Clean column names ===
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace(r'[^\w_]', '', regex=True)

# === Drop rows with missing values in 'value' ===
df = df.dropna(subset=['value'])

# === Keep only area and yield measures ===
df = df[df['measure'].isin(['area', 'yield'])]

# === Pivot long to wide ===
df_wide = df.pivot_table(
    index=['district_no', 'district', 'nuts_id', 'year'],
    columns=['var', 'measure'],
    values='value',
    aggfunc='first'  # Handles possible duplicates
)

# === Flatten MultiIndex columns ===
df_wide.columns = [f"{var}_{measure}" for var, measure in df_wide.columns]
df_wide = df_wide.reset_index()

# === Create results/ folder if it doesn't exist ===
os.makedirs("results", exist_ok=True)

# === Save the output ===
output_path = "results/agriculture_clean.csv"
df_wide.to_csv(output_path, index=False)
print(f"✅ Saved parsed agriculture data to {output_path}")
