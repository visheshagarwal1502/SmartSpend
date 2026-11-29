
from storage import read_budgets, save_budgets, read_expenses


def set_monthly_budget():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        from datetime import datetime
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    try:
        amount = float(input("Enter monthly budget (₹): "))

        if amount <= 0:
            print("Budget must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    budgets = read_budgets()
    found = False

    for item in budgets:
        if item["month"] == month:
            item["amount"] = str(amount)
            found = True
            break

    if not found:
        budgets.append({
            "month": month,
            "amount": str(amount)
        })

    save_budgets(budgets)
    print("Monthly budget saved successfully!")


def show_budget_status(month):
    budgets = read_budgets()
    expenses = read_expenses()

    budget = 0

    for item in budgets:
        if item["month"] == month:
            budget = float(item["amount"])
            break

    spent = 0

    for item in expenses:
        if item["date"].startswith(month):
            spent += float(item["amount"])

    print("\nMONTHLY BUDGET")
    print("Budget: ₹", budget)
    print("Total spent: ₹", round(spent, 2))
    print("Remaining: ₹", round(budget - spent, 2))

    if budget == 0:
        print("Set a budget to track your spending.")
