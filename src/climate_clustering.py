#!/usr/bin/env python3

import pandas as pd
import argparse
import logging
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans


def load_data(path):
    return pd.read_csv(path)


def cluster_cities(df, n_clusters=3):
    city_climate = df.groupby("city")[["TMK", "RSK"]].mean()
    model = KMeans(n_clusters=n_clusters, random_state=42)
    city_climate["cluster"] = model.fit_predict(city_climate)
    return city_climate.reset_index(), model


def merge_cluster_labels(df, cluster_df):
    return pd.merge(df, cluster_df[["city", "cluster"]], on="city")


def plot_clusters(cluster_df, output_dir):
    plt.figure(figsize=(6, 5))
    sns.scatterplot(
        data=cluster_df, x="TMK", y="RSK", hue="cluster", palette="Set2", s=100
    )
    plt.title("City Clusters by Average Climate")
    plt.tight_layout()
    out_path = os.path.join(output_dir, "city_climate_clusters.png")
    plt.savefig(out_path)
    plt.close()
    logging.info(f"Cluster plot saved to {out_path}")


def plot_yield_by_cluster(df, output_dir):
    plt.figure(figsize=(8, 4))
    sns.lineplot(data=df, x="year", y="yield", hue="cluster", marker="o")
    plt.title("Yield Over Time by Climate Cluster")
    plt.tight_layout()
    out_path = os.path.join(output_dir, "yield_by_cluster.png")
    plt.savefig(out_path)
    plt.close()
    logging.info(f"Yield-by-cluster plot saved to {out_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Cluster cities by climate and compare yield"
    )
    parser.add_argument("-i", "--input", required=True, help="Merged data CSV file")
    parser.add_argument("-o", "--output", required=True, help="Output directory")
    parser.add_argument(
        "-k", "--clusters", type=int, default=3, help="Number of clusters"
    )
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )
    os.makedirs(args.output, exist_ok=True)

    df = load_data(args.input)

    logging.info("Clustering cities...")
    cluster_df, model = cluster_cities(df, n_clusters=args.clusters)

    plot_clusters(cluster_df, args.output)

    df_with_cluster = merge_cluster_labels(df, cluster_df)
    plot_yield_by_cluster(df_with_cluster, args.output)

    logging.info("Clustering analysis complete.")


if __name__ == "__main__":
    main()
