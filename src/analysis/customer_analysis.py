
import pandas as pd

# Load VESTRIX customer data
df = pd.read_csv("data/raw/customers.csv")

print("===== VESTRIX CUSTOMER ANALYSIS =====")

# 1. Total customers
print("\nTotal Customers:", len(df))

# 2. KYC analysis
print("\nKYC Status:")
print(df["kyc_status"].value_counts())

# 3. Payment analysis
print("\nPayment Status:")
print(df["payment_status"].value_counts())

# 4. Payment success rate
success = (df["payment_status"] == "Success").sum()
total = len(df)

success_rate = (success / total) * 100

print("\nPayment Success Rate:", round(success_rate, 2), "%")

# 5. Average investment amount
print(
    "\nAverage Investment Amount:",
    round(df["investment_amount"].mean(), 2)
)

print("\n===== ANALYSIS COMPLETED =====")
