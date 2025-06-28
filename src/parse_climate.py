"""
This script parses and combines multiple raw climate data CSV files into a single
cleaned dataset. It performs the following steps for each input file:

- Reads CSV files with semicolon separators.
- Handles missing values encoded as '-999' or '-999.0'.
- Drops the 'eor' column if present (a common end-of-record marker).
- Removes rows with missing temperature (TMK) or rainfall (RSK) values.
- Combines all input files into a single dataframe.
- Saves the cleaned and merged dataset to the specified output CSV file.

Usage (from the command line):
    python parse_climate.py -i data/raw/file1.csv data/raw/file2.csv -o results/climate_clean.csv
"""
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
        
         # Step 4: Extract 'year' from 'MESS_DATUM'
        df["year"] = df["MESS_DATUM"].astype(str).str[:4].astype(int)

        # Step 5: Rename STATIONS_ID to 'district'
        df = df.rename(columns={"STATIONS_ID": "district"})

        # Step 6: Aggregate by district and year
        df = df.groupby(["district", "year"], as_index=False).agg({
            "TMK": "mean",   # Average temperature
            "RSK": "sum"     # Total rainfall
        })


        dfs.append(df)

    if not dfs:
        print("No dataframes to merge. Exiting.")
        return

    combined = pd.concat(dfs, ignore_index=True)
    print(f"Combined shape: {combined.shape}")
    combined.to_csv(output_file, index=False)
    print(f"Saved to: {output_file}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Parse and combine climate data files.")
    parser.add_argument(
        "-i", "--inputs", nargs='+', required=True,
        help="List of input CSV files to process."
    )
    parser.add_argument(
        "-o", "--output", required=True,
        help="Output CSV file name."
    )
    args = parser.parse_args()

    main(args.inputs, args.output)