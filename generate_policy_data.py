import pandas as pd
import numpy as np

np.random.seed(42)

TOTAL_CUSTOMERS = 1000000
VEHICLE_VALUE = 100000

dates = pd.date_range("2024-01-01", "2024-12-31")

purchase_dates = np.random.choice(dates, TOTAL_CUSTOMERS)

tenures = np.random.choice(
    [1,2,3,4],
    size=TOTAL_CUSTOMERS,
    p=[0.2,0.3,0.4,0.1]
)

premium = tenures * 100

policy_start = pd.to_datetime(purchase_dates) + pd.Timedelta(days=365)

policy_end = policy_start + pd.to_timedelta(tenures*365, unit='D')

policy_df = pd.DataFrame({
    "Customer_ID": range(1, TOTAL_CUSTOMERS + 1),
    "Vehicle_ID": range(1000000, 1000000 + TOTAL_CUSTOMERS),
    "Vehicle_Value": VEHICLE_VALUE,
    "Premium": premium,
    "Policy_Purchase_Date": purchase_dates,
    "Policy_Start_Date": policy_start,
    "Policy_End_Date": policy_end,
    "Policy_Tenure": tenures
})

policy_df.to_csv("../data/policy_sales_data.csv", index=False)

print("Policy dataset created successfully")