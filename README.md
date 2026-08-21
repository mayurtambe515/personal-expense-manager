# Personal Expense Manager

A menu-driven, command-line personal finance tracker built in Python.
It manages income and expense records with category tracking, filtering,
searching, sorting, summary reports, and persistent JSON storage.

Submitted for: **Learn Depth Academy — Machine Learning Internship, Track 1,
Level-4 Python Project Challenge (Project #2 — Personal Expense Manager)**

---

## Problem Statement

Individuals need a simple, reliable way to record and track their daily
income and expenses, categorize spending, and generate summary reports —
without relying on paid software. This project builds a fully offline,
zero-cost console application that manages such records with proper
validation, persistence, and reporting.

## Objective

To build a functional, well-structured Python application that:
- Records expense and income transactions with category, description,
  date, and amount
- Validates all user input and handles errors gracefully
- Supports full CRUD (Create, Read, Update, Delete) operations
- Allows filtering, searching, and sorting of records
- Generates category-wise and month-wise summary reports
- Persists all data to disk (JSON) between runs

## Features

- **Add** income/expense records with full validation
- **View** all records in a formatted ledger
- **Update** any field of an existing record (partial updates supported)
- **Delete** records by ID
- **Filter** by category, by type (Expense/Income), or by date range
- **Search** records by keyword in the description
- **Sort** records by date, amount, or category (ascending/descending)
- **Category-wise** total spending report
- **Month-wise** net (income − expense) report
- **Overall balance** summary (total income, total expense, net balance)
- Data is **persisted to JSON** and reloaded automatically on next run
- Corrupt/missing data files are handled gracefully (won't crash the app)
- Custom exception hierarchy for clear, specific error messages

## Technologies Used

- **Python 3** (standard library only — zero-cost, no external dependencies)
- `json` — data persistence
- `datetime` — date validation
- `unittest` — automated testing
- `collections.defaultdict` — summary aggregation

## Project Structure

```
expense_manager/
├── main.py                          # CLI entry point (menu-driven interface)
├── expense_manager/
│   ├── __init__.py                  # Package exports
│   ├── models.py                    # Expense data model + validation
│   ├── manager.py                   # ExpenseManager: CRUD, filter, sort, summary logic
│   ├── storage.py                   # JSONStorage: file read/write persistence
│   └── exceptions.py                # Custom exception classes
├── data/
│   └── expenses.json                # Persisted data (auto-created on first run)
├── tests/
│   └── test_expense_manager.py      # 13 automated unit tests
├── screenshots/
│   └── demo_session_output.txt      # Sample run transcript (demo evidence)
├── README.md
└── PROJECT_REPORT.md
```

## Installation / Setup Instructions

1. Ensure **Python 3.8+** is installed (`python3 --version`).
2. No external packages are required — the project uses only the
   Python standard library.
3. Download/copy the `expense_manager/` project folder to your machine.

## How to Run the Project

From the project root directory:

```bash
python3 main.py
```

You will see a numbered menu. Enter the number corresponding to the
action you want (e.g. `1` to add a record, `12` for balance summary,
`0` to exit). Data is automatically saved to `data/expenses.json`
after every add/update/delete operation, so your records persist
across runs.

### Example session

```
Choose an option: 1
Date (YYYY-MM-DD): 2026-08-01
Category: Food
Description: Lunch at cafe
Amount: 180
Type (Expense/Income): Expense
Added successfully: [1] 2026-08-01 | Food | Lunch at cafe | -180.00 (Expense)
```

## Testing Details

Automated tests are written with Python's built-in `unittest` framework.

Run all tests from the project root:

```bash
python3 -m unittest discover -s tests -v
```

**13 test cases** are included, covering:
- Normal valid input (adding a record)
- Invalid amount (negative, zero, non-numeric)
- Invalid/malformed date format
- Invalid transaction type
- Missing/blank required fields (category, description)
- Operations on non-existent record IDs (update/delete)
- Duplicate-looking entries receiving unique IDs
- Partial record updates
- Record deletion
- Category filtering (case-insensitive)
- Balance calculation correctness
- Data persistence across application restarts

All 13 tests pass (`OK`, 0 failures, 0 errors).

A sample interactive session transcript is included at
`screenshots/demo_session_output.txt`, showing add, view, filter,
summary, update, and delete operations run end-to-end against a real
menu session.

## Limitations

- Command-line interface only (no GUI/web interface)
- Single-user, local-only (no multi-user accounts or authentication)
- No currency conversion — all amounts assumed to be in one currency
- Date input must be typed in `YYYY-MM-DD` format
- No undo function for deletions (deleted records are not recoverable
  after saving)

## Future Improvements

- Add a GUI (Tkinter) or web front-end (Flask)
- Export reports to CSV/PDF
- Add recurring transaction support (e.g. monthly subscriptions)
- Add budget limits with alerts when a category exceeds a threshold
- Multi-user support with login
- Data visualization (charts for spending trends) using matplotlib

---
*Built as part of the Learn Depth Academy Track 1 Python Project Challenge.*
