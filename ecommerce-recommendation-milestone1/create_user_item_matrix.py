import pandas as pd


def create_user_item_matrix(df):
    """
    Create user-item interaction matrix
    """

    if "User_ID" not in df.columns or "ProdID" not in df.columns:
        raise ValueError("User_ID or ProdID column missing")

    user_item_matrix = df.pivot_table(
        index="User_ID",
        columns="ProdID",
        values="Rating",
        aggfunc="mean"
    )

    return user_item_matrix


if __name__ == "__main__":
    df = pd.read_csv("data/ecommerce_customer_churn_dataset.csv")
    matrix = create_user_item_matrix(df)
    print("User-Item Matrix Created")
    print(matrix.head())
