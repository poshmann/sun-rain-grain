#!/usr/bin/env python3
"""
Script to merge agriculture and climate datasets.
"""

import pandas as pd

def main():
    # Read inputs
    agri = pd.read_csv("results/agriculture_clean.csv")
    climate = pd.read_csv("results/parsed_climate.csv")

    # Ensure 'district' is string in both dataframes
    agri["district"] = agri["district"].astype(str)
    climate["district"] = climate["district"].astype(str)

    # Merge datasets
    merged = pd.merge(
        agri,
        climate,
        on=["district", "year"],
        how="outer",
        indicator=True
    )

    # Print merge status for verification
    print("Merge status counts:")
    print(merged["_merge"].value_counts())

    # Save merged dataset
    merged.to_csv("results/agri_climate_merged.csv", index=False)

if __name__ == "__main__":
    main()

