# src/parse_climate.py

import pandas as pd
import sys
import glob

def main(input_files, output_file):
    dfs = []
    for file in input_files:
        df = pd.read_csv(file, sep=';', skipinitialspace=True, na_values='-999')
        dfs.append(df)

    combined = pd.concat(dfs, ignore_index=True)
    combined = combined.dropna(subset=['TMK', 'RSK'])  # drop rows with missing key climate values

    combined.to_csv(output_file, index=False)

if __name__ == "__main__":
    input_pattern = sys.argv[1]  # e.g., "data/raw/*.txt"
    output_path = sys.argv[2]    # e.g., "results/parsed_climate.csv"
    files = glob.glob(input_pattern)
    main(files, output_path)

