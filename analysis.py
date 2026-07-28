# ============================================
# KOTAK MAHINDRA BANK FINANCIAL DASHBOARD
# analysis.py (Part 1A)
# ============================================

import pandas as pd
import numpy as np
import os

# --------------------------------------------
# File Paths
# --------------------------------------------

EXCEL_FILE = "data/Kotak Mah. Bank.xlsx"
OUTPUT_FILE = "data/company_financials_clean.csv"

print("=" * 60)
print("KOTAK MAHINDRA BANK FINANCIAL ANALYSIS")
print("=" * 60)

# --------------------------------------------
# Load Excel
# --------------------------------------------

try:
    excel = pd.ExcelFile(EXCEL_FILE)

    print("\nExcel Loaded Successfully")
    print("\nAvailable Sheets:")

    for sheet in excel.sheet_names:
        print("•", sheet)

except Exception as e:
    print("Error Loading Excel File")
    print(e)
    exit()

# --------------------------------------------
# Read Data Sheet
# --------------------------------------------

df = pd.read_excel(
    EXCEL_FILE,
    sheet_name="Data Sheet",
    header=None
)

print("\nData Sheet Loaded")

# --------------------------------------------
# Extract Financial Data
# --------------------------------------------

periods = df.iloc[15, 1:11].tolist()

sales = df.iloc[16, 1:11].tolist()

operating_profit = df.iloc[21, 1:11].tolist()

opm = df.iloc[22, 1:11].tolist()

other_income = df.iloc[24, 1:11].tolist()

depreciation = df.iloc[25, 1:11].tolist()

interest = df.iloc[26, 1:11].tolist()

pbt = df.iloc[27, 1:11].tolist()

net_profit = df.iloc[29, 1:11].tolist()

eps = df.iloc[31, 1:11].tolist()

# --------------------------------------------
# Create DataFrame
# --------------------------------------------

financial_df = pd.DataFrame({

    "Period": periods,

    "Sales": sales,

    "Operating_Profit": operating_profit,

    "OPM_Percent": opm,

    "Other_Income": other_income,

    "Interest": interest,

    "Depreciation": depreciation,

    "Profit_Before_Tax": pbt,

    "Net_Profit": net_profit,

    "EPS": eps

})

print("\nFinancial Data Extracted")

print(financial_df.head())

# --------------------------------------------
# Data Cleaning
# --------------------------------------------

financial_df.replace("-", np.nan, inplace=True)

# Fill Missing Values
financial_df = financial_df.fillna(0)

# Numeric Columns
numeric_columns = [
    "Sales",
    "Operating_Profit",
    "OPM_Percent",
    "Other_Income",
    "Interest",
    "Depreciation",
    "Profit_Before_Tax",
    "Net_Profit",
    "EPS"
]

# Convert to Numeric
for col in numeric_columns:
    financial_df[col] = pd.to_numeric(
        financial_df[col],
        errors="coerce"
    )

financial_df.fillna(0, inplace=True)

print("\nData Cleaning Completed")

print(financial_df.info())

# --------------------------------------------
# Profit Trend
# --------------------------------------------

financial_df["Profit_Trend"] = np.where(

    financial_df["Net_Profit"].diff() > 0,

    "Profit Grew",

    "Profit Declined"

)

financial_df.loc[0, "Profit_Trend"] = "Starting Period"

# --------------------------------------------
# Save Clean Dataset
# --------------------------------------------

financial_df.to_csv(

    OUTPUT_FILE,

    index=False

)

print("\nClean Dataset Saved")

print(OUTPUT_FILE)

print("\nPart 1A Completed Successfully")
# ============================================
# PART 1B
# Statistics, Charts & Machine Learning
# ============================================

import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

print("\n" + "="*60)
print("STATISTICAL ANALYSIS")
print("="*60)

# --------------------------------------------
# Growth Rate
# --------------------------------------------

financial_df["Sales_Growth"] = financial_df["Sales"].pct_change() * 100
financial_df["NetProfit_Growth"] = financial_df["Net_Profit"].pct_change() * 100

financial_df.fillna(0, inplace=True)

# --------------------------------------------
# Statistics
# --------------------------------------------

stats = pd.DataFrame({
    "Mean": financial_df[numeric_columns].mean(),
    "Median": financial_df[numeric_columns].median(),
    "Standard Deviation": financial_df[numeric_columns].std()
})

print("\nStatistics")
print(stats)

stats.to_csv("data/statistics.csv")

# --------------------------------------------
# Create Charts Folder
# --------------------------------------------

os.makedirs("charts", exist_ok=True)

# --------------------------------------------
# Sales & Net Profit Trend
# --------------------------------------------

plt.figure(figsize=(10,5))

plt.plot(
    financial_df["Period"],
    financial_df["Sales"],
    marker="o",
    label="Sales"
)

plt.plot(
    financial_df["Period"],
    financial_df["Net_Profit"],
    marker="o",
    label="Net Profit"
)

plt.title("Sales & Net Profit Trend")
plt.xlabel("Period")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()

plt.savefig("charts/sales_profit_trend.png")
plt.close()

# --------------------------------------------
# OPM Chart
# --------------------------------------------

plt.figure(figsize=(10,5))

plt.bar(
    financial_df["Period"],
    financial_df["OPM_Percent"]
)

plt.title("Operating Profit Margin")
plt.xlabel("Period")
plt.ylabel("OPM %")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/opm_chart.png")
plt.close()

# --------------------------------------------
# Box Plot
# --------------------------------------------

plt.figure(figsize=(6,5))

financial_df.boxplot(column="Net_Profit")

plt.title("Net Profit Distribution")

plt.tight_layout()

plt.savefig("charts/net_profit_boxplot.png")
plt.close()

print("\nCharts Saved Successfully")

# --------------------------------------------
# Machine Learning
# --------------------------------------------

financial_df["Target"] = financial_df["Profit_Trend"].map({
    "Profit Grew": 1,
    "Profit Declined": 0,
    "Starting Period": 0
})

financial_df["Target"] = financial_df["Target"].fillna(0).astype(int)

print("\nProfit Trend:")
print(financial_df["Profit_Trend"])

print("\nTarget:")
print(financial_df["Target"])
print(financial_df["Target"].dtype)

X = financial_df[[
    "Sales_Growth",
    "OPM_Percent",
    "Interest",
    "Other_Income"
]]

X = X.apply(pd.to_numeric, errors="coerce").fillna(0)

y = financial_df["Target"]

y = financial_df["Target"]

X = X.fillna(0)

# Small dataset check
if len(financial_df) >= 6:

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.30,
        random_state=42
    )

    # Logistic Regression

    lr = LogisticRegression()

    lr.fit(X_train, y_train)

    pred1 = lr.predict(X_test)

    lr_acc = accuracy_score(y_test, pred1)

    # Decision Tree

    dt = DecisionTreeClassifier(random_state=42)

    dt.fit(X_train, y_train)

    pred2 = dt.predict(X_test)

    dt_acc = accuracy_score(y_test, pred2)

else:

    lr_acc = 0
    dt_acc = 0

# --------------------------------------------
# Model Comparison
# --------------------------------------------

comparison = pd.DataFrame({

    "Model":[
        "Logistic Regression",
        "Decision Tree"
    ],

    "Accuracy":[
        round(lr_acc*100,2),
        round(dt_acc*100,2)
    ]

})

print("\nModel Comparison")
print(comparison)

comparison.to_csv(
    "data/model_comparison.csv",
    index=False
)

print("\nModel Comparison Saved")

print("\nAll Analysis Completed Successfully.")

print("\nGenerated Files:")

print("company_financials_clean.csv")
print("statistics.csv")
print("model_comparison.csv")

print("\nGenerated Charts:")

print("sales_profit_trend.png")
print("opm_chart.png")
print("net_profit_boxplot.png")
