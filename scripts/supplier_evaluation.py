import os
import pandas as pd


def find_column(df, keywords):
    for col in df.columns:
        for key in keywords:
            if key in col:
                return col
    return None


def run_supplier_evaluation(df):
    """
    Evaluates supplier reliability and delay risk.
    """
    os.makedirs("outputs/tables", exist_ok=True)

    results = {}

    if "supplier_reliability_level" in df.columns:
        supplier_level_analysis = (
            df.groupby("supplier_reliability_level")
            .agg(
                total_orders=("delay_risk", "count"),
                delay_risk_rate=("delay_risk", "mean"),
            )
            .reset_index()
        )

        supplier_level_analysis["delay_risk_rate"] = (
            supplier_level_analysis["delay_risk_rate"] * 100
        )
        supplier_level_analysis.to_csv(
            "outputs/tables/supplier_reliability_analysis.csv", index=False
        )

        results["supplier_level_analysis"] = supplier_level_analysis

        print("\nSupplier reliability analysis:")
        print(supplier_level_analysis)

    supplier_col = find_column(df, ["supplier_id", "supplier_name", "supplier"])

    if supplier_col:
        supplier_performance = (
            df.groupby(supplier_col)
            .agg(
                total_orders=("delay_risk", "count"),
                delay_risk_rate=("delay_risk", "mean"),
            )
            .reset_index()
        )

        supplier_performance["delay_risk_rate"] = (
            supplier_performance["delay_risk_rate"] * 100
        )
        supplier_performance = supplier_performance.sort_values(
            "delay_risk_rate", ascending=False
        )

        supplier_performance.to_csv(
            "outputs/tables/supplier_performance.csv", index=False
        )
        results["supplier_performance"] = supplier_performance

        print("\nSupplier performance:")
        print(supplier_performance.head())

    print("\nSupplier evaluation completed.")

    return results
