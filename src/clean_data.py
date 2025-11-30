import pandas as pd

def clean_superstore(df):
    """
    Làm sạch dataset: chuyển kiểu, xóa NA, chuẩn hóa dữ liệu.
    """

    df = df.dropna()

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    df["Sales"] = pd.to_numeric(df["Sales"])
    df["Profit"] = pd.to_numeric(df["Profit"])
    df["Discount"] = pd.to_numeric(df["Discount"])

    print("🧼 Data cleaned successfully!")

    return df
