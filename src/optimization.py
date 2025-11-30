import numpy as np
import pandas as pd

def simulate_profit_delta(df, delta):
    temp = df.copy()
    new_discount = (temp["Discount"] + delta).clip(0, 0.9)
    temp["Sales_new"] = temp["Sales"] * (1 - new_discount) / (1 - temp["Discount"])
    temp["Cost"] = temp["Sales"] - temp["Profit"]
    temp["Profit_new"] = temp["Sales_new"] - temp["Cost"]
    return temp["Profit_new"].sum()

def optimize_discount_by_subcategory(df, deltas=np.arange(-0.2, 0.21, 0.02)):
    results = []
    for subcat, group in df.groupby("Sub-Category"):
        base_profit = group["Profit"].sum()
        best_profit = base_profit
        best_delta = 0.0
        for d in deltas:
            new_profit = simulate_profit_delta(group, d)
            if new_profit > best_profit:
                best_profit = new_profit
                best_delta = d
        results.append({
            "Sub-Category": subcat,
            "Base Profit": base_profit,
            "Best Delta": best_delta,
            "Optimized Profit": best_profit,
            "% Improvement": (best_profit - base_profit) / abs(base_profit) * 100 if base_profit != 0 else None
        })
    return pd.DataFrame(results).sort_values("% Improvement", ascending=False)
