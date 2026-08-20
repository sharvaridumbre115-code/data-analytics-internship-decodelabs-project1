# Project 1: Data Cleaning & Preparation
**Data Analytics Internship — Decode Labs**

## Overview
This project involved cleaning a raw e-commerce dataset (1,200 records, 14 columns) to prepare it for downstream analysis. The focus was on data integrity: identifying missing values, auditing for duplicates, and standardizing formats — not building charts or models.

## Objectives
- Identify missing or null values
- Remove duplicate records
- Correct inconsistent data formats (dates, numbers, text)
- Document every change made, with reasoning

## Process

### 1. Missing Values
`CouponCode` had 309 blank entries (~26% of rows). Rather than deleting these rows or applying statistical imputation, blanks were filled with `"No Coupon"` — treating it as a valid business category (a customer who didn't use a coupon), not a random data gap.

### 2. Duplicate Audit
- Checked all 1,200 `OrderID` values for duplicates → **0 found**
- Checked for fully duplicated rows → **0 found**

The dataset was already clean on this front; this step served as verification, not correction.

### 3. Format Standardization
- `UnitPrice` and `TotalPrice` had inconsistent decimal precision, including floating-point drift (e.g. `769.3799999999999`). Rounded all values to standard 2-decimal currency format.
- `Date` column was audited and confirmed already consistent in ISO 8601 (`YYYY-MM-DD`) format.

## Verification Against Quality Gate

| Check | Threshold | Result | Status |
|---|---|---|---|
| Duplicate Order IDs | 0% error rate | 0 duplicates found | ✅ PASS |
| Duplicate full rows | 0 duplicates | 0 duplicates found | ✅ PASS |
| Date format consistency | 0% error rate | 100% ISO 8601 | ✅ PASS |
| Missing values | All fields addressed | CouponCode blanks resolved | ✅ PASS |
| Numeric precision | 2 decimal places | UnitPrice & TotalPrice standardized | ✅ PASS |

## Files in this Repo
- `Dataset_for_Data_Analytics_CLEANED.xlsx` — final cleaned dataset, with `Cleaned_Data`, `Change_Log`, and `Data_Quality_Report` sheets
- `clean_data.py` — Python (pandas) script that reproduces the same cleaning steps programmatically
- `README.md` — this file

## Tools Used
- **Excel** — manual cleaning, formulas, filters, Remove Duplicates, Format Cells (primary method used)
- **Python (pandas)** — script version reproducing the same logic, for reproducibility/automation

## Key Takeaway
Data cleaning isn't just deleting bad rows — it's making judgment calls (like treating a blank coupon field as a real category) and documenting *why*, so the process is transparent and reproducible.
