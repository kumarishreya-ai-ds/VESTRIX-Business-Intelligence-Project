
import sqlite3
import pandas as pd
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.worksheet.table import Table, TableStyleInfo

print("VESTRIX EXCEL REPORT GENERATION STARTED")

# 1. Connect to database
connection = sqlite3.connect(
    "data/processed/vestrix.db"
)

# 2. Fetch data
customers = pd.read_sql_query(
    "SELECT * FROM customers", connection
)

payments = pd.read_sql_query(
    "SELECT * FROM payments", connection
)

connection.close()

# 3. Prepare business analysis
total_customers = len(customers)
kyc_completed = (
    customers["kyc_status"] == "Completed"
).sum()

invested = (
    customers["investment_status"] == "Invested"
).sum()

total_payments = len(payments)
successful = (
    payments["payment_status"] == "Success"
).sum()

failed = (
    payments["payment_status"] == "Failed"
).sum()

pending = (
    payments["payment_status"] == "Pending"
).sum()

success_rate = successful / total_payments * 100
failure_rate = failed / total_payments * 100
kyc_rate = kyc_completed / total_customers * 100
investment_rate = invested / total_customers * 100

# 4. Prepare summary
summary = pd.DataFrame({
    "Business KPI": [
        "Total Customers",
        "KYC Completed",
        "KYC Completion Rate (%)",
        "Invested Customers",
        "Investment Rate (%)",
        "Total Payment Records",
        "Successful Payments",
        "Failed Payments",
        "Pending Payments",
        "Payment Success Rate (%)",
        "Payment Failure Rate (%)"
    ],
    "Value": [
        total_customers,
        int(kyc_completed),
        round(kyc_rate, 2),
        int(invested),
        round(investment_rate, 2),
        total_payments,
        int(successful),
        int(failed),
        int(pending),
        round(success_rate, 2),
        round(failure_rate, 2)
    ]
})

# 5. City analysis
city_analysis = (
    customers.groupby("city")
    .agg(total_customers=("customer_id", "count"))
    .reset_index()
    .sort_values("total_customers", ascending=False)
)

# 6. Payment analysis
payment_analysis = (
    payments.groupby("payment_method")
    .agg(
        total_payments=("payment_id", "count"),
        failed_payments=(
            "payment_status",
            lambda x: (x == "Failed").sum()
        )
    )
    .reset_index()
)

payment_analysis["failure_rate_pct"] = (
    payment_analysis["failed_payments"]
    / payment_analysis["total_payments"] * 100
).round(2)

# 7. Export Excel workbook
output_path = Path("reports/vestrix_business_report.xlsx")
output_path.parent.mkdir(parents=True, exist_ok=True)

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    summary.to_excel(
        writer, sheet_name="Executive Summary", index=False
    )
    customers.to_excel(
        writer, sheet_name="Customers", index=False
    )
    payments.to_excel(
        writer, sheet_name="Payments", index=False
    )
    city_analysis.to_excel(
        writer, sheet_name="City Analysis", index=False
    )
    payment_analysis.to_excel(
        writer, sheet_name="Payment Analysis", index=False
    )

# 8. Professional formatting
workbook = load_workbook(output_path)

for worksheet in workbook.worksheets:
    worksheet.freeze_panes = "A2"
    worksheet.sheet_view.showGridLines = False

    for cell in worksheet[1]:
        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )
        cell.fill = PatternFill(
            "solid",
            fgColor="17365D"
        )
        cell.alignment = Alignment(
            horizontal="center"
        )

    for column in worksheet.columns:
        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )
        worksheet.column_dimensions[
            column[0].column_letter
        ].width = min(max_length + 4, 35)

# 9. Add Excel tables
for sheet_name, table_name in [
    ("Customers", "CustomerTable"),
    ("Payments", "PaymentTable"),
    ("City Analysis", "CityTable"),
    ("Payment Analysis", "PaymentTableAnalysis")
]:
    ws = workbook[sheet_name]

    table = Table(
        displayName=table_name,
        ref=ws.dimensions
    )

    style = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )

    table.tableStyleInfo = style
    ws.add_table(table)

# 10. Add charts to Executive Summary
ws = workbook["Executive Summary"]

chart = BarChart()
chart.title = "Customer Business KPIs"
chart.y_axis.title = "Number of Customers"
chart.x_axis.title = "KPI"

data = Reference(
    ws,
    min_col=2,
    min_row=2,
    max_row=3
)

categories = Reference(
    ws,
    min_col=1,
    min_row=2,
    max_row=3
)

chart.add_data(data, titles_from_data=False)
chart.set_categories(categories)
ws.add_chart(chart, "D2")

# Payment status chart
payment_chart = PieChart()
payment_chart.title = "Payment Status Distribution"

payment_data = [
    ("Status", "Count"),
    ("Success", int(successful)),
    ("Failed", int(failed)),
    ("Pending", int(pending))
]

chart_row = 16

for row in payment_data:
    ws.append(row)

payment_reference = Reference(
    ws,
    min_col=2,
    min_row=chart_row,
    max_row=chart_row + 3
)

payment_labels = Reference(
    ws,
    min_col=1,
    min_row=chart_row + 1,
    max_row=chart_row + 3
)

payment_chart.add_data(
    payment_reference,
    titles_from_data=True
)

payment_chart.set_categories(payment_labels)
ws.add_chart(payment_chart, "D18")

# 11. Save final workbook
workbook.save(output_path)

print("\nEXCEL REPORT CREATED SUCCESSFULLY!")
print("Customers:", total_customers)
print("Payment records:", total_payments)
print("Payment success rate:", round(success_rate, 2), "%")
print("Report location:", output_path)
print("\nVESTRIX EXCEL MODULE COMPLETED!")
