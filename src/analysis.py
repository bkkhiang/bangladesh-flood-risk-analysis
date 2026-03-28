"""
Flood Risk Analysis for Bangladesh Districts
Using IPCC Risk Assessment Framework

This script analyzes flood vulnerability across Bangladesh districts using
multiple datasets including demographics, coping capacity, flood exposure,
and vulnerability indicators.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings("ignore")

DATA_PATH = "../data/"
OUTPUT_PATH = "../output/"


def load_datasets():
    """Load all required datasets from the data directory."""
    print("Loading datasets...")

    coping = pd.read_excel(f"{DATA_PATH}BGD_ADM2_coping.xls")
    demographics = pd.read_excel(f"{DATA_PATH}BGD_ADM2_demographics.xls")
    flood_exposure = pd.read_excel(f"{DATA_PATH}BGD_ADM2_flood_exposure.xls")
    vulnerability = pd.read_excel(f"{DATA_PATH}BGD_ADM2_vulnerability.xls")
    cyclone_exposure = pd.read_excel(f"{DATA_PATH}BGD_ADM2_cyclone_exposure.xls")
    rural_population = pd.read_excel(f"{DATA_PATH}BGD_ADM2_rural_population.xls")
    facilities = pd.read_excel(f"{DATA_PATH}BGD_ADM2_facilities.xls")

    print(f"Loaded {len(coping)} districts")
    return (
        coping,
        demographics,
        flood_exposure,
        vulnerability,
        cyclone_exposure,
        rural_population,
        facilities,
    )


def merge_datasets(coping, demographics, flood_exposure, vulnerability):
    """Merge all datasets on district code."""
    print("Merging datasets...")

    df = pd.merge(coping, demographics, on=["ADM2_PCODE", "ADM_PCODE"], how="inner")
    df = pd.merge(df, flood_exposure, on=["ADM2_PCODE", "ADM_PCODE"], how="inner")
    df = pd.merge(df, vulnerability, on=["ADM2_PCODE", "ADM_PCODE"], how="inner")

    return df


def calculate_vulnerability_index(df):
    """
    Calculate vulnerability index based on IPCC framework.
    Vulnerability = Exposure × Sensitivity / Adaptive Capacity
    """
    print("Calculating vulnerability indices...")

    exposure_cols = [col for col in df.columns if "exposure" in col.lower()]
    sensitivity_cols = ["children_u5", "elderly", "female_pop"]

    df["exposure_score"] = df[exposure_cols].mean(axis=1)
    df["sensitivity_score"] = df[sensitivity_cols].mean(axis=1)

    coping_cols = [
        col
        for col in df.columns
        if "access_pop" in col.lower()
        or "hospitals" in col.lower()
        or "education" in col.lower()
    ]
    df["adaptive_capacity"] = df[coping_cols].mean(axis=1)

    df["vulnerability_index"] = (df["exposure_score"] * df["sensitivity_score"]) / df[
        "adaptive_capacity"
    ]

    return df


def calculate_risk_index(df):
    """
    Calculate risk index using IPCC methodology.
    Risk = Hazard × Exposure × Vulnerability
    """
    print("Calculating risk indices...")

    hazard_cols = [
        col
        for col in df.columns
        if "flood" in col.lower() and "exposure" in col.lower()
    ]
    df["hazard_score"] = df[hazard_cols].mean(axis=1)

    df["risk_index"] = (
        df["hazard_score"] * df["exposure_score"] * df["vulnerability_index"]
    )

    return df


def classify_risk_levels(df):
    """Classify districts into risk categories."""
    print("Classifying risk levels...")

    df["risk_category"] = pd.cut(
        df["risk_index"],
        bins=[0, 0.25, 0.5, 0.75, 1.0],
        labels=["Low", "Medium", "High", "Very High"],
    )

    df["vulnerability_category"] = pd.cut(
        df["vulnerability_index"],
        bins=[0, 0.25, 0.5, 0.75, 1.0],
        labels=["Low", "Medium", "High", "Very High"],
    )

    return df


def identify_vulnerable_districts(df, n=10):
    """Identify top N most vulnerable districts."""
    print(f"Identifying top {n} most vulnerable districts...")

    vulnerable = df.nlargest(n, "vulnerability_index")
    return vulnerable[
        ["ADM2_PCODE", "vulnerability_index", "risk_index", "risk_category"]
    ]


def create_vulnerability_chart(df):
    """Create stacked bar chart for vulnerability analysis."""
    print("Creating vulnerability visualization...")

    categories = df["vulnerability_category"].value_counts()

    plt.figure(figsize=(10, 6))
    colors = ["#2ecc71", "#f1c40f", "#e67e22", "#e74c3c"]
    categories.plot(kind="bar", color=colors, stacked=True)

    plt.title(
        "Distribution of Districts by Vulnerability Level",
        fontsize=14,
        fontweight="bold",
    )
    plt.xlabel("Vulnerability Category")
    plt.ylabel("Number of Districts")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_PATH}stacked_bar_vulnerability.png", dpi=300)
    plt.close()

    print(f"Saved: {OUTPUT_PATH}stacked_bar_vulnerability.png")


def create_child_vulnerability_chart(df):
    """Create chart for child flood vulnerability in top districts."""
    print("Creating child vulnerability visualization...")

    df["child_vulnerability"] = (df["children_u5"] / df["children_u5"].max()) * df[
        "exposure_score"
    ]
    top_districts = df.nlargest(10, "child_vulnerability")

    plt.figure(figsize=(12, 6))
    plt.barh(
        top_districts["ADM2_PCODE"],
        top_districts["child_vulnerability"],
        color="#3498db",
    )

    plt.title(
        "Top 10 Districts with Highest Child Flood Vulnerability",
        fontsize=14,
        fontweight="bold",
    )
    plt.xlabel("Child Vulnerability Score")
    plt.ylabel("District Code")
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_PATH}child_flood_vulnerable_districts_top10.png", dpi=300)
    plt.close()

    print(f"Saved: {OUTPUT_PATH}child_flood_vulnerable_districts_top10.png")


def save_results(df):
    """Save analysis results to Excel."""
    print("Saving results...")

    output_file = f"{OUTPUT_PATH}risk_index_results.xlsx"
    df.to_excel(output_file, index=False)

    print(f"Saved: {output_file}")


def main():
    """Main execution function."""
    print("=" * 60)
    print("Bangladesh Flood Risk Analysis")
    print("Using IPCC Risk Assessment Framework")
    print("=" * 60)

    (
        coping,
        demographics,
        flood_exposure,
        vulnerability,
        cyclone_exposure,
        rural_pop,
        facilities,
    ) = load_datasets()

    df = merge_datasets(coping, demographics, flood_exposure, vulnerability)

    df = calculate_vulnerability_index(df)
    df = calculate_risk_index(df)
    df = classify_risk_levels(df)

    print("\n--- Risk Classification Summary ---")
    print(df["risk_category"].value_counts())

    print("\n--- Vulnerability Classification Summary ---")
    print(df["vulnerability_category"].value_counts())

    print("\n--- Top 10 Most Vulnerable Districts ---")
    vulnerable = identify_vulnerable_districts(df, 10)
    print(vulnerable)

    create_vulnerability_chart(df)
    create_child_vulnerability_chart(df)

    save_results(df)

    print("\n" + "=" * 60)
    print("Analysis Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
