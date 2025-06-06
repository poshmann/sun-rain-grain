# src/parse_climate.py

import pandas as pd
import sys
import glob

def main(input_files, output_file):
    dfs = []
    for file in input_files:
        print(f"Reading {file}...")
        
        # Step 1: Read the file
        df = pd.read_csv(
            file,
            sep=';',
            skipinitialspace=True,
            na_values=['-999', '-999.0'],
            engine='python'
        )
        
        # Step 2: Drop the 'eor' column if it exists
        df = df.drop(columns=["eor"], errors="ignore")
        
        # Step 3: Drop rows missing temperature or rainfall
        df = df.dropna(subset=["TMK", "RSK"])

        dfs.append(df)

    if not dfs:
        print("No dataframes to merge. Exiting.")
        return

    combined = pd.concat(dfs, ignore_index=True)
    print(f"Combined shape: {combined.shape}")
    combined.to_csv(output_file, index=False)
    print(f"Saved to: {output_file}")

