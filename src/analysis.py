def describe_data(df):
    print("\n📊 SUMMARY STATISTICS:")
    print(df[["Sales", "Profit", "Discount"]].describe())

def profit_by_category(df):
    print("\n💰 Profit by Category:")
    print(df.groupby("Category")["Profit"].sum())

def loss_subcategories(df):
    print("\n🔻 Top Loss-Making Sub-Categories:")
    print(df.groupby("Sub-Category")["Profit"].sum().sort_values().head(10))
