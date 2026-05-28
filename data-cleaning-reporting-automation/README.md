# 🧹 Data Cleaning & Visualization Project
### Retail Sales Dataset — Python | Pandas | Matplotlib | Seaborn

![Dashboard Screenshot](screenshot.png)

---

## 📌 Project Overview

This project performs **end-to-end data preprocessing and visual analysis** on a raw retail sales dataset containing real-world data quality issues — missing values, duplicates, outliers, and data entry errors.

The cleaned dataset is then used to generate **7 interactive visualizations** and a full insights dashboard.

---

## 📁 Project Structure

```
data-cleaning-project/
│
├── raw_sales_data.csv           ← Raw dirty dataset (1,030 rows)
├── clean_sales_data.csv         ← Cleaned output (978 rows, 0 missing)
├── data_cleaning.py             ← Full Python source code
├── data_cleaning_project.html   ← Interactive HTML report (open in browser)
├── output.txt                   ← Console output log
├── screenshot.png               ← Dashboard screenshot
└── README.md                    ← This file
```

---

## 📊 Dataset Description

**File:** `raw_sales_data.csv`  
**Domain:** Retail Sales  
**Period:** 2023–2024  
**Records:** 1,030 rows × 12 columns

| Column | Type | Description |
|--------|------|-------------|
| `Order_ID` | string | Unique order identifier |
| `Date` | datetime | Order date |
| `Customer_Age` | float | Age of the customer |
| `Category` | string | Product category |
| `Product` | string | Product name |
| `Quantity` | int | Units ordered |
| `Unit_Price` | float | Price per unit ($) |
| `Discount_Pct` | float | Discount percentage (0–40%) |
| `Region` | string | Sales region |
| `Payment_Method` | string | Payment type |
| `Customer_Rating` | float | Rating (1–5) |
| `Revenue` | float | Computed: Qty × Price × (1 – Discount) |

---

## 🐛 Data Quality Issues Found

| Issue | Count | Action Taken |
|-------|-------|--------------|
| Duplicate rows | 29 | Removed with `drop_duplicates()` |
| Missing values | 948 | Filled with median / mode / "Unknown" |
| Negative prices | 5 | Fixed with `abs()` |
| Age outliers (>90) | 8 | Removed |
| Price outliers (IQR) | 15 | Removed using IQR fence |
| Quantity outliers (>99th pct) | 0 | Capped |

---

## 🔧 Data Cleaning Steps

### Step 1 — Load & Inspect
```python
df = pd.read_csv("raw_sales_data.csv")
print(df.shape)           # (1030, 12)
print(df.isnull().sum())  # 948 total missing
print(df.duplicated().sum())  # 29 duplicates
```

### Step 2 — Remove Duplicates
```python
df = df.drop_duplicates()
```

### Step 3 — Fix Negative Prices
```python
df.loc[df["Unit_Price"] < 0, "Unit_Price"] = \
    df.loc[df["Unit_Price"] < 0, "Unit_Price"].abs()
```

### Step 4 — Remove Outliers (IQR Method)
```python
# Age
df = df[df["Customer_Age"].isna() | df["Customer_Age"].between(18, 90)]

# Price — IQR fence
Q1, Q3 = df["Unit_Price"].quantile([0.25, 0.75])
IQR = Q3 - Q1
df = df[df["Unit_Price"].isna() | (df["Unit_Price"] <= Q3 + 1.5 * IQR)]

# Quantity
df = df[df["Quantity"] <= df["Quantity"].quantile(0.99)]
```

### Step 5 — Fill Missing Values
```python
df["Customer_Age"]    = df["Customer_Age"].fillna(df["Customer_Age"].median())
df["Unit_Price"]      = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Discount_Pct"]    = df["Discount_Pct"].fillna(0)
df["Customer_Rating"] = df["Customer_Rating"].fillna(df["Customer_Rating"].median())
df["Category"]        = df["Category"].fillna("Unknown")
df["Region"]          = df["Region"].fillna("Unknown")
```

### Step 6 — Feature Engineering
```python
df["Revenue"]   = df["Quantity"] * df["Unit_Price"] * (1 - df["Discount_Pct"] / 100)
df["Date"]      = pd.to_datetime(df["Date"])
df["Month"]     = df["Date"].dt.month_name()
df["Quarter"]   = df["Date"].dt.quarter.map({1:"Q1",2:"Q2",3:"Q3",4:"Q4"})
df["Weekday"]   = df["Date"].dt.day_name()
```

---

## 📈 Visualizations

| # | Chart | Insight |
|---|-------|---------|
| 1 | Data Quality Before/After | Shows missing values and row counts |
| 2 | Revenue by Category & Region | Top performers identified |
| 3 | Monthly & Quarterly Trends | Seasonal revenue patterns |
| 4 | Variable Distributions | Price, age, rating, discount spread |
| 5 | Payment Methods & Products | UPI/Credit Card dominance |
| 6 | Correlation Heatmap | Unit_Price & Quantity drive Revenue most |
| 7 | Box Plots Before/After | Outlier removal impact |

---

## 📊 Key Findings

- 💰 **Total Revenue:** $3,892,396 across 978 clean orders  
- 🏆 **Top Category:** Furniture ($731,206 total)  
- 🌍 **Top Region:** East ($812,765 total)  
- 📅 **Best Month:** January  
- 💳 **Most Used Payment:** Cash & Credit Card (~26% each)  
- 🔗 **Strongest Correlator:** Unit_Price → Revenue (r = 0.69)  
- ⭐ **Avg Customer Rating:** 2.90 / 5.0  

---

## 🚀 How to Run

### 1. Install Requirements
```bash
pip install pandas numpy matplotlib seaborn scipy
```

### 2. Run the Script
```bash
python data_cleaning.py
```

### 3. View the Report
Open `data_cleaning_project.html` in any browser for the full interactive dashboard.

---

## 🛠️ Libraries Used

| Library | Version | Purpose |
|---------|---------|---------|
| `pandas` | ≥1.5 | Data loading, cleaning, analysis |
| `numpy` | ≥1.23 | Numerical operations |
| `matplotlib` | ≥3.6 | Static visualizations |
| `seaborn` | ≥0.12 | Statistical plots & heatmaps |
| `scipy` | ≥1.9 | Statistical utilities |

---

## 🎯 Expected Outcome

> ✅ Learn data preprocessing, visualization, and storytelling with data

This project demonstrates:
- Real-world data cleaning techniques (IQR, median imputation, deduplication)
- Exploratory Data Analysis (EDA) with 7 chart types
- Feature engineering from raw columns
- Visual storytelling with a full dashboard
- Clean, reproducible Python code

---

## 👤 Author

**Student Project** — Data Cleaning & Visualization  
**Domain:** Retail Sales Analytics  
**Tools:** Python · Pandas · Matplotlib · Seaborn  
**Submitted:** May 2026

---

> *Dataset is synthetically generated to simulate real-world retail data quality issues for educational purposes.*
