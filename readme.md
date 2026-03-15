# Insurance Policy Sales & Claims Analytics

This project simulates insurance policy sales and claims data to analyze profitability and risk patterns using Python and data analytics techniques.

## Project Overview

The objective of this project is to generate synthetic insurance datasets and perform analysis on policy sales and claims. The dataset simulates policy purchases during 2024 and claims occurring during 2025 and early 2026.

The analysis focuses on understanding premium collection, claim costs, and profitability across different policy tenures.

## Dataset Description

### Policy Sales Data

- 1,000,000 customers purchased policies in 2024
- Policy tenure distribution:
  - 1 year → 20%
  - 2 years → 30%
  - 3 years → 40%
  - 4 years → 10%

Additional assumptions:

- Vehicle value = ₹100,000
- Premium = ₹100 × policy tenure
- Policy start date = purchase date + 365 days

### Claims Data

Claims are simulated under the following conditions:

**2025 Claims**
- 30% of vehicles purchased on the 7th, 14th, 21st, and 28th of each month file claims.
- Claim occurs on the policy start date.
- Claim amount = 10% of vehicle value.

**2026 Claims**
- 10% of vehicles with 4-year policies file claims.
- Claims occur between January 1 and February 28, 2026.

## Analysis Performed

The project calculates:

- Total premium collected in 2024
- Claim cost by year and month
- Claim-to-premium ratio by policy tenure
- Claim ratio by policy purchase month

## Project Structure


insurance-policy-analytics
│
├── data
│ ├── policy_sales_data.csv
│ └── claims_data.csv
│
├── scripts
│ ├── generate_policy_data.py
│ ├── generate_claims_data.py
│ └── analytics.py
│
├── output
│ └── analytics_results.txt
│
└── README.md


## Tools Used

- Python
- Pandas
- NumPy
- Data Analysis Techniques

## How to Run the Project

1. Generate policy dataset


python generate_policy_data.py


2. Generate claims dataset


python generate_claims_data.py


3. Run analytics


python analytics.py


## Author

Shatakshi Tiwari