import pandas as pd

policy_df = pd.read_csv("../data/policy_sales_data.csv")
claims_df = pd.read_csv("../data/claims_data.csv")

policy_df["Policy_Purchase_Date"] = pd.to_datetime(policy_df["Policy_Purchase_Date"])
claims_df["Claim_Date"] = pd.to_datetime(claims_df["Claim_Date"])

# Total premium
total_premium = policy_df["Premium"].sum()

# Claims by year
claims_df["Year"] = claims_df["Claim_Date"].dt.year
claims_df["Month"] = claims_df["Claim_Date"].dt.month

claim_cost_year = claims_df.groupby("Year")["Claim_Amount"].sum()

claim_cost_month = claims_df.groupby(["Year","Month"])["Claim_Amount"].sum()

# Claim ratio by tenure
merged = claims_df.merge(policy_df, on=["Customer_ID","Vehicle_ID"])

tenure_ratio = merged.groupby("Policy_Tenure").agg(
    claims=("Claim_Amount","sum"),
    premium=("Premium","sum")
)

tenure_ratio["claim_to_premium_ratio"] = tenure_ratio["claims"] / tenure_ratio["premium"]

# Claim ratio by purchase month
policy_df["Purchase_Month"] = policy_df["Policy_Purchase_Date"].dt.month

merged2 = claims_df.merge(policy_df, on=["Customer_ID","Vehicle_ID"])

month_ratio = merged2.groupby("Purchase_Month").agg(
    claims=("Claim_Amount","sum"),
    premium=("Premium","sum")
)

month_ratio["claim_ratio"] = month_ratio["claims"] / month_ratio["premium"]

with open("../output/analytics_results.txt","w") as f:

    f.write(f"Total Premium 2024: {total_premium}\n\n")

    f.write("Claim Cost by Year\n")
    f.write(str(claim_cost_year))

    f.write("\n\nClaim Ratio by Tenure\n")
    f.write(str(tenure_ratio))

    f.write("\n\nClaim Ratio by Month\n")
    f.write(str(month_ratio))

print("Analytics completed")