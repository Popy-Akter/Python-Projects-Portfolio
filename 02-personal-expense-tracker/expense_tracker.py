import json
from datetime import date
from pathlib import Path

EXPENSES_FILE = Path(__file__).with_name("expenses.json")


def load_expenses():
    """Load saved expenses, or return an empty list."""
    if not EXPENSES_FILE.exists():
        return []

    try:
        with EXPENSES_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read expenses.json. Starting with an empty record.")
        return []


def save_expenses(expenses):
    """Save expenses to a JSON file."""
    with EXPENSES_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    description = input("Description: ").strip()
    category = input("Category (Food/Transport/Bills/Other): ").strip()

    if not description or not category:
        print("Description and category are required.")
        return

    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number for the amount.")
        return

    expense = {
        "description": description,
        "category": category,
        "amount": round(amount, 2),
        "date": date.today().isoformat()
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense saved successfully!")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- EXPENSE HISTORY ---")
    for number, item in enumerate(expenses, start=1):
        print(
            f"{number}. {item['date']} | {item['category']} | "
            f"{item['description']} | {item['amount']:.2f}"
        )


def show_total(expenses):
    total = sum(item["amount"] for item in expenses)
    print(f"\nTotal expenses: {total:.2f}")


def show_category_totals(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + item["amount"]

    print("\n--- TOTAL BY CATEGORY ---")
    for category, amount in sorted(totals.items()):
        print(f"{category}: {amount:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n====== PERSONAL EXPENSE TRACKER ======")
        print("1. Add expense")
        print("2. View expense history")
        print("3. Show total expenses")
        print("4. Show totals by category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            show_category_totals(expenses)
        elif choice == "5":
            print("Your expense records are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1-5.")


if __name__ == "__main__":
    main()
