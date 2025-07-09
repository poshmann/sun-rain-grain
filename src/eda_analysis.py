#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
import os
import logging


def add_lag_features(df):
    """Add lagged TMK and RSK values per city."""
    df = df.sort_values(by=["city", "year"])
    df["TMK_lag1"] = df.groupby("city")["TMK"].shift(1)
    df["RSK_lag1"] = df.groupby("city")["RSK"].shift(1)
    return df.dropna(subset=["TMK_lag1", "RSK_lag1"])


def correlation_matrix(df, output_dir, label=""):
    """Plot and save the correlation matrix."""
    corr = df.corr(numeric_only=True)
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title(f"Correlation Matrix {label}")
    plt.tight_layout()
    filename = f"correlation_matrix{label}.png".replace(" ", "_")
    plt.savefig(os.path.join(output_dir, filename))
    plt.close()
    logging.info(f"Saved correlation matrix: {filename}")


def scatter_plot(df, x_var, y_var, output_dir):
    """Create a scatterplot with regression line."""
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
    """Plot a time series per group (e.g. city)."""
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

    # Original correlation matrix
    logging.info("Generating original correlation matrix...")
    correlation_matrix(df, args.output, label="(no lag)")

    # Lag features
    logging.info("Adding lagged TMK and RSK...")
    df_lagged = add_lag_features(df)

    logging.info("Generating correlation matrix with lagged variables...")
    correlation_matrix(df_lagged, args.output, label="(with lag)")

    # Scatter plots
    logging.info("Generating scatter plots...")
    scatter_plot(df, x_var="TMK", y_var="yield", output_dir=args.output)
    scatter_plot(df, x_var="RSK", y_var="yield", output_dir=args.output)
    scatter_plot(df_lagged, x_var="TMK_lag1", y_var="yield", output_dir=args.output)
    scatter_plot(df_lagged, x_var="RSK_lag1", y_var="yield", output_dir=args.output)

    # Time series plots
    logging.info("Generating time series plots...")
    time_series_plot(df, group_col="city", value_col="yield", output_dir=args.output)
    time_series_plot(df, group_col="city", value_col="TMK", output_dir=args.output)
    time_series_plot(df, group_col="city", value_col="RSK", output_dir=args.output)

    logging.info("EDA complete.")


if __name__ == "__main__":
    main()

