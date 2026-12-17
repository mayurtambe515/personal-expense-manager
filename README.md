# 💰 Personal Expense Manager

A Python-based command-line application to manage personal income and expenses with category tracking, filtering, searching, sorting, and automated summary reports.

Built as part of the **Learn Depth Academy – Machine Learning Internship, Track 1, Level-4 Python Project Challenge (Project #2).**

---

## 🚀 Project Overview

Managing daily income and expenses is important for personal financial planning. This project provides a simple, free, and offline solution to record transactions, organize spending, and generate financial summaries.

The application uses Python and JSON storage to maintain transaction records between application sessions.

## ✨ Key Features

- **Create:** Add income and expense transactions.
- **Read:** View all transaction records in a formatted ledger.
- **Update:** Edit existing transaction details with partial updates.
- **Delete:** Remove transactions using unique IDs.
- **Filter:** Filter records by category, transaction type, and date range.
- **Search:** Find transactions using description keywords.
- **Sort:** Sort records by date, amount, or category.
- **Reports:** Generate category-wise and month-wise summaries.
- **Balance Summary:** Calculate total income, expenses, and net balance.
- **JSON Persistence:** Automatically save and reload transaction data.
- **Error Handling:** Handle invalid inputs and corrupted or missing data files.
- **Custom Exceptions:** Provide specific error messages for different errors.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| JSON | Data storage and persistence |
| datetime | Date validation and handling |
| unittest | Automated testing |
| collections.defaultdict | Summary aggregation |

**Dependencies:** Python standard library only. No external packages required.

## 📂 Project Structure

```text
expense_manager/
├── main.py
├── expense_manager/
│   ├── __init__.py
│   ├── models.py
│   ├── manager.py
│   ├── storage.py
│   └── exceptions.py
├── data/
│   └── expenses.json
├── tests/
│   └── test_expense_manager.py
├── screenshots/
│   └── demo_session_output.txt
├── README.md
└── PROJECT_REPORT.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mayurtambe515/personal-expense-manager.git
```

### 2. Open the project directory

```bash
cd personal-expense-manager
```

### 3. Check Python installation

```bash
python --version
```

Python 3.8 or above is required.

### 4. Run the application

```bash
python main.py
```

No additional package installation is required.

## ▶️ How to Use

After running the application, a numbered menu appears.

Choose the required operation by entering its menu number.

Example transaction:

```text
Choose an option: 1

Date (YYYY-MM-DD): 2026-08-01
Category: Food
Description: Lunch at cafe
Amount: 180
Type (Expense/Income): Expense

Added successfully:
[1] 2026-08-01 | Food | Lunch at cafe | -180.00 (Expense)
```

Transaction data is automatically saved to `data/expenses.json` after add, update, and delete operations.

## 🧪 Testing

The project includes **13 automated unit tests** using Python's built-in `unittest` framework.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## 📸 Project Screenshots

### Application Balance Summary

![Balance Summary](screenshots/balance-summary.png)

### Automated Unit Test Results

![Unit Test Results](screenshots/unit-tests.png)

### Sample Application Session

See the complete demo transcript: [demo_session_output.txt](screenshots/demo_session_output.txt)


### Test Coverage

- Valid transaction creation
- Invalid amounts and date formats
- Invalid transaction types
- Missing or blank required fields
- Update and delete operations
- Unique transaction IDs
- Partial record updates
- Category filtering
- Balance calculation
- Data persistence across application restarts

**Test Result:** All 13 tests pass (`0 failures, 0 errors`).

A sample application session is available at:

`screenshots/demo_session_output.txt`

## ⚠️ Current Limitations

- Command-line interface only.
- Single-user and local data storage.
- No user authentication.
- No currency conversion.
- No undo functionality for deleted records.

## 🔮 Future Improvements

- Develop a GUI using Tkinter or a web interface using Flask.
- Export financial reports to CSV and PDF.
- Add recurring transaction support.
- Introduce budget limits and spending alerts.
- Implement multi-user authentication.
- Add spending charts and visual analytics using Matplotlib.

## 🎯 Learning Outcomes

Through this project, I practiced:

- Python application development.
- Object-oriented programming and modular code organization.
- CRUD operations and data validation.
- JSON-based file handling.
- Exception handling.
- Automated unit testing.
- Basic financial data processing and reporting.

## 👨‍💻 Author

**Mayur Tambe**

Computer Engineering Student | Full Stack + AI Developer

- GitHub: [@mayurtambe515](https://github.com/mayurtambe515)

---

*Built as part of the Learn Depth Academy Track 1 Python Project Challenge.*

