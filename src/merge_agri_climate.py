#!/usr/bin/env python3

import pandas as pd
import argparse
import logging
import os


def merge_data(agri_path, climate_path):
    """Merge agriculture and climate datasets on 'year' and 'district'."""
    try:
        agri = pd.read_csv(agri_path)
        climate = pd.read_csv(climate_path)

        merged = pd.merge(
            agri,
            climate,
            how="inner",
            on=["year", "district"],
            suffixes=("_agri", "_climate")
        )

        # Optional: rename district → city for downstream consistency
        merged = merged.rename(columns={"district": "city"})

        # Drop rows with missing key variables
        merged = merged.dropna(subset=["yield", "TMK", "RSK"])

        return merged

    except Exception as e:
        logging.error(f"Error during merge: {e}")
        raise


def save_merged_data(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def main():
    parser = argparse.ArgumentParser(
        description="Merge agriculture and climate datasets."
    )
    parser.add_argument("-a", "--agriculture", required=True, help="Agriculture CSV")
    parser.add_argument("-c", "--climate", required=True, help="Climate CSV")
    parser.add_argument("-o", "--output", required=True, help="Output merged CSV")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("Merging datasets...")
    merged_df = merge_data(args.agriculture, args.climate)

    logging.info(f"Saving merged dataset to {args.output}")
    save_merged_data(merged_df, args.output)

    logging.info("Merge completed successfully.")


if __name__ == "__main__":
    main()

