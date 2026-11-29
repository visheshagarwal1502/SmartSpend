
from datetime import date

from expense import (
    add_expense, view_expenses, search_expenses,
    update_expense, delete_expense
)
from budget import set_monthly_budget, show_budget_status
from analytics import show_category_analysis
from reports import export_monthly_report


def show_dashboard():
    today = date.today()
    month = today.strftime("%Y-%m")

    print("\n" + "=" * 45)
    print("       STUDENT EXPENSE TRACKER")
    print("=" * 45)
    print("Date:", today.strftime("%d-%m-%Y"))
    print("Month:", today.strftime("%B %Y"))

    show_budget_status(month)

    print("=" * 45)


def show_menu():
    print("\nMAIN MENU")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. Search / filter expenses")
    print("4. Update an expense")
    print("5. Delete an expense")
    print("6. Set monthly budget")
    print("7. Category-wise spending analysis")
    print("8. Export monthly report to CSV")
    print("0. Exit")


def main():
    print("\nWelcome to Student Expense Tracker!")

    while True:
        show_dashboard()
        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expenses()

        elif choice == "4":
            update_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            set_monthly_budget()

        elif choice == "7":
            show_category_analysis()

        elif choice == "8":
            export_monthly_report()

        elif choice == "0":
            print("\nYour records are saved.")
            print("Thank you for using Student Expense Tracker!")
            break

        else:
            print("Invalid choice. Please enter 0 to 8.")


if __name__ == "__main__":
    main()
