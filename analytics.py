
from storage import read_expenses


def show_category_analysis():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available for analysis.")
        return

    month = input("Enter month (YYYY-MM): ").strip()

    category_totals = {}

    for item in expenses:
        if item["date"].startswith(month):
            category = item["category"]
            amount = float(item["amount"])

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

    if not category_totals:
        print("No expenses found for this month.")
        return

    print("\nCATEGORY-WISE SPENDING")
    print("-" * 35)

    total = 0

    for category, amount in category_totals.items():
        print(category, ": ₹", round(amount, 2))
        total += amount

    highest_category = max(
        category_totals,
        key=category_totals.get
    )

    print("-" * 35)
    print("Total spending: ₹", round(total, 2))
    print("Highest spending category:", highest_category)
