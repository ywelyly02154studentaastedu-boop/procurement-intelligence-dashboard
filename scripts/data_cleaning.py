import os
import numpy as np
import pandas as pd


def clean_column_names(df):
    """
    Converts column names into clean snake_case format.
    """
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
        .str.replace("/", "_")
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
    )
    return df


def find_delay_target_column(df):
    """
    Tries to identify the delay target column automatically.
    """
    possible_targets = [
        "delay_risk",
        "delivery_delay",
        "delayed",
        "is_delayed",
        "late_delivery",
        "order_delayed",
        "delay",
        "risk",
    ]

    for col in possible_targets:
        if col in df.columns:
            return col

    return None


def create_delay_risk_target(df):
    """
    Creates a delay_risk column if the dataset has a delay-related column.
    If delay_risk already exists, it converts it to 0/1.
    """
    target_col = find_delay_target_column(df)

    if target_col is not None:
        if target_col != "delay_risk":
            df["delay_risk"] = df[target_col]
        else:
            df["delay_risk"] = df[target_col]

        # Convert Yes/No, True/False, Delayed/On-Time into 0/1
        if df["delay_risk"].dtype == "object":
            df["delay_risk"] = (
                df["delay_risk"]
                .astype(str)
                .str.lower()
                .str.strip()
                .map(
                    {
                        "yes": 1,
                        "true": 1,
                        "delayed": 1,
                        "delay": 1,
                        "late": 1,
                        "high": 1,
                        "risk": 1,
                        "1": 1,
                        "no": 0,
                        "false": 0,
                        "on time": 0,
                        "on-time": 0,
                        "ontime": 0,
                        "not delayed": 0,
                        "low": 0,
                        "safe": 0,
                        "0": 0,
                    }
                )
            )

        df["delay_risk"] = pd.to_numeric(df["delay_risk"], errors="coerce")
        df["delay_risk"] = df["delay_risk"].fillna(0).astype(int)

    else:
        raise ValueError(
            "No delay target column found. Please check the dataset columns and identify the delay outcome column."
        )

    return df


def create_supplier_reliability_level(df):
    """
    Creates supplier reliability levels if supplier_reliability column exists.
    """
    possible_cols = [
        "supplier_reliability",
        "supplier_reliability_score",
        "supplier_score",
        "reliability",
    ]

    reliability_col = None
    for col in possible_cols:
        if col in df.columns:
            reliability_col = col
            break

    if reliability_col is None:
        print(
            "No supplier reliability column found. Supplier reliability level will not be created."
        )
        return df, None

    # Convert to numeric
    df[reliability_col] = pd.to_numeric(df[reliability_col], errors="coerce")

    max_value = df[reliability_col].max()

    # If reliability is 0-100, convert thresholds accordingly
    if max_value > 1:
        high_threshold = 75
        medium_threshold = 50
    else:
        high_threshold = 0.75
        medium_threshold = 0.50

    df["supplier_reliability_level"] = np.where(
        df[reliability_col] >= high_threshold,
        "High Reliability",
        np.where(
            df[reliability_col] >= medium_threshold,
            "Medium Reliability",
            "Low Reliability",
        ),
    )

    return df, reliability_col


def create_order_risk_level(df):
    """
    Creates a simple risk level based on delay_risk and urgency if possible.
    """
    urgency_cols = [col for col in df.columns if "urgency" in col]

    if urgency_cols:
        urgency_col = urgency_cols[0]
        df[urgency_col] = df[urgency_col].astype(str).str.lower()

        df["order_risk_level"] = np.where(
            (df["delay_risk"] == 1)
            & (df[urgency_col].str.contains("high|urgent", na=False)),
            "High Risk",
            np.where(df["delay_risk"] == 1, "Medium Risk", "Low Risk"),
        )
    else:
        df["order_risk_level"] = np.where(
            df["delay_risk"] == 1, "High Risk", "Low Risk"
        )

    return df


def clean_data(df):
    """
    Main cleaning function.
    """
    os.makedirs("data/processed", exist_ok=True)

    df = df.copy()

    # Clean column names
    df = clean_column_names(df)

    # Remove duplicates
    duplicates_before = df.duplicated().sum()
    df = df.drop_duplicates()

    # Convert date columns if any exist
    for col in df.columns:
        if "date" in col:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Create target variable
    df = create_delay_risk_target(df)

    # Create supplier reliability level
    df, reliability_col = create_supplier_reliability_level(df)

    # Create order risk level
    df = create_order_risk_level(df)

    # Fill missing numeric values with mean
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

    # Fill missing categorical values
    categorical_cols = df.select_dtypes(include=["object"]).columns
    df[categorical_cols] = df[categorical_cols].fillna("Unknown")

    # Save cleaned file
    output_path = "data/processed/cleaned_procurement_data.csv"
    df.to_csv(output_path, index=False)

    print("\nData cleaning completed.")
    print("Duplicates removed:", duplicates_before)
    print("Cleaned dataset shape:", df.shape)
    print("Cleaned data saved to:", output_path)
    print("Target variable: delay_risk")
    if reliability_col:
        print("Supplier reliability column used:", reliability_col)

    return df
