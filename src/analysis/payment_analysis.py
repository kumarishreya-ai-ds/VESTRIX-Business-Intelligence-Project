
import pandas as pd

# Load customer dataset
df = pd.read_csv("data/raw/customers.csv")

print("====================================")
print(" VESTRIX PAYMENT INTELLIGENCE")
print("====================================")

# Total payment records
total = len(df)

# Payment status counts
payment_summary = df["payment_status"].value_counts()

success = payment_summary.get("Success", 0)
failed = payment_summary.get("Failed", 0)
pending = payment_summary.get("Pending", 0)

# Calculate percentages
success_rate = (success / total) * 100
failure_rate = (failed / total) * 100
pending_rate = (pending / total) * 100

print("\nTOTAL RECORDS:", total)

print("\nPAYMENT SUMMARY")
print("Successful:", success)
print("Failed:", failed)
print("Pending:", pending)

print("\nPAYMENT PERFORMANCE")
print("Success Rate:", round(success_rate, 2), "%")
print("Failure Rate:", round(failure_rate, 2), "%")
print("Pending Rate:", round(pending_rate, 2), "%")

# Business interpretation
print("\nBUSINESS INSIGHTS")

if failure_rate > 10:
    print("Alert: Payment failure rate is above 10%.")
else:
    print("Payment failure rate is within the 10% threshold.")

print("\nRECOMMENDATION")
print("Investigate failed payment reasons.")
print("Monitor pending transactions.")
print("Improve payment reliability.")

print("\nANALYSIS COMPLETED")
