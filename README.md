# Customer Data Quality Validation

## Project Overview

This project demonstrates a complete **Customer Data Quality Validation** process using **Python (Pandas)** and **MySQL**. The objective is to identify and report data quality issues before customer data is used for analytics, reporting, or business decision-making.

The project simulates a real-world scenario where raw customer data contains missing values, invalid formats, duplicate records, and transaction anomalies. Validation rules are applied using Python and SQL to generate a final QA report.

---

# Project Workflow

```
Excel Dataset
      │
      ▼
Export to CSV
      │
      ▼
Python Validation (Pandas)
      │
      ▼
QA Status Generation
      │
      ▼
SQL Validation (MySQL)
      │
      ▼
Final QA Report
```

---

# Excel Dataset

The Excel workbook contains the following sheets.

## 1. Raw Data

Contains the original customer records before validation.

![Raw Data](images/raw_data.png)

---

## 2. Validation Rules

Lists all business rules used during data validation.

![Validation Rules](images/validation_rules.png)

---

## 3. QA Validation

Displays validation flags generated for every customer record.

![QA Validation](images/QA_validation_rules.png)

---

## 4. Issue Log

Contains records that failed one or more validation rules.

![Issue Log](images/issue_log.png)

---

## 5. QA Summary

Displays the overall summary of PASS, WARNING, and FAIL records.

![QA Summary](images/QA_summary.png)

---

# Dataset Description

The dataset contains customer information including:

- Customer ID
- Customer Name
- Email Address
- Phone Number
- Age
- Country
- Signup Date
- Purchase Amount
- Customer Status

Total Records: **25**

---

# Validation Rules

The following validation checks are performed.

| Validation | Description |
|------------|-------------|
| Missing Customer Name | Customer name should not be blank |
| Email Validation | Email must follow a valid format |
| Phone Validation | Phone number must contain exactly 10 digits |
| Age Validation | Age must be between 18 and 100 |
| Purchase Amount Validation | Purchase amount cannot be negative |
| Status Validation | Status must be Active or Inactive |
| Duplicate Customer Name | Duplicate customer names are flagged |
| Duplicate Email | Duplicate email addresses are flagged |
| Transaction Anomaly | Purchase amount greater than 100000 is flagged |

---

# Python Validation

The Python script performs the following steps:

- Reads customer data from CSV
- Checks missing values
- Validates email addresses using Regular Expressions
- Validates phone numbers
- Validates customer age
- Checks purchase amount
- Validates customer status
- Detects duplicate customer names
- Detects duplicate email addresses
- Identifies transaction anomalies
- Generates QA Status (PASS / WARNING / FAIL)
- Exports the final QA report

---

# SQL Validation

The SQL script validates customer data stored in MySQL.

Implemented checks include:

- Total Record Count
- Missing Customer Names
- Invalid Ages
- Negative Purchase Amounts
- Duplicate Customer IDs
- Duplicate Emails
- Invalid Status Values
- Suspicious Transactions
- Country Distribution
- Multiple QA Issue Detection

---

# QA Status

Each customer record is classified into one of the following categories.

| Status | Description |
|--------|-------------|
| PASS | Record passed all validation checks |
| WARNING | Duplicate records or transaction anomalies detected |
| FAIL | Critical validation failures detected |

---

# Output

The project generates a validated report named:

```
customer_data_qa_output.csv
```

The output contains:

- Original customer data
- Validation flags
- QA Status

---

# Technologies Used

- Python
- Pandas
- MySQL
- SQL
- Excel
- CSV
- Regular Expressions (Regex)

---

# Project Structure

```
Customer_Data_Quality_Validation/
│
├── data/
│   └── customer_data_raw.csv
│
├── images/
│   ├── raw_data.png
│   ├── validation_rules.png
│   ├── Qa_validation_rules.png
│   ├── issue_log.png
│   └── QA_summary.png
│
├── output/
│   └── customer_data_qa_output.csv
│
├── python/
│   └── data_quality_validation.py
│
├── sql/
│   ├── customer_db.sql
│   └── data_quality_checks.sql
│
└── README.md
```

---

# How to Run

Clone the repository.

```bash
git clone https://github.com/yourusername/Customer_Data_Quality_Validation.git
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the Python validation script.

```bash
python python/data_quality_validation.py
```

Import the CSV file into MySQL and execute the SQL validation queries.

---

# Learning Outcomes

This project demonstrates practical knowledge of:

- Data Quality Assurance (Data QA)
- Data Validation
- Data Cleaning
- SQL Querying
- Python Automation
- Pandas
- ETL Validation
- Business Rule Implementation
- Exception Detection
- Quality Reporting

---

# Why This Project?

This project was developed to demonstrate practical **Data QA** skills relevant to data-driven organizations. It showcases how SQL and Python can be used together to validate structured datasets, detect inconsistencies, and generate automated quality reports before data is consumed by downstream systems.

---

# Author

**Mraga Soni**

Aspiring Data QA Engineer

Skills: SQL • Python • Pandas • MySQL • Excel • Data Quality Validation
