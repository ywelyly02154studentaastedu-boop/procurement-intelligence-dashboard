import os
import pandas as pd


def find_csv_file(folder_path="data/raw"):
    """
    Finds the first CSV file inside data/raw.
    This avoids problems if the file name is slightly different.
    """
    csv_files = [file for file in os.listdir(folder_path) if file.endswith(".csv")]

    if not csv_files:
        raise FileNotFoundError("No CSV file found inside data/raw folder.")

    return os.path.join(folder_path, csv_files[0])


def load_data():
    """
    Loads the procurement / supply chain delay dataset.
    """
    file_path = find_csv_file()
    df = pd.read_csv(file_path)

    print("Dataset loaded successfully.")
    print("File path:", file_path)
    print("Dataset shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nColumns:")
    print(df.columns.tolist())

    return df


if __name__ == "__main__":
    df = load_data()
