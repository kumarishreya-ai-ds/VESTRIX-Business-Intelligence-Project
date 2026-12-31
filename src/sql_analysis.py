
import sqlite3
import pandas as pd

connection = sqlite3.connect(
    "data/processed/vestrix.db"
)

# Query 1: Total customers
query1 = """
SELECT COUNT(*) AS total_customers
FROM customers;
"""

# Query 2: Payment status summary
query2 = """
SELECT
    payment_status,
    COUNT(*) AS total_payments
FROM payments
GROUP BY payment_status;
"""

# Query 3: Payment method analysis
query3 = """
SELECT
    payment_method,
    COUNT(*) AS total_payments
FROM payments
GROUP BY payment_method;
"""

print("TOTAL CUSTOMERS")
print(pd.read_sql_query(query1, connection))

print("\nPAYMENT STATUS ANALYSIS")
print(pd.read_sql_query(query2, connection))

print("\nPAYMENT METHOD ANALYSIS")
print(pd.read_sql_query(query3, connection))

connection.close()
