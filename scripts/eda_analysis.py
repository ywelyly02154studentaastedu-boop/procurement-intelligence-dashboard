import os
import pandas as pd


def find_column(df, keywords):
    """
    Finds a column that contains any keyword.
    """
    for col in df.columns:
        for key in keywords:
            if key in col:
                return col
    return None


def run_eda_analysis(df):
    """
    Runs executive KPI analysis and general EDA.
    """
    os.makedirs("outputs/tables", exist_ok=True)

    total_orders = len(df)
    delay_risk_pct = df["delay_risk"].mean() * 100
    on_time_pct = 100 - delay_risk_pct

    supplier_reliability_col = find_column(df, ["supplier_reliability", "reliability"])
    processing_time_col = find_column(df, ["processing_time", "process_time"])
    shipping_distance_col = find_column(df, ["shipping_distance", "distance"])
    urgency_col = find_column(df, ["urgency"])
    inventory_col = find_column(df, ["inventory", "stock"])

    kpis = {
        "Total Orders": total_orders,
        "Delay Risk %": round(delay_risk_pct, 2),
        "On-Time %": round(on_time_pct, 2),
    }

    if supplier_reliability_col:
        kpis["Average Supplier Reliability"] = round(
            df[supplier_reliability_col].mean(), 3
        )

    if processing_time_col:
        kpis["Average Processing Time"] = round(df[processing_time_col].mean(), 3)

    if shipping_distance_col:
        kpis["Average Shipping Distance"] = round(df[shipping_distance_col].mean(), 3)

    if urgency_col:
        high_urgency_pct = (
            df[urgency_col].astype(str).str.lower().str.contains("high|urgent").mean()
            * 100
        )
        kpis["High Urgency Orders %"] = round(high_urgency_pct, 2)

    if inventory_col:
        kpis["Average Inventory / Stock"] = round(df[inventory_col].mean(), 3)

    kpi_df = pd.DataFrame(list(kpis.items()), columns=["KPI", "Value"])
    kpi_df.to_csv("outputs/tables/procurement_kpis.csv", index=False)

    # Numeric summary
    numeric_summary = df.describe()
    numeric_summary.to_csv("outputs/tables/numeric_summary.csv")

    # Delay distribution
    delay_distribution = df["delay_risk"].value_counts(normalize=True) * 100
    delay_distribution.to_csv("outputs/tables/delay_risk_distribution.csv")

    # Risk level distribution
    if "order_risk_level" in df.columns:
        risk_level_distribution = (
            df["order_risk_level"].value_counts(normalize=True) * 100
        )
        risk_level_distribution.to_csv(
            "outputs/tables/order_risk_level_distribution.csv"
        )

    print("\nEDA analysis completed.")
    print("\nMain KPIs:")
    print(kpi_df)

    return {
        "kpis": kpi_df,
        "numeric_summary": numeric_summary,
        "delay_distribution": delay_distribution,
    }
