import pandas as pd
import numpy as np

policy_df = pd.read_csv("../data/policy_sales_data.csv")

policy_df["Policy_Purchase_Date"] = pd.to_datetime(policy_df["Policy_Purchase_Date"])
policy_df["Policy_Start_Date"] = pd.to_datetime(policy_df["Policy_Start_Date"])

claim_days = [7,14,21,28]

claims_eligible = policy_df[
    policy_df["Policy_Purchase_Date"].dt.day.isin(claim_days)
]

claims_2025 = claims_eligible.sample(frac=0.30)

claims_2025["Claim_ID"] = range(1, len(claims_2025)+1)
claims_2025["Claim_Date"] = claims_2025["Policy_Start_Date"]
claims_2025["Claim_Amount"] = 10000
claims_2025["Claim_Type"] = 1

claims_2025 = claims_2025[
    ["Claim_ID","Customer_ID","Vehicle_ID","Claim_Amount","Claim_Date","Claim_Type"]
]

claims_4yr = policy_df[policy_df["Policy_Tenure"] == 4]

claims_2026 = claims_4yr.sample(frac=0.10)

claim_dates = pd.date_range("2026-01-01","2026-02-28")

claims_2026["Claim_Date"] = np.random.choice(claim_dates,len(claims_2026))
claims_2026["Claim_Amount"] = 10000
claims_2026["Claim_Type"] = 2

claims_2026["Claim_ID"] = range(
    len(claims_2025)+1,
    len(claims_2025)+len(claims_2026)+1
)

claims_2026 = claims_2026[
    ["Claim_ID","Customer_ID","Vehicle_ID","Claim_Amount","Claim_Date","Claim_Type"]
]

claims_df = pd.concat([claims_2025,claims_2026])

claims_df.to_csv("../data/claims_data.csv",index=False)

print("Claims dataset created successfully")