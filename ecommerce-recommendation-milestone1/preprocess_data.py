import pandas as pd
import numpy as np


def load_data(filepath):
    """
    Load dataset from CSV file
    """
    df = pd.read_csv(filepath)
    return df


def clean_data(df):
    """
    Clean and preprocess the dataset
    """

    # Drop unwanted columns
    if "Unnamed: 0" in df.columns:
        df.drop(columns=["Unnamed: 0"], inplace=True)

    # Convert ID columns to numeric if exists
    for col in ["ID", "ProdID", "User_ID"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Replace invalid values with NaN
    df.replace(["", "NA", "null", "None"], np.nan, inplace=True)

    # Remove rows where ID or ProdID is 0
    if "ID" in df.columns:
        df = df[df["ID"] != 0]
    if "ProdID" in df.columns:
        df = df[df["ProdID"] != 0]

    # Drop rows where critical IDs are missing
    if "ID" in df.columns:
        df = df.dropna(subset=["ID"])
    if "ProdID" in df.columns:
        df = df.dropna(subset=["ProdID"])

    # Fill text columns with empty string
    text_columns = df.select_dtypes(include="object").columns
    df[text_columns] = df[text_columns].fillna("")

    # Remove "|" from image links if exists
    for col in df.columns:
        if "image" in col.lower():
            df[col] = df[col].str.replace("|", "", regex=False)

    # Reset index
    df.reset_index(drop=True, inplace=True)

    return df


if __name__ == "__main__":
    df = load_data("data/ecommerce_customer_churn_dataset.csv")
    df = clean_data(df)
    print("Data cleaned successfully")
    print("Shape:", df.shape)
