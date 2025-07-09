#!/usr/bin/env python3

import pandas as pd
import argparse
import logging
import os


def clean_agriculture_data(input_path):
    df = pd.read_csv(input_path)

    # Example cleaning – adjust based on actual structure
    df = df.rename(columns=str.lower)
    df = df.dropna(subset=["year", "yield"])
    df["year"] = df["year"].astype(int)

    return df


def save_cleaned_data(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def main():
    parser = argparse.ArgumentParser(
        description="Parse and clean agricultural yield data"
    )
    parser.add_argument("-i", "--input", required=True, help="Input CSV file path")
    parser.add_argument("-o", "--output", required=True, help="Output cleaned file path")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info(f"Loading data from {args.input}")
    df_clean = clean_agriculture_data(args.input)

    logging.info(f"Saving cleaned data to {args.output}")
    save_cleaned_data(df_clean, args.output)

    logging.info("Done.")


if __name__ == "__main__":
    main()

