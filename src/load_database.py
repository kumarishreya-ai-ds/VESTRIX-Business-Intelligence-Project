
import sqlite3
import pandas as pd
import numpy as np
from pathlib import Path

print("VESTRIX DATABASE SETUP STARTED")

# Load existing customer data
customers = pd.read_csv("data/raw/customers.csv")

# Create illustrative payment information
np.random.seed(42)

payment_methods = np.random.choice(
    ["UPI", "Debit Card", "Net Banking"],
    size=len(customers)
)

failure_reasons = []

for status in customers["payment_status"]:
    if status == "Failed":
        failure_reasons.append(
            np.random.choice([
                "Insufficient Balance",
                "Bank Server Error",
                "Payment Timeout"
            ])
        )
    else:
        failure_reasons.append(None)

payments = pd.DataFrame({
    "payment_id": range(1, len(customers) + 1),
    "customer_id": customers["customer_id"],
    "payment_status": customers["payment_status"],
    "payment_method": payment_methods,
    "payment_amount": customers["investment_amount"],
    "failure_reason": failure_reasons,
    "transaction_date": customers["registration_date"]
})

# Create database directory
Path("data/processed").mkdir(
    parents=True,
    exist_ok=True
)

# Connect to SQLite database
connection = sqlite3.connect(
    "data/processed/vestrix.db"
)

# Enable foreign key checking
connection.execute("PRAGMA foreign_keys = ON")

# Create database tables
schema = Path("sql/schema.sql").read_text(
    encoding="utf-8"
)

connection.executescript(schema)

# Load customer records
customers.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

# Load payment records
payments.to_sql(
    "payments",
    connection,
    if_exists="replace",
    index=False
)

# Verify database
customer_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM customers",
    connection
)

payment_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total FROM payments",
    connection
)

print("\nDATABASE CREATED SUCCESSFULLY!")

print("Customers:", customer_count.iloc[0, 0])
print("Payments:", payment_count.iloc[0, 0])

connection.close()

print("\nVESTRIX DATABASE READY!")
