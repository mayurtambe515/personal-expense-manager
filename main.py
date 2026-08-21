"""
Personal Expense Manager — CLI entry point.

Run with:  python main.py
"""

from expense_manager import ExpenseManager
from expense_manager.exceptions import ExpenseManagerError

MENU = """
==================== PERSONAL EXPENSE MANAGER ====================
 1. Add Expense/Income
 2. View All Records
 3. Update a Record
 4. Delete a Record
 5. Filter by Category
 6. Filter by Type (Expense/Income)
 7. Filter by Date Range
 8. Search by Description Keyword
 9. Sort Records
10. Summary: Category-wise Totals
11. Summary: Month-wise Net
12. Summary: Overall Balance
 0. Exit
====================================================================
"""


def prompt(msg):
    return input(msg).strip()


def print_records(records):
    if not records:
        print("No records found.")
        return
    for r in records:
        print(r)
    print(f"({len(records)} record(s))")


def add_record(manager):
    print("\n-- Add Record --")
    date = prompt("Date (YYYY-MM-DD): ")
    category = prompt("Category: ")
    description = prompt("Description: ")
    amount = prompt("Amount: ")
    record_type = prompt("Type (Expense/Income): ")
    try:
        record = manager.add_expense(date, category, description, amount, record_type)
        print(f"Added successfully: {record}")
    except ExpenseManagerError as e:
        print(f"Error: {e}")


def update_record(manager):
    print("\n-- Update Record --")
    try:
        record_id = int(prompt("Record ID to update: "))
    except ValueError:
        print("Error: ID must be a number.")
        return
    print("Leave a field blank to keep its current value.")
    fields = {}
    for key, label in [("date", "Date (YYYY-MM-DD)"), ("category", "Category"),
                        ("description", "Description"), ("amount", "Amount"),
                        ("type", "Type (Expense/Income)")]:
        val = prompt(f"New {label}: ")
        if val:
            fields[key] = val
    try:
        record = manager.update_expense(record_id, **fields)
        print(f"Updated: {record}")
    except ExpenseManagerError as e:
        print(f"Error: {e}")


def delete_record(manager):
    print("\n-- Delete Record --")
    try:
        record_id = int(prompt("Record ID to delete: "))
        record = manager.delete_expense(record_id)
        print(f"Deleted: {record}")
    except ValueError:
        print("Error: ID must be a number.")
    except ExpenseManagerError as e:
        print(f"Error: {e}")


def filter_category(manager):
    category = prompt("\nCategory to filter by: ")
    print_records(manager.filter_by_category(category))


def filter_type(manager):
    record_type = prompt("\nType (Expense/Income): ")
    print_records(manager.filter_by_type(record_type))


def filter_date_range(manager):
    start = prompt("\nStart date (YYYY-MM-DD): ")
    end = prompt("End date (YYYY-MM-DD): ")
    try:
        print_records(manager.filter_by_date_range(start, end))
    except ValueError:
        print("Error: dates must be in YYYY-MM-DD format.")


def search_keyword(manager):
    keyword = prompt("\nKeyword to search in descriptions: ")
    print_records(manager.search_description(keyword))


def sort_records(manager):
    key = prompt("\nSort by (date/amount/category): ") or "date"
    order = prompt("Order (asc/desc): ").lower()
    reverse = order == "desc"
    print_records(manager.sort_by(manager.list_all(), key=key, reverse=reverse))


def summary_category(manager):
    print("\n-- Category-wise Expense Totals --")
    totals = manager.summary_by_category()
    if not totals:
        print("No expense records yet.")
    for cat, amt in totals.items():
        print(f"{cat:<20} : {amt:.2f}")


def summary_month(manager):
    print("\n-- Month-wise Net (Income - Expense) --")
    totals = manager.summary_by_month()
    if not totals:
        print("No records yet.")
    for month, net in totals.items():
        print(f"{month} : {net:.2f}")


def summary_balance(manager):
    print(f"\nTotal Income   : {manager.total_by_type('Income'):.2f}")
    print(f"Total Expense  : {manager.total_by_type('Expense'):.2f}")
    print(f"Net Balance    : {manager.balance():.2f}")


def main():
    manager = ExpenseManager()
    actions = {
        "1": add_record,
        "2": lambda m: print_records(m.list_all()),
        "3": update_record,
        "4": delete_record,
        "5": filter_category,
        "6": filter_type,
        "7": filter_date_range,
        "8": search_keyword,
        "9": sort_records,
        "10": summary_category,
        "11": summary_month,
        "12": summary_balance,
    }
    print("Welcome to Personal Expense Manager!")
    while True:
        print(MENU)
        choice = prompt("Choose an option: ")
        if choice == "0":
            print("Goodbye! Your data has been saved.")
            break
        action = actions.get(choice)
        if action:
            try:
                action(manager)
            except Exception as e:
                # Catch-all safety net so an unexpected error never crashes the app
                print(f"Unexpected error: {e}")
        else:
            print("Invalid option. Please choose a number from the menu.")


if __name__ == "__main__":
    main()
