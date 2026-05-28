import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────────────────────
# STEP 1 — LOAD DATA
# ─────────────────────────────────────────────────────────────────────────────
df = pd.read_csv("raw_sales_data.csv")
print("Raw shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())

# ─────────────────────────────────────────────────────────────────────────────
# STEP 2 — REMOVE DUPLICATES
# ─────────────────────────────────────────────────────────────────────────────
df = df.drop_duplicates()
print("After dedup:", len(df))

# ─────────────────────────────────────────────────────────────────────────────
# STEP 3 — FIX NEGATIVE PRICES
# ─────────────────────────────────────────────────────────────────────────────
df.loc[df["Unit_Price"] < 0, "Unit_Price"] = df.loc[df["Unit_Price"] < 0, "Unit_Price"].abs()

# ─────────────────────────────────────────────────────────────────────────────
# STEP 4 — REMOVE OUTLIERS (IQR method)
# ─────────────────────────────────────────────────────────────────────────────
df = df[df["Customer_Age"].isna() | df["Customer_Age"].between(18, 90)]
Q1 = df["Unit_Price"].quantile(0.25)
Q3 = df["Unit_Price"].quantile(0.75)
IQR = Q3 - Q1
upper = Q3 + 1.5 * IQR
df = df[df["Unit_Price"].isna() | (df["Unit_Price"] <= upper)]
q_upper = df["Quantity"].quantile(0.99)
df = df[df["Quantity"] <= q_upper]

# ─────────────────────────────────────────────────────────────────────────────
# STEP 5 — FILL MISSING VALUES
# ─────────────────────────────────────────────────────────────────────────────
df["Customer_Age"]    = df["Customer_Age"].fillna(df["Customer_Age"].median())
df["Unit_Price"]      = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Discount_Pct"]    = df["Discount_Pct"].fillna(0)
df["Customer_Rating"] = df["Customer_Rating"].fillna(df["Customer_Rating"].median())
df["Category"]        = df["Category"].fillna("Unknown")
df["Region"]          = df["Region"].fillna("Unknown")

# ─────────────────────────────────────────────────────────────────────────────
# STEP 6 — FEATURE ENGINEERING
# ─────────────────────────────────────────────────────────────────────────────
df["Revenue"]   = df["Quantity"] * df["Unit_Price"] * (1 - df["Discount_Pct"] / 100)
df["Date"]      = pd.to_datetime(df["Date"])
df["Month"]     = df["Date"].dt.month_name()
df["Month_Num"] = df["Date"].dt.month
df["Weekday"]   = df["Date"].dt.day_name()
df["Quarter"]   = df["Date"].dt.quarter.map({1:"Q1",2:"Q2",3:"Q3",4:"Q4"})

print("\nClean shape:", df.shape)
print("Missing after cleaning:", df.isnull().sum().sum())

# ─────────────────────────────────────────────────────────────────────────────
# STEP 7 — EDA SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
print("\nRevenue by Category:")
print(df.groupby("Category")["Revenue"].agg(["sum","mean","count"]).round(2))
print("\nTop Region:", df.groupby("Region")["Revenue"].sum().idxmax())

# ─────────────────────────────────────────────────────────────────────────────
# STEP 8 — VISUALIZATIONS
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle("Retail Sales Dashboard", fontsize=15, fontweight="bold")

cat_rev = df.groupby("Category")["Revenue"].sum().sort_values()
axes[0,0].barh(cat_rev.index, cat_rev.values, color="steelblue")
axes[0,0].set_title("Revenue by Category")

monthly = df.groupby("Month_Num")["Revenue"].sum()
axes[0,1].plot(monthly.index, monthly.values, marker="o", color="coral")
axes[0,1].set_title("Monthly Revenue Trend")

pay = df["Payment_Method"].value_counts()
axes[0,2].pie(pay.values, labels=pay.index, autopct="%1.1f%%")
axes[0,2].set_title("Payment Methods")

axes[1,0].hist(df["Unit_Price"], bins=30, color="mediumseagreen", edgecolor="white")
axes[1,0].set_title("Unit Price Distribution")

axes[1,1].hist(df["Customer_Rating"], bins=5, color="mediumpurple", edgecolor="white")
axes[1,1].set_title("Customer Ratings")

corr = df[["Customer_Age","Quantity","Unit_Price","Discount_Pct","Revenue"]].corr()
sns.heatmap(corr, annot=True, fmt=".2f", ax=axes[1,2], cmap="coolwarm")
axes[1,2].set_title("Correlation Matrix")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150, bbox_inches="tight")
plt.show()
print("Dashboard saved!")

df.to_csv("clean_sales_data.csv", index=False)
print("Clean data saved!")
