
from datetime import datetime
from storage import read_expenses, save_expenses

CATEGORIES = [
    "Food", "Travel", "Education", "Shopping",
    "Bills", "Entertainment", "Health", "Other"
]


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount (₹): "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid number.")


def show_categories():
    print("\nAvailable Categories:")

    for i, category in enumerate(CATEGORIES, 1):
        print(i, ".", category)


def add_expense():
    expenses = read_expenses()

    print("\nADD NEW EXPENSE")

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    show_categories()

    try:
        choice = int(input("Select category number: "))

        if choice < 1 or choice > len(CATEGORIES):
            print("Invalid category.")
            return

    except ValueError:
        print("Enter a valid category number.")
        return

    category = CATEGORIES[choice - 1]
    amount = get_amount()

    expense_date = input(
        "Enter date (YYYY-MM-DD) or press Enter for today: "
    ).strip()

    if expense_date == "":
        expense_date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

    if expenses:
        new_id = max(int(item["id"]) for item in expenses) + 1
    else:
        new_id = 1

    new_expense = {
        "id": str(new_id),
        "date": expense_date,
        "description": description,
        "category": category,
        "amount": str(amount)
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses():
    expenses = read_expenses()

    print("\nALL EXPENSES")

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 75)
    print("ID | DATE | DESCRIPTION | CATEGORY | AMOUNT")
    print("-" * 75)

    for item in expenses:
        print(
            item["id"], "|",
            item["date"], "|",
            item["description"], "|",
            item["category"], "| ₹",
            item["amount"]
        )

    print("-" * 75)


def search_expenses():
    expenses = read_expenses()

    print("\nSEARCH EXPENSES")
    print("1. Search by category")
    print("2. Search by month")
    print("3. Search by description")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        search_value = input("Enter category: ").strip().lower()
        results = [
            item for item in expenses
            if item["category"].lower() == search_value
        ]

    elif choice == "2":
        search_value = input("Enter month (YYYY-MM): ").strip()
        results = [
            item for item in expenses
            if item["date"].startswith(search_value)
        ]

    elif choice == "3":
        search_value = input("Enter description: ").strip().lower()
        results = [
            item for item in expenses
            if search_value in item["description"].lower()
        ]

    else:
        print("Invalid choice.")
        return

    if results:
        for item in results:
            print(
                item["id"], "|", item["date"], "|",
                item["description"], "|",
                item["category"], "| ₹", item["amount"]
            )
    else:
        print("No matching expenses found.")


def update_expense():
    expenses = read_expenses()

    try:
        expense_id = input("Enter expense ID to update: ").strip()
    except ValueError:
        print("Invalid ID.")
        return

    for item in expenses:
        if item["id"] == expense_id:
            print("Current description:", item["description"])
            new_description = input(
                "Enter new description (Enter to keep same): "
            ).strip()

            if new_description:
                item["description"] = new_description

            print("Current amount:", item["amount"])
            new_amount = input(
                "Enter new amount (Enter to keep same): "
            ).strip()

            if new_amount:
                try:
                    amount = float(new_amount)

                    if amount <= 0:
                        print("Amount must be positive.")
                        return

                    item["amount"] = str(amount)

                except ValueError:
                    print("Invalid amount.")
                    return

            save_expenses(expenses)
            print("Expense updated successfully!")
            return

    print("Expense ID not found.")


def delete_expense():
    expenses = read_expenses()

    expense_id = input("Enter expense ID to delete: ").strip()

    updated_expenses = [
        item for item in expenses
        if item["id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found.")
    else:
        save_expenses(updated_expenses)
        print("Expense deleted successfully!")
