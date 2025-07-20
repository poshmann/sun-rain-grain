# src/make_example_agri_potsdam.py
import pandas as pd
import os

# 1) Read with default (comma) delimiter
ag = pd.read_csv("data/raw/Agricultural_data.csv")

# 2) Keep any district containing "Potsdam" (case‐insensitive)
is_potsdam    = ag["district"].str.contains("Potsdam", case=False, na=False)
# 3) Keep only years 2018 & 2019
is_target_yr  = ag["year"].isin([2018, 2019])

ag_ex = ag[is_potsdam & is_target_yr]

# 4) Make sure output dir exists
out_dir = "data/example/agri"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "Agricultural_data_potsdam_example.csv")

# 5) Write it out
ag_ex.to_csv(out_path, index=False)
print(f"Wrote {len(ag_ex)} rows to {out_path}")
