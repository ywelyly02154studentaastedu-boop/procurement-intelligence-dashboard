from scripts.data_loading import load_data
from scripts.data_cleaning import clean_data
from scripts.eda_analysis import run_eda_analysis
from scripts.supplier_evaluation import run_supplier_evaluation
from scripts.visualization import create_visualizations
from scripts.machine_learning import run_machine_learning


def main():
    print("\nStarting Procurement Intelligence Dashboard Project...")

    # Step 1: Load data
    df = load_data()

    # Step 2: Clean data
    df = clean_data(df)

    # Step 3: EDA and KPIs
    eda_results = run_eda_analysis(df)

    # Step 4: Supplier evaluation
    supplier_results = run_supplier_evaluation(df)

    # Step 5: Visualizations
    create_visualizations(df)

    # Step 6: Machine learning
    ml_results = run_machine_learning(df)

    print("\nProject completed successfully.")
    print("Check outputs/tables for CSV results.")
    print("Check outputs/charts for chart images.")
    print("Run the dashboard using:")
    print("streamlit run dashboard/app.py")


if __name__ == "__main__":
    main()
