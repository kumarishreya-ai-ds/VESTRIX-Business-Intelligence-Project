
import sqlite3
import pandas as pd

connection = sqlite3.connect(
    "data/processed/vestrix.db"
)

# Fetch customer funnel counts
query = """
SELECT
    COUNT(*) AS registered_customers,

    SUM(
        CASE WHEN kyc_status = 'Completed'
        THEN 1 ELSE 0 END
    ) AS kyc_completed,

    SUM(
        CASE WHEN kyc_status = 'Pending'
        THEN 1 ELSE 0 END
    ) AS kyc_pending,

    SUM(
        CASE WHEN kyc_status = 'Rejected'
        THEN 1 ELSE 0 END
    ) AS kyc_rejected,

    SUM(
        CASE WHEN investment_status = 'Invested'
        THEN 1 ELSE 0 END
    ) AS invested_customers

FROM customers;
"""

result = pd.read_sql_query(query, connection)

total = result.loc[0, "registered_customers"]
kyc = result.loc[0, "kyc_completed"]
invested = result.loc[0, "invested_customers"]

kyc_rate = (kyc / total) * 100
investment_rate = (invested / total) * 100

print("=" * 45)
print(" VESTRIX CUSTOMER CONVERSION ANALYSIS")
print("=" * 45)

print("\nCUSTOMER SUMMARY")
print(result.to_string(index=False))

print("\nCONVERSION METRICS")

print("KYC Completion Rate:",
      round(kyc_rate, 2), "%")

print("Investment Rate:",
      round(investment_rate, 2), "%")

print("\nBUSINESS OBSERVATIONS")

print("Total registrations:", total)
print("KYC completed:", kyc)
print("Invested customers:", invested)

print("\nANALYSIS COMPLETED!")

connection.close()
