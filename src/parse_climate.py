#!/usr/bin/env python3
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
    python src/parse_climate.py -i data/raw/file1.csv data/raw/file2.csv -o outputs/climate_clean.csv

Arguments:
    -i, --inputs    List of input CSV files to process.
    -o, --output    Output CSV file name (will be placed in outputs/ by default).

Example:
    python src/parse_climate.py \
        -i data/raw/file1.csv data/raw/file2.csv \
        -o outputs/climate_clean.csv
"""
# src/parse_climate.py

import os
import pandas as pd
import sys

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
        # Step 4: Add year and rename columns to match merge expectations
        df["year"] = df["MESS_DATUM"].astype(str).str[:4]
	
        df = df.rename(columns={"STATIONS_ID": "station_id"})


        dfs.append(df)

    if not dfs:
        print("No dataframes to merge. Exiting.")
        return

    combined = pd.concat(dfs, ignore_index=True)
    print(f"Combined shape: {combined.shape}")
    
    mapping = pd.read_csv("data/station_to_district.csv")
    combined = combined.merge(mapping, on="station_id", how="left")


    # Ensure output directory exists
    out_dir = os.path.dirname(output_file)
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)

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
        "-o", "--output", default="outputs/climate_clean.csv",
        help="Output CSV file name (default: outputs/climate_clean.csv)."
    )
    args = parser.parse_args()

    main(args.inputs, args.output)
