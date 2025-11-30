import pandas as pd

def simulate_profit(df, discount_change):
    temp = df.copy()
    new_discount = (temp["Discount"] + discount_change).clip(0, 0.9)

    temp["Sales_new"] = temp["Sales"] * (1 - new_discount) / (1 - temp["Discount"])
    temp["Cost"] = temp["Sales"] - temp["Profit"]
    temp["Profit_new"] = temp["Sales_new"] - temp["Cost"]

    return temp["Profit_new"].sum()

def sensitivity_table(df):
    base_profit = df["Profit"].sum()
    changes = [-0.10, -0.05, 0, 0.05, 0.10]
    results = []

    for ch in changes:
        new_profit = simulate_profit(df, ch)
        pct = ((new_profit - base_profit) / base_profit) * 100
        results.append([f"{ch*100:.0f}%", new_profit, pct])

    table = pd.DataFrame(results, columns=["Discount Change", "New Profit", "% Change"])
    
    print("\n📋 DISCOUNT SENSITIVITY TABLE:")
    print(table)

    return table
