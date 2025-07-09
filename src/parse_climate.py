#!/usr/bin/env python3

import pandas as pd
import argparse
import logging
import os


def parse_single_file(filepath):
    """Parse one climate data file and return a cleaned DataFrame."""
    try:
        df = pd.read_csv(filepath, sep=";", comment="%", skiprows=1)
        df.columns = df.columns.str.strip()
        df["city"] = os.path.basename(filepath).split("_")[0].capitalize()
        return df
    except Exception as e:
        logging.warning(f"Failed to parse {filepath}: {e}")
        return None


def combine_climate_data(file_list):
    all_data = []
    for f in file_list:
        df = parse_single_file(f)
        if df is not None:
            all_data.append(df)

    if not all_data:
        raise ValueError("No valid climate data files were parsed.")
    
    return pd.concat(all_data, ignore_index=True)


def save_parsed_data(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def main():
    parser = argparse.ArgumentParser(
        description="Parse and merge multiple raw climate data files"
    )
    parser.add_argument(
        "-i", "--input", nargs="+", required=True, help="Input climate file(s)"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Output combined CSV file"
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info(f"Parsing {len(args.input)} input climate files...")
    combined_df = combine_climate_data(args.input)

    logging.info(f"Saving combined data to {args.output}")
    save_parsed_data(combined_df, args.output)

    logging.info("Climate parsing completed successfully.")


if __name__ == "__main__":
    main()

