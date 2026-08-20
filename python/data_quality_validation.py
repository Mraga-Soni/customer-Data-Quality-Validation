import pandas as pd
import re
from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

project_dir = Path(__file__).resolve().parent.parent

input_file = project_dir / "data" / "customer_data_raw.csv"

output_dir = project_dir / "output"
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "customer_data_qa_output.csv"

# ==========================================
# Load Data
# ==========================================

df = pd.read_csv(input_file)

print("=" * 50)
print("CUSTOMER DATA QUALITY VALIDATION")
print("=" * 50)

print("\nTotal Records:", len(df))

# ==========================================
# 1. Missing Value Check
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())

df["name_check"] = (
    df["customer_name"]
      .fillna("")
      .str.strip()
      .ne("")
)

# ==========================================
# 2. Email Validation
# ==========================================

email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

df["email_check"] = df["email"].fillna("").apply(
    lambda x: bool(re.match(email_pattern, x))
)

# ==========================================
# 3. Phone Validation
# ==========================================

df["phone_check"] = df["phone"].astype(str).apply(
    lambda x: bool(re.fullmatch(r"\d{10}", x))
)

# ==========================================
# 4. Age Validation
# ==========================================

df["age_check"] = df["age"].between(18, 100)

# ==========================================
# 5. Purchase Amount Validation
# ==========================================

df["purchase_amount"] = pd.to_numeric(
    df["purchase_amount"],
    errors="coerce"
)

df["amount_check"] = df["purchase_amount"] >= 0

# ==========================================
# 6. Status Validation
# ==========================================

df["status_check"] = (
    df["status"]
      .str.lower()
      .isin(["active", "inactive"])
)

# ==========================================
# 7. Duplicate Detection
# ==========================================

df["duplicate_name"] = (
    df["customer_name"]
      .duplicated(keep=False)
)

df["duplicate_email"] = (
    df["email"]
      .str.lower()
      .duplicated(keep=False)
)

# ==========================================
# 8. Transaction Anomaly
# ==========================================

df["anomaly_flag"] = df["purchase_amount"] > 100000

# ==========================================
# 9. Overall QA Status
# ==========================================

df["qa_status"] = "PASS"

hard_fail = (
    (~df["name_check"]) |
    (~df["email_check"]) |
    (~df["phone_check"]) |
    (~df["age_check"]) |
    (~df["amount_check"]) |
    (~df["status_check"])
)

warning = (
    df["duplicate_name"] |
    df["duplicate_email"] |
    df["anomaly_flag"]
)

df.loc[warning, "qa_status"] = "WARNING"
df.loc[hard_fail, "qa_status"] = "FAIL"

# ==========================================
# 10. Validation Summary
# ==========================================

print("\nQA Status Summary:")
print(df["qa_status"].value_counts())

print("\nValidation Summary")
print("-" * 30)
print("Missing Customer Names :", (~df["name_check"]).sum())
print("Invalid Emails         :", (~df["email_check"]).sum())
print("Invalid Phone Numbers  :", (~df["phone_check"]).sum())
print("Invalid Ages           :", (~df["age_check"]).sum())
print("Negative Transactions  :", (~df["amount_check"]).sum())
print("Duplicate Names        :", df["duplicate_name"].sum())
print("Duplicate Emails       :", df["duplicate_email"].sum())
print("Transaction Anomalies  :", df["anomaly_flag"].sum())

# ==========================================
# 11. Detailed Results
# ==========================================

print("\nInvalid Customer Names:")
print(df.loc[
    ~df["name_check"],
    ["customer_id", "customer_name"]
])

print("\nInvalid Email Records:")
print(df.loc[
    ~df["email_check"],
    ["customer_id", "email"]
])

print("\nInvalid Age Records:")
print(df.loc[
    ~df["age_check"],
    ["customer_id", "age"]
])

print("\nNegative Transactions:")
print(df.loc[
    ~df["amount_check"],
    ["customer_id", "purchase_amount"]
])

print("\nDuplicate Customer Names:")
print(df.loc[
    df["duplicate_name"],
    ["customer_id", "customer_name"]
])

print("\nDuplicate Emails:")
print(df.loc[
    df["duplicate_email"],
    ["customer_id", "email"]
])

print("\nTransaction Anomalies:")
print(df.loc[
    df["anomaly_flag"],
    ["customer_id", "purchase_amount"]
])

# ==========================================
# 12. Save Output
# ==========================================

df.to_csv(output_file, index=False)

print("\nQA output saved to:", output_file)