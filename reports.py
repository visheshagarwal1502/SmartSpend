
import csv
import os
from storage import read_expenses


def export_monthly_report():
    month = input("Enter month (YYYY-MM): ").strip()

    expenses = read_expenses()

    monthly_expenses = [
        item for item in expenses
        if item["date"].startswith(month)
    ]

    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    os.makedirs("output", exist_ok=True)

    filename = "output/report_" + month + ".csv"

    with open(filename, "w", newline="") as file:
        fields = [
            "id", "date", "description",
            "category", "amount"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(monthly_expenses)

    print("Report exported successfully!")
    print("File location:", filename)
