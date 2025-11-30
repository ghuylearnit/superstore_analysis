import pandas as pd

def load_superstore(path="data/Superstore.csv"):
    """
    Load dataset và trả về DataFrame.
    """
    try:
        df = pd.read_csv(path, encoding="ISO-8859-1")
        print("✅ Loaded dataset successfully!")
        return df
    except FileNotFoundError:
        print("❌ ERROR: File Superstore.csv không tìm thấy!")
        return None
