
import sqlite3
import pandas as pd

# Connect to VESTRIX database
connection = sqlite3.connect(
    "data/processed/vestrix.db"
)

print("=" * 50)
print("       VESTRIX BUSINESS INTELLIGENCE")
print("=" * 50)

# QUERY 1: KYC performance
kyc_query = """
SELECT
    kyc_status,
    COUNT(*) AS total_customers
FROM customers
GROUP BY kyc_status
ORDER BY total_customers DESC;
"""

# QUERY 2: City-wise customer distribution
city_query = """
SELECT
    city,
    COUNT(*) AS total_customers
FROM customers
GROUP BY city
ORDER BY total_customers DESC;
"""

# QUERY 3: Payment method performance
payment_query = """
SELECT
    payment_method,
    COUNT(*) AS total_payments,
    SUM(CASE WHEN payment_status = 'Failed'
        THEN 1 ELSE 0 END) AS failed_payments
FROM payments
GROUP BY payment_method
ORDER BY failed_payments DESC;
"""

# QUERY 4: Payment failure reasons
failure_query = """
SELECT
    failure_reason,
    COUNT(*) AS total_failures
FROM payments
WHERE payment_status = 'Failed'
GROUP BY failure_reason
ORDER BY total_failures DESC;
"""

# QUERY 5: Investment conversion
investment_query = """
SELECT
    investment_status,
    COUNT(*) AS total_customers
FROM customers
GROUP BY investment_status;
"""

# Run all queries
queries = [
    ("KYC PERFORMANCE", kyc_query),
    ("CITY-WISE CUSTOMERS", city_query),
    ("PAYMENT METHOD PERFORMANCE", payment_query),
    ("PAYMENT FAILURE REASONS", failure_query),
    ("INVESTMENT CONVERSION", investment_query)
]

for title, query in queries:
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))

connection.close()

print("\nVESTRIX SQL ANALYSIS COMPLETED!")
