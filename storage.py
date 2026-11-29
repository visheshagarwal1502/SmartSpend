
import csv
import os

DATA_FOLDER = "data"

EXPENSE_FILE = os.path.join(DATA_FOLDER, "expenses.csv")
BUDGET_FILE = os.path.join(DATA_FOLDER, "budgets.csv")


def ensure_files():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "id", "date", "description",
                "category", "amount"
            ])

    if not os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["month", "amount"])


def read_expenses():
    ensure_files()

    with open(EXPENSE_FILE, "r", newline="") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses):
    ensure_files()

    with open(EXPENSE_FILE, "w", newline="") as file:
        fields = ["id", "date", "description", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(expenses)


def read_budgets():
    ensure_files()

    with open(BUDGET_FILE, "r", newline="") as file:
        return list(csv.DictReader(file))


def save_budgets(budgets):
    ensure_files()

    with open(BUDGET_FILE, "w", newline="") as file:
        fields = ["month", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(budgets)
