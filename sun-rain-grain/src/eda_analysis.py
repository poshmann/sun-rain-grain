#!/usr/bin/env python3
"""
Exploratory Data Analysis for merged agriculture & climate data.

This script takes the merged CSV of agriculture‐climate variables
and produces:

  1. A correlation matrix (CSV + heatmap PNG)
  2. Time‐series plots of yield vs. temperature for each district
  3. Scatterplots with regression lines: yield vs. temperature, precipitation, sunshine
  4. A heatmap of crop‐type yield shares over time
  5. OLS regression summaries (text files) of crop share ~ climate for each crop
  6. If present, planting/harvest day‐of‐year trend plots per district

All outputs go into an output directory you specify.

Usage:
    python src/eda_analysis.py -i outputs/agri_climate_merged.csv -o outputs/eda
"""
import os
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.formula.api import ols

def make_correlation(df, outdir):
    cols = ['yield', 'TMK', 'RSK', 'SSO']
    corr = df[cols].corr()
    corr.to_csv(os.path.join(outdir, 'correlation_matrix.csv'))
    plt.figure()
    plt.imshow(corr, vmin=-1, vmax=1)
    plt.xticks(range(len(cols)), cols, rotation=45)
    plt.yticks(range(len(cols)), cols)
    plt.colorbar(label='Pearson r')
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'correlation_matrix.png'))
    plt.close()

def make_time_series(df, outdir):
    for district, sub in df.groupby('district'):
        yearly = sub.groupby('year').mean().reset_index()
        plt.figure()
        plt.plot(yearly['year'], yearly['yield'], label='Yield', marker='o')
        plt.plot(yearly['year'], yearly['TMK'], label='Temp (TMK)', marker='x')
        plt.xlabel('Year')
        plt.title(f'{district}: Yield & Temp Over Time')
        plt.legend()
        plt.tight_layout()
        fn = f"time_series_{district.replace(' ','_')}.png"
        plt.savefig(os.path.join(outdir, fn))
        plt.close()

def make_scatterplots(df, outdir):
    for var in ['TMK','RSK','SSO']:
        plt.figure()
        plt.scatter(df[var], df['yield'], alpha=0.3)
        # fit simple linear model
        m, b = np.polyfit(df[var], df['yield'], 1)
        xs = np.array([df[var].min(), df[var].max()])
        plt.plot(xs, m*xs + b)
        plt.xlabel(var)
        plt.ylabel('Yield')
        plt.title(f'Yield vs. {var}')
        plt.tight_layout()
        plt.savefig(os.path.join(outdir, f'scatter_yield_vs_{var}.png'))
        plt.close()

def make_crop_share_heatmap(df, outdir):
    total = df.groupby(['district','year'])['yield'].transform('sum')
    df['yield_share'] = df['yield'] / total
    pivot = df.pivot_table(index='year', columns='crop', values='yield_share', aggfunc='mean').fillna(0)
    plt.figure()
    plt.imshow(pivot.values, aspect='auto', origin='lower')
    plt.yticks(range(len(pivot.index)), pivot.index)
    plt.xticks(range(len(pivot.columns)), pivot.columns, rotation=45)
    plt.colorbar(label='Avg Yield Share')
    plt.title('Crop Yield Share Over Time')
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, 'crop_share_heatmap.png'))
    plt.close()

def make_regressions(df, outdir):
    for crop, sub in df.groupby('crop'):
        model = ols("yield_share ~ TMK + RSK + SSO", data=sub).fit()
        with open(os.path.join(outdir, f"regression_{crop.replace(' ','_')}.txt"), 'w') as f:
            f.write(model.summary().as_text())

def make_phenology_trends(df, outdir):
    for col in ('planting_date','harvest_date'):
        if col not in df.columns:
            continue
        doy = pd.to_datetime(df[col]).dt.dayofyear
        df[f'{col}_doy'] = doy
        for district, sub in df.groupby('district'):
            plt.figure()
            yearly = sub.groupby('year')[f'{col}_doy'].mean().reset_index()
            plt.plot(yearly['year'], yearly[f'{col}_doy'], marker='o')
            plt.xlabel('Year')
            plt.ylabel(f'{col} DOY')
            plt.title(f'{district}: {col.replace("_"," ").title()} Trend')
            plt.tight_layout()
            fn = f"{col}_trend_{district.replace(' ','_')}.png"
            plt.savefig(os.path.join(outdir, fn))
            plt.close()

def main(input_csv, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    df = pd.read_csv(input_csv)
    make_correlation(df, output_dir)
    make_time_series(df, output_dir)
    make_scatterplots(df, output_dir)
    make_crop_share_heatmap(df, output_dir)
    make_regressions(df, output_dir)
    make_phenology_trends(df, output_dir)
    print(f"✅ EDA outputs written to {output_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run EDA on merged agriculture–climate data")
    parser.add_argument("-i", "--input", required=True,
                        help="Merged CSV file (e.g., outputs/agri_climate_merged.csv)")
    parser.add_argument("-o", "--output", required=True,
                        help="Directory to write all EDA plots and summaries")
    args = parser.parse_args()
    main(args.input, args.output)

