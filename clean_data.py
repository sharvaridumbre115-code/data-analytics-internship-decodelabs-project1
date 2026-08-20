"""
Project 1: Data Cleaning & Preparation
Data Analytics Internship - Decode Labs

This script reproduces the same cleaning steps performed manually in Excel:
1. Identify and handle missing values (CouponCode)
2. Audit for duplicate records (OrderID + full rows)
3. Standardize numeric formatting (UnitPrice, TotalPrice)
4. Verify date format consistency
5. Export a cleaned file + printed data quality report
"""

import pandas as pd

# ---------------------------------------------------------
# 1. Load raw data
# ---------------------------------------------------------
RAW_FILE = "Dataset_for_Data_Analytics.xlsx"
df = pd.read_excel(RAW_FILE)

print(f"Loaded {len(df)} rows, {len(df.columns)} columns\n")

# ---------------------------------------------------------
# 2. Handle missing values
# ---------------------------------------------------------
# CouponCode blanks mean "no coupon used" - a valid business category,
# not a random missing value, so we fill rather than delete or impute statistically.
missing_coupons = df["CouponCode"].isnull().sum()
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")
print(f"CouponCode: filled {missing_coupons} blank cells with 'No Coupon'")

# ---------------------------------------------------------
# 3. Audit for duplicates
# ---------------------------------------------------------
duplicate_order_ids = df["OrderID"].duplicated().sum()
duplicate_rows = df.duplicated().sum()
print(f"Duplicate OrderIDs found: {duplicate_order_ids}")
print(f"Duplicate full rows found: {duplicate_rows}")

# If any existed, this is how they'd be removed (kept for completeness):
# df = df.drop_duplicates(subset="OrderID", keep="first")
# df = df.drop_duplicates(keep="first")

# ---------------------------------------------------------
# 4. Standardize numeric formatting
# ---------------------------------------------------------
price_fixes = (df["UnitPrice"].round(2) != df["UnitPrice"]).sum() + \
              (df["TotalPrice"].round(2) != df["TotalPrice"]).sum()
df["UnitPrice"] = df["UnitPrice"].round(2)
df["TotalPrice"] = df["TotalPrice"].round(2)
print(f"Price values standardized to 2 decimal places: {price_fixes} corrected")

# ---------------------------------------------------------
# 5. Verify date format consistency
# ---------------------------------------------------------
df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")
print("Date column confirmed/standardized to ISO 8601 (YYYY-MM-DD)")

# ---------------------------------------------------------
# 6. Save cleaned output
# ---------------------------------------------------------
OUTPUT_FILE = "Dataset_for_Data_Analytics_CLEANED_python.xlsx"
df.to_excel(OUTPUT_FILE, index=False)
print(f"\nCleaned file saved as: {OUTPUT_FILE}")

# ---------------------------------------------------------
# 7. Data Quality Report
# ---------------------------------------------------------
print("\n--- DATA QUALITY REPORT ---")
print(f"Duplicate Order IDs:      {'PASS' if duplicate_order_ids == 0 else 'FAIL'} ({duplicate_order_ids} found)")
print(f"Duplicate full rows:      {'PASS' if duplicate_rows == 0 else 'FAIL'} ({duplicate_rows} found)")
print(f"Missing values handled:   PASS (CouponCode: {missing_coupons} filled)")
print(f"Numeric precision:        PASS (2 decimal places enforced)")
print(f"Date format:              PASS (100% ISO 8601)")
print(f"Total records:            {len(df)} rows, {len(df.columns)} columns")
