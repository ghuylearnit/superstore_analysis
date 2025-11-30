import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

@st.cache_data
def load_data():
    return pd.read_csv("data/Superstore.csv", encoding="ISO-8859-1")

df = load_data()

st.title("📊 Superstore Interactive Dashboard")

# Filters
cols = st.columns(3)
with cols[0]:
    cat = st.multiselect("Category", options=df["Category"].unique(), default=list(df["Category"].unique()))
with cols[1]:
    region = st.multiselect("Region", options=df["Region"].unique(), default=list(df["Region"].unique()))
with cols[2]:
    segment = st.multiselect("Segment", options=df["Segment"].unique(), default=list(df["Segment"].unique()))

filtered = df[
    df["Category"].isin(cat) &
    df["Region"].isin(region) &
    df["Segment"].isin(segment)
]

st.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
st.metric("Total Profit", f"${filtered['Profit'].sum():,.0f}")
st.metric("Avg Discount", f"{filtered['Discount'].mean():.2%}")

st.subheader("Profit by Sub-Category")
sub_profit = filtered.groupby("Sub-Category")["Profit"].sum().sort_values()
st.bar_chart(sub_profit)

st.subheader("Discount vs Profit (scatter)")
fig, ax = plt.subplots()
sns.scatterplot(data=filtered, x="Discount", y="Profit", alpha=0.5, ax=ax)
st.pyplot(fig)
