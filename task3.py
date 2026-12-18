
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


def add_expense():
    print("\n===== ADD NEW EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()

    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")
            return

    category = input("Enter category (Food, Travel, Shopping, etc.): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    while True:
        try:
            amount = float(input("Enter expense amount (Rs.): "))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break
        except ValueError:
            print("Invalid amount! Enter a valid number.")

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, category.title(), description, amount])

    print("Expense added successfully!")


def view_expenses():
    print("\n===== ALL EXPENSES =====")

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0

    print("-" * 75)
    print(f"{'Date':<13} {'Category':<15} {'Description':<22} {'Amount (Rs.)':>12}")
    print("-" * 75)

    for expense in expenses:
        amount = float(expense["Amount"])
        total += amount

        print(
            f"{expense['Date']:<13} "
            f"{expense['Category']:<15} "
            f"{expense['Description']:<22} "
            f"{amount:>12.2f}"
        )

    print("-" * 75)
    print(f"Total Expenses: Rs. {total:.2f}")


def filter_expenses():
    print("\n===== FILTER EXPENSES =====")

    category = input("Enter category to search: ").strip().lower()

    if not category:
        print("Category cannot be empty.")
        return

    found = False
    total = 0

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            if expense["Category"].lower() == category:
                amount = float(expense["Amount"])
                total += amount
                found = True

                print(
                    expense["Date"],
                    "|", expense["Category"],
                    "|", expense["Description"],
                    "| Rs.", f"{amount:.2f}"
                )

    if found:
        print("Total for", category.title(), ": Rs.", f"{total:.2f}")
    else:
        print("No expenses found in this category.")


def category_summary():
    print("\n===== CATEGORY SUMMARY =====")

    summary = {}

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses available for summary.")
        return

    grand_total = sum(summary.values())

    for category, amount in sorted(summary.items()):
        percentage = (amount / grand_total) * 100
        print(f"{category}: Rs. {amount:.2f} ({percentage:.1f}%)")

    print("------------------------------")
    print(f"Total Expenses: Rs. {grand_total:.2f}")


def main():
    initialize_file()

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses by Category")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice! Please select between 1 and 5.")


main()
