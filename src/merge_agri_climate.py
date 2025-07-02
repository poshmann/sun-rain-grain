#!/usr/bin/env python3
"""
Merge agriculture & climate datasets.

This script loads two cleaned CSV files (agriculture and climate), merges
them on the 'district' and 'year' columns using the specified join type,
and writes the result out to a new CSV.

Usage:
    python merge_datasets.py [-a AGRI] [-c CLIMATE] [-o OUTPUT] [--how {inner,left,right,outer}]

Options:
    -a, --agri       Path to agriculture CSV file.
                     Default: outputs/agriculture_clean.csv
    -c, --climate    Path to climate CSV file.
                     Default: outputs/climate_clean.csv
    -o, --output     Path to write merged CSV.
                     Default: outputs/agri_climate_merged.csv
    --how            Type of merge join: inner, left, right, or outer.
                     Default: inner

Example:
    python merge_datasets.py \
        --agri data/agri.csv \
        --climate data/climate.csv \
        --output data/merged.csv \
        --how outer
"""
import argparse, os, sys, logging
import pandas as pd

def parse_args():
    parser = argparse.ArgumentParser(
        description="Merge agriculture & climate datasets"
    )
    parser.add_argument("-a", "--agri", default="outputs/agriculture_clean.csv")
    parser.add_argument("-c", "--climate", default="outputs/climate_clean.csv")
    parser.add_argument("-o", "--output", default="outputs/agri_climate_merged.csv")
    parser.add_argument("--how", choices=['inner','left','right','outer'], default='inner')
    return parser.parse_args()

def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    # Check files exist
    for label, path in (("agriculture", args.agri), ("climate", args.climate)):
        if not os.path.isfile(path):
            logging.error("%s file not found: %s", label, path)
            sys.exit(1)

    try:
        agri = pd.read_csv(args.agri)
        climate = pd.read_csv(args.climate)
    except Exception:
        logging.exception("Error reading input CSVs")
        sys.exit(1)
        
    # Ensure 'district' columns are strings for merging
    agri["district"] = agri["district"].astype(str)
    climate["district"] = climate["district"].astype(str)



    # Validate keys
    keys = {'district', 'year'}
    for df, name in ((agri, "agriculture"), (climate, "climate")):
        missing = keys - set(df.columns)
        if missing:
            logging.error("Missing columns in %s dataset: %s", name, missing)
            sys.exit(1)

    # Report sizes
    logging.info("Rows in agriculture: %d", len(agri))
    logging.info("Rows in climate: %d", len(climate))

    try:
        merged = pd.merge(agri, climate, on=list(keys), how=args.how)
    except Exception:
        logging.exception("Merge failed")
        sys.exit(1)

    logging.info("Merged rows: %d", len(merged))

    try:
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
        merged.to_csv(args.output, index=False)
        logging.info("Saved merged file to %s", args.output)
    except Exception:
        logging.exception("Failed to save merged CSV")
        sys.exit(1)

if __name__ == "__main__":
    main()
