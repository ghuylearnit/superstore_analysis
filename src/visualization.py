import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_discount_vs_profit(df):
    plt.figure(figsize=(8,5))
    sns.scatterplot(data=df, x="Discount", y="Profit", alpha=0.5)
    plt.title("Discount vs Profit")
    plt.grid(True)
    plt.show()

def plot_profit_by_discount_bins(df):
    df["Discount_bin"] = pd.cut(
        df["Discount"],
        bins=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 1],
        labels=["0-10%", "10-20%", "20-30%", "30-40%", "40-50%", ">50%"]
    )
    df.groupby("Discount_bin")["Profit"].sum().plot(kind="bar", figsize=(8,5))
    plt.title("Profit by Discount Levels")
    plt.grid(True)
    plt.show()

def export_discount_vs_profit(df):
    os.makedirs("report/images", exist_ok=True)
    plt.figure(figsize=(8,5))
    sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.5)
    plt.title("Discount vs Profit")
    plt.savefig("report/images/discount_vs_profit.png", bbox_inches='tight')
    plt.close()

def export_profit_by_discount_bins(df):
    os.makedirs("report/images", exist_ok=True)
    df['Discount_bin'] = pd.cut(
        df['Discount'],
        bins=[0,0.1,0.2,0.3,0.4,0.5,1],
        labels=['0-10%','10-20%','20-30%','30-40%','40-50%','>50%']
    )
    df.groupby("Discount_bin")["Profit"].sum().plot(kind="bar", figsize=(8,5))
    plt.title("Profit by Discount Level")
    plt.savefig("report/images/profit_by_discount_bin.png", bbox_inches='tight')
    plt.close()
