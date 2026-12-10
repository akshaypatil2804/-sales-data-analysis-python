"""
Sales Data Analysis - beginner practice project
Dataset: synthetic sample data created for learning; not real company data.
Run: python analysis.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# Basic data checks
print("Rows and columns:", df.shape)
print("Missing values by column:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# Key business metrics
total_revenue = df["revenue_inr"].sum()
total_profit = df["profit_inr"].sum()
total_units = df["quantity"].sum()
print(f"\nTotal revenue: Rs. {total_revenue:,.0f}")
print(f"Total profit: Rs. {total_profit:,.0f}")
print(f"Units sold: {total_units:,}")

# Analysis summaries
monthly = df.groupby("month", as_index=False)[["revenue_inr", "profit_inr"]].sum()
regional = df.groupby("region", as_index=False)[["revenue_inr", "profit_inr"]].sum()
products = df.groupby("product", as_index=False)[["quantity", "revenue_inr"]].sum()
monthly.to_csv(OUT / "monthly_summary.csv", index=False)
regional.to_csv(OUT / "regional_summary.csv", index=False)
products.to_csv(OUT / "product_summary.csv", index=False)

# Charts
plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue_inr"], marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUT / "monthly_revenue.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(regional["region"], regional["revenue_inr"])
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(OUT / "regional_revenue.png", dpi=150)
plt.close()

print("\nSaved summary CSV files and charts in the outputs folder.")
