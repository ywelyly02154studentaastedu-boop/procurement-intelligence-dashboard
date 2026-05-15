import os
import matplotlib.pyplot as plt
import seaborn as sns


def find_column(df, keywords):
    for col in df.columns:
        for key in keywords:
            if key in col:
                return col
    return None


def create_visualizations(df):
    """
    Creates charts for the procurement intelligence project.
    """
    os.makedirs("outputs/charts", exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Delay risk count
    plt.figure(figsize=(7, 5))
    df["delay_risk"].value_counts().plot(kind="bar")
    plt.title("Order Delay Risk Count")
    plt.xlabel("Delay Risk (0 = On-Time, 1 = Delayed)")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig("outputs/charts/delay_risk_count.png", dpi=300)
    plt.close()

    # 2. Supplier reliability distribution
    reliability_col = find_column(df, ["supplier_reliability", "reliability"])
    if reliability_col:
        plt.figure(figsize=(8, 5))
        sns.histplot(df[reliability_col], bins=20)
        plt.title("Supplier Reliability Distribution")
        plt.xlabel("Supplier Reliability")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig("outputs/charts/supplier_reliability_distribution.png", dpi=300)
        plt.close()

    # 3. Delay by supplier reliability level
    if "supplier_reliability_level" in df.columns:
        plt.figure(figsize=(8, 5))
        sns.barplot(
            data=df, x="supplier_reliability_level", y="delay_risk", errorbar=None
        )
        plt.title("Delay Risk by Supplier Reliability Level")
        plt.xlabel("Supplier Reliability Level")
        plt.ylabel("Average Delay Risk")
        plt.tight_layout()
        plt.savefig("outputs/charts/delay_by_supplier_reliability.png", dpi=300)
        plt.close()

    # 4. Delay by urgency
    urgency_col = find_column(df, ["urgency"])
    if urgency_col:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=df, x=urgency_col, y="delay_risk", errorbar=None)
        plt.title("Delay Risk by Urgency Level")
        plt.xlabel("Urgency Level")
        plt.ylabel("Average Delay Risk")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig("outputs/charts/delay_by_urgency.png", dpi=300)
        plt.close()

    # 5. Processing time by delay status
    processing_col = find_column(df, ["processing_time", "process_time"])
    if processing_col:
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="delay_risk", y=processing_col)
        plt.title("Processing Time by Delay Status")
        plt.xlabel("Delay Risk")
        plt.ylabel("Processing Time")
        plt.tight_layout()
        plt.savefig("outputs/charts/processing_time_by_delay.png", dpi=300)
        plt.close()

    # 6. Shipping distance by delay status
    distance_col = find_column(df, ["shipping_distance", "distance"])
    if distance_col:
        plt.figure(figsize=(8, 5))
        sns.boxplot(data=df, x="delay_risk", y=distance_col)
        plt.title("Shipping Distance by Delay Status")
        plt.xlabel("Delay Risk")
        plt.ylabel("Shipping Distance")
        plt.tight_layout()
        plt.savefig("outputs/charts/shipping_distance_by_delay.png", dpi=300)
        plt.close()

    # 7. Correlation heatmap
    numeric_df = df.select_dtypes(include=["int64", "float64"])

    if numeric_df.shape[1] > 1:
        plt.figure(figsize=(12, 8))
        sns.heatmap(numeric_df.corr(), cmap="coolwarm", annot=False)
        plt.title("Correlation Heatmap")
        plt.tight_layout()
        plt.savefig("outputs/charts/correlation_heatmap.png", dpi=300)
        plt.close()

    print("\nVisualizations created successfully.")
