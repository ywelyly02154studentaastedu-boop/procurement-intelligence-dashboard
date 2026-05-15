import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


def prepare_ml_data(df):
    """
    Prepares X and y for machine learning.
    """
    target = "delay_risk"

    drop_cols = [target]

    # Drop date columns and high-cardinality IDs
    for col in df.columns:
        if "date" in col or "id" in col:
            drop_cols.append(col)

    X = df.drop(columns=list(set(drop_cols)), errors="ignore")
    y = df[target]

    # Convert categorical variables into dummy variables
    X = pd.get_dummies(X, drop_first=True)

    return X, y


def run_machine_learning(df):
    """
    Runs multiple ML models and compares performance.
    """
    os.makedirs("outputs/tables", exist_ok=True)
    os.makedirs("outputs/charts", exist_ok=True)
    os.makedirs("models", exist_ok=True)

    X, y = prepare_ml_data(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
    }

    model_results = []
    best_model = None
    best_model_name = None
    best_f1 = -1
    best_predictions = None

    for model_name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, zero_division=0)
        recall = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)

        model_results.append(
            {
                "Model": model_name,
                "Accuracy": accuracy,
                "Precision": precision,
                "Recall": recall,
                "F1-score": f1,
            }
        )

        if f1 > best_f1:
            best_f1 = f1
            best_model = model
            best_model_name = model_name
            best_predictions = y_pred

    model_comparison = pd.DataFrame(model_results)
    model_comparison.to_csv("outputs/tables/model_comparison.csv", index=False)

    # Best model evaluation
    conf_matrix = confusion_matrix(y_test, best_predictions)
    conf_matrix_df = pd.DataFrame(
        conf_matrix,
        index=["Actual On-Time", "Actual Delayed"],
        columns=["Predicted On-Time", "Predicted Delayed"],
    )
    conf_matrix_df.to_csv("outputs/tables/confusion_matrix.csv")

    report = classification_report(y_test, best_predictions, output_dict=True)
    report_df = pd.DataFrame(report).transpose()
    report_df.to_csv("outputs/tables/classification_report.csv")

    # Feature importance if model supports it
    if hasattr(best_model, "feature_importances_"):
        feature_importance = pd.DataFrame(
            {"Feature": X.columns, "Importance": best_model.feature_importances_}
        ).sort_values(by="Importance", ascending=False)

        feature_importance.to_csv("outputs/tables/feature_importance.csv", index=False)

        plt.figure(figsize=(10, 8))
        sns.barplot(data=feature_importance.head(15), x="Importance", y="Feature")
        plt.title(f"Top Feature Importance - {best_model_name}")
        plt.tight_layout()
        plt.savefig("outputs/charts/feature_importance.png", dpi=300)
        plt.close()

    else:
        feature_importance = pd.DataFrame()

    # Confusion matrix chart
    plt.figure(figsize=(7, 5))
    sns.heatmap(conf_matrix_df, annot=True, fmt="d", cmap="Blues")
    plt.title(f"Confusion Matrix - {best_model_name}")
    plt.tight_layout()
    plt.savefig("outputs/charts/confusion_matrix.png", dpi=300)
    plt.close()

    # Save best model
    joblib.dump(best_model, "models/best_delay_prediction_model.pkl")

    print("\nMachine learning completed.")
    print("\nModel comparison:")
    print(model_comparison)
    print("\nBest model:", best_model_name)
    print("\nConfusion matrix:")
    print(conf_matrix_df)
    print("\nClassification report:")
    print(report_df)

    return {
        "model_comparison": model_comparison,
        "best_model_name": best_model_name,
        "confusion_matrix": conf_matrix_df,
        "classification_report": report_df,
        "feature_importance": feature_importance,
    }
