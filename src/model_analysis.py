#!/usr/bin/env python3

import argparse
import logging
import os

import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from numpy.polynomial.polynomial import Polynomial
from patsy import dmatrix, EvalFactor
from statsmodels.tools.eval_measures import rmse


def add_lag_features(df):
    """Add TMK and RSK lagged by one year per city."""
    df = df.sort_values(by=["city", "year"])
    df["TMK_lag1"] = df.groupby("city")["TMK"].shift(1)
    df["RSK_lag1"] = df.groupby("city")["RSK"].shift(1)
    df = df.dropna(subset=["TMK_lag1", "RSK_lag1"])
    return df


def fit_model(df):
    """Fit multiple linear regression with interaction term."""
    model = smf.ols("Q('yield') ~ TMK_lag1 * RSK_lag1 + year", data=df).fit()
    return model


def save_model_summary(model, output_dir):
    path = os.path.join(output_dir, "model_summary_interaction.txt")
    with open(path, "w") as f:
        f.write(model.summary().as_text())
    logging.info(f"Model summary saved to {path}")


def plot_predictions(model, df, output_dir):
    df["predicted_yield"] = model.predict(df)
    plt.figure(figsize=(6, 4))
    sns.scatterplot(data=df, x="yield", y="predicted_yield", hue="city")
    plt.plot(
        [df["yield"].min(), df["yield"].max()],
        [df["yield"].min(), df["yield"].max()],
        color="red",
        linestyle="--",
    )
    plt.xlabel("Actual Yield")
    plt.ylabel("Predicted Yield")
    plt.title("Actual vs Predicted Yield (Interaction Model)")
    plt.tight_layout()
    path = os.path.join(output_dir, "actual_vs_predicted_yield_interaction.png")
    plt.savefig(path)
    plt.close()
    logging.info(f"Prediction plot saved to {path}")


def plot_residuals(model, output_dir):
    residuals = model.resid
    fitted = model.fittedvalues
    plt.figure(figsize=(6, 4))
    sns.scatterplot(x=fitted, y=residuals)
    plt.axhline(0, linestyle="--", color="gray")
    plt.xlabel("Fitted Values")
    plt.ylabel("Residuals")
    plt.title("Residuals vs Fitted Values")
    plt.tight_layout()
    path = os.path.join(output_dir, "residuals_vs_fitted.png")
    plt.savefig(path)
    plt.close()
    logging.info(f"Residual plot saved to {path}")


def plot_polynomial_fit(df, x_var, y_var, output_dir, degree=2):
    plt.figure(figsize=(6, 4))
    sns.scatterplot(data=df, x=x_var, y=y_var)

    x = df[x_var]
    y = df[y_var]
    coefs = Polynomial.fit(x, y, deg=degree).convert().coef
    x_range = np.linspace(x.min(), x.max(), 100)
    y_pred = sum(c * x_range**i for i, c in enumerate(coefs))

    plt.plot(x_range, y_pred, color="red", label=f"Poly deg {degree}")
    plt.title(f"{y_var} vs {x_var} (Polynomial Fit)")
    plt.legend()
    plt.tight_layout()
    path = os.path.join(output_dir, f"poly_fit_{y_var}_vs_{x_var}.png")
    plt.savefig(path)
    plt.close()
    logging.info(f"Polynomial fit plot saved to {path}")


def main():
    parser = argparse.ArgumentParser(
        description="Model grain yield using lagged climate variables, interaction effects, and polynomial fits"
    )
    parser.add_argument("-i", "--input", required=True, help="Input merged CSV file")
    parser.add_argument("-o", "--output", required=True, help="Output directory")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("Loading merged dataset...")
    df = pd.read_csv(args.input)

    logging.info("Adding lagged climate features...")
    df = add_lag_features(df)

    logging.info("Fitting regression model with interaction...")
    model = fit_model(df)

    save_model_summary(model, args.output)
    plot_predictions(model, df, args.output)
    plot_residuals(model, args.output)

    logging.info("Creating polynomial regression plots...")
    plot_polynomial_fit(df, x_var="TMK", y_var="yield", output_dir=args.output)
    plot_polynomial_fit(df, x_var="RSK", y_var="yield", output_dir=args.output)

    logging.info("Modeling analysis complete.")


if __name__ == "__main__":
    main()
