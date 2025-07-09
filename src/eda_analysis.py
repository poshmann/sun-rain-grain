#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
import os
import logging


def correlation_matrix(df, output_dir):
    """Plot and save the correlation matrix."""
    corr = df.corr(numeric_only=True)
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "correlation_matrix.png"))
    plt.close()
    logging.info("Saved correlation matrix plot.")


def scatter_plot(df, x_var, y_var, output_dir):
    """Create a scatterplot of two variables."""
    plt.figure(figsize=(6, 4))
    sns.scatterplot(data=df, x=x_var, y=y_var)
    sns.regplot(data=df, x=x_var, y=y_var, scatter=False, color="red")
    plt.title(f"{y_var} vs {x_var}")
    plt.tight_layout()
    out_path = os.path.join(output_dir, f"scatter_{y_var}_vs_{x_var}.png")
    plt.savefig(out_path)
    plt.close()
    logging.info(f"Saved scatter plot: {out_path}")


def time_series_plot(df, group_col, value_col, output_dir):
    """Plot time series per city for a given value."""
    plt.figure(figsize=(8, 4))
    sns.lineplot(data=df, x="year", y=value_col, hue=group_col, marker="o")
    plt.title(f"{value_col} over time by {group_col}")
    plt.tight_layout()
    out_path = os.path.join(output_dir, f"time_series_{value_col}.png")
    plt.savefig(out_path)
    plt.close()
    logging.info(f"Saved time series plot: {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Perform EDA on merged dataset")
    parser.add_argument("-i", "--input", required=True, help="Merged CSV input file")
    parser.add_argument("-o", "--output", required=True, help="Output directory")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    df = pd.read_csv(args.input)

    logging.info("Generating correlation matrix...")
    correlation_matrix(df, args.output)

    logging.info("Generating scatter plots...")
    scatter_plot(df, x_var="TMK", y_var="yield", output_dir=args.output)
    scatter_plot(df, x_var="RSK", y_var="yield", output_dir=args.output)

    logging.info("Generating time series plots...")
    time_series_plot(df, group_col="city", value_col="yield", output_dir=args.output)
    time_series_plot(df, group_col="city", value_col="TMK", output_dir=args.output)
    time_series_plot(df, group_col="city", value_col="RSK", output_dir=args.output)

    logging.info("EDA complete.")


if __name__ == "__main__":
    main()

