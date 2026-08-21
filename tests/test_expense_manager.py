"""
Automated test cases for the Personal Expense Manager.

Run with:  python -m unittest discover -s tests -v
(run from the project root)

Each test uses a fresh temporary JSON file so tests never interfere
with each other or with your real data/expenses.json.
"""

import os
import sys
import unittest
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from expense_manager import ExpenseManager, JSONStorage
from expense_manager.exceptions import (
    InvalidAmountError,
    InvalidDateError,
    InvalidTypeError,
    RecordNotFoundError,
    EmptyFieldError,
)


class TestExpenseManager(unittest.TestCase):

    def setUp(self):
        # Fresh temp file per test = full isolation, no leftover data.
        self.tmp_file = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
        self.tmp_file.close()
        os.remove(self.tmp_file.name)  # start with no file at all
        self.manager = ExpenseManager(storage=JSONStorage(self.tmp_file.name))

    def tearDown(self):
        if os.path.exists(self.tmp_file.name):
            os.remove(self.tmp_file.name)
        temp_artifact = self.tmp_file.name + ".tmp"
        if os.path.exists(temp_artifact):
            os.remove(temp_artifact)

    # 1. NORMAL CASE: adding a valid expense should succeed and persist
    def test_add_valid_expense(self):
        record = self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        self.assertEqual(record.id, 1)
        self.assertEqual(record.amount, 180.0)
        self.assertEqual(len(self.manager.list_all()), 1)

    # 2. INVALID INPUT: negative / zero amount must be rejected
    def test_negative_amount_rejected(self):
        with self.assertRaises(InvalidAmountError):
            self.manager.add_expense("2026-08-01", "Food", "Lunch", -50, "Expense")
        with self.assertRaises(InvalidAmountError):
            self.manager.add_expense("2026-08-01", "Food", "Lunch", 0, "Expense")

    # 3. INVALID INPUT: non-numeric amount must be rejected
    def test_non_numeric_amount_rejected(self):
        with self.assertRaises(InvalidAmountError):
            self.manager.add_expense("2026-08-01", "Food", "Lunch", "abc", "Expense")

    # 4. BOUNDARY / FORMAT CASE: malformed date must be rejected
    def test_invalid_date_format_rejected(self):
        with self.assertRaises(InvalidDateError):
            self.manager.add_expense("01-08-2026", "Food", "Lunch", 100, "Expense")
        with self.assertRaises(InvalidDateError):
            self.manager.add_expense("", "Food", "Lunch", 100, "Expense")

    # 5. INVALID INPUT: type must be exactly 'Expense' or 'Income'
    def test_invalid_type_rejected(self):
        with self.assertRaises(InvalidTypeError):
            self.manager.add_expense("2026-08-01", "Food", "Lunch", 100, "Debit")

    # 6. MISSING DATA: blank category/description must be rejected
    def test_missing_required_fields_rejected(self):
        with self.assertRaises(EmptyFieldError):
            self.manager.add_expense("2026-08-01", "", "Lunch", 100, "Expense")
        with self.assertRaises(EmptyFieldError):
            self.manager.add_expense("2026-08-01", "Food", "   ", 100, "Expense")

    # 7. NOT-FOUND CASE: updating/deleting a non-existent ID must raise a clear error
    def test_record_not_found(self):
        with self.assertRaises(RecordNotFoundError):
            self.manager.update_expense(999, category="Travel")
        with self.assertRaises(RecordNotFoundError):
            self.manager.delete_expense(999)

    # 8. DUPLICATE-LIKE CASE: two records with identical fields are both
    #    stored as distinct entries (each gets its own unique ID) —
    #    duplication of transactions is valid (e.g. two identical lunches
    #    on different receipts), but IDs must never collide.
    def test_duplicate_entries_get_unique_ids(self):
        r1 = self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        r2 = self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        self.assertNotEqual(r1.id, r2.id)
        self.assertEqual(len(self.manager.list_all()), 2)

    # 9. UPDATE CASE: partial update should only change specified fields
    def test_update_partial_fields(self):
        r = self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        updated = self.manager.update_expense(r.id, amount=250)
        self.assertEqual(updated.amount, 250.0)
        self.assertEqual(updated.category, "Food")  # unchanged

    # 10. DELETE CASE: deleted record must no longer be retrievable
    def test_delete_removes_record(self):
        r = self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        self.manager.delete_expense(r.id)
        with self.assertRaises(RecordNotFoundError):
            self.manager.get_by_id(r.id)

    # 11. FILTER CASE: category filter is case-insensitive and exact-match
    def test_filter_by_category(self):
        self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        self.manager.add_expense("2026-08-02", "food", "Dinner", 220, "Expense")
        self.manager.add_expense("2026-08-03", "Travel", "Bus", 40, "Expense")
        results = self.manager.filter_by_category("Food")
        self.assertEqual(len(results), 2)

    # 12. SUMMARY CASE: balance correctly nets income against expense
    def test_balance_calculation(self):
        self.manager.add_expense("2026-08-01", "Salary", "August Salary", 40000, "Income")
        self.manager.add_expense("2026-08-02", "Food", "Groceries", 3000, "Expense")
        self.assertEqual(self.manager.balance(), 37000.0)

    # 13. PERSISTENCE CASE: data survives reopening the manager (simulates app restart)
    def test_persistence_across_sessions(self):
        self.manager.add_expense("2026-08-01", "Food", "Lunch", 180, "Expense")
        reopened = ExpenseManager(storage=JSONStorage(self.tmp_file.name))
        self.assertEqual(len(reopened.list_all()), 1)
        self.assertEqual(reopened.list_all()[0].description, "Lunch")


if __name__ == "__main__":
    unittest.main()
