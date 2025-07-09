#!/usr/bin/env python3

import pandas as pd
import argparse
import logging
import os


def clean_agriculture_data(input_path):
    """Load and clean agriculture data to extract grain maize yields."""
    df = pd.read_csv(input_path)

    # Filter for grain maize yield entries
    df = df[(df["var"] == "grain_maize") & (df["measure"] == "yield")]

    # Rename 'value' column to 'yield'
    df = df.rename(columns={"value": "yield"})

    # Drop rows with missing yield or year
    df = df.dropna(subset=["yield", "year"])

    # Keep only relevant columns
    df = df[["district", "year", "yield"]]

    # Clean up types
    df["year"] = df["year"].astype(int)

    return df


def save_cleaned_data(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def main():
    parser = argparse.ArgumentParser(
        description="Extract grain maize yield data from agricultural dataset."
    )
    parser.add_argument("-i", "--input", required=True, help="Input CSV file path")
    parser.add_argument("-o", "--output", required=True, help="Output cleaned CSV path")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info(f"Loading data from {args.input}")
    df_clean = clean_agriculture_data(args.input)

    logging.info(f"Saving cleaned data to {args.output}")
    save_cleaned_data(df_clean, args.output)

    logging.info("Agriculture data parsing complete.")


if __name__ == "__main__":
    main()

