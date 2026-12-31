import pandas as pd
import numpy as np

np.random.seed(42)

# VESTRIX customer dataset
n = 1000

customers = pd.DataFrame({
    "customer_id": range(1001, 1001 + n),

    "age": np.random.randint(18, 60, n),

    "city": np.random.choice(
        ["Delhi", "Mumbai", "Pune", "Bangalore", "Patna"],
        n
    ),

    "registration_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2025-12-01"),
            n
        )
    ),

    "kyc_status": np.random.choice(
        ["Completed", "Pending", "Rejected"],
        n,
        p=[0.70, 0.20, 0.10]
    ),

    "investment_status": np.random.choice(
        ["Invested", "Not Invested"],
        n,
        p=[0.60, 0.40]
    ),

    "payment_status": np.random.choice(
        ["Success", "Failed", "Pending"],
        n,
        p=[0.85, 0.10, 0.05]
    ),

    "investment_amount": np.random.randint(500, 50001, n)
})

# Save dataset
customers.to_csv(
    "data/raw/customers.csv",
    index=False
)

print("VESTRIX dataset created successfully!")
print("Total customers:", len(customers))

print("\nCustomer preview:")
print(customers.head())

print("\nKYC summary:")
print(customers["kyc_status"].value_counts())

print("\nPayment summary:")
print(customers["payment_status"].value_counts())