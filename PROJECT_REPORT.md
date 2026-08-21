# Project Report: Personal Expense Manager

**Submitted by:** Mayur
**Program:** Learn Depth Academy — ML Internship, Track 1
**Project Selected:** #2 — Personal Expense Manager

---

## 1. Problem Understanding

People need a simple way to log daily financial transactions (both
spending and income), organize them by category, and understand where
their money is going over time. The core requirements identified from
the problem library were:

- Support CRUD operations on expense/income records
- Track date, category, description, amount, and transaction type
- Provide filtering, searching and category/summary reporting
- Persist data between sessions
- Validate all input and handle errors without crashing
- Use zero-cost tools only (Python standard library)

## 2. Proposed Approach

The application was designed around a **layered, modular architecture**
so each concern is isolated and independently testable:

| Layer | File | Responsibility |
|---|---|---|
| Data model | `models.py` | Defines the `Expense` class; validates fields at construction time so invalid objects can never exist |
| Persistence | `storage.py` | Reads/writes the JSON file; isolated so storage could later be swapped for a database without touching business logic |
| Business logic | `manager.py` | `ExpenseManager` class: CRUD, filtering, sorting, summary calculations |
| Presentation | `main.py` | Menu-driven CLI; handles user I/O and delegates all logic to `ExpenseManager` |
| Errors | `exceptions.py` | Custom exception hierarchy for precise, catchable error types |

This separation follows the standard **understand → design → implement
→ test → document** workflow specified in the assignment guidelines.

## 3. Implementation

Key design decisions during implementation:

- **Validation at the model layer**: The `Expense` class validates
  every field in its constructor (date format via `datetime.strptime`,
  amount must be a positive number, type must be `Expense` or `Income`,
  text fields cannot be blank). This guarantees that if an `Expense`
  object exists, it is guaranteed valid — no downstream code needs to
  re-check it.
- **Custom exceptions over generic ones**: Instead of raising bare
  `ValueError`s everywhere, distinct exception classes
  (`InvalidAmountError`, `InvalidDateError`, `RecordNotFoundError`, etc.)
  let the CLI layer catch a single `ExpenseManagerError` base class and
  print a clean message, while still allowing precise handling if
  needed elsewhere.
- **Auto-incrementing IDs**: IDs are assigned as `max(existing IDs) + 1`
  on load, so IDs stay unique even after deletions and across restarts.
- **JSON persistence with atomic write**: `storage.py` writes to a
  `.tmp` file and then uses `os.replace()` to swap it into place, which
  avoids corrupting the data file if the program is interrupted
  mid-write.
- **Partial updates**: `update_expense()` only overwrites fields the
  user actually provides, re-validating the merged record before saving.
- **Reporting via `collections.defaultdict`**: category and month-wise
  summaries are aggregated in a single pass over the records for
  efficiency and simplicity.

## 4. Important Technical Decisions

- **Why OOP for the model and manager, but a simple functional-style
  CLI?** The domain (financial records with strict validation rules)
  naturally benefits from an object representing "one valid record."
  The CLI, by contrast, is just sequential I/O orchestration, so a
  simple function-per-menu-item structure was clearer than wrapping it
  in an unnecessary class.
- **Why JSON instead of CSV for storage?** JSON preserves types
  (numbers stay numbers) and is trivial to extend with nested fields
  later (e.g. tags, receipts) without rewriting the storage layer.
- **Why case-insensitive category filtering?** Real users type
  categories inconsistently ("Food" vs "food"); matching on
  `.lower()` avoids silently hiding matching records.

## 5. Testing Performed

13 automated `unittest` test cases were written (see
`tests/test_expense_manager.py`), covering:

- Normal valid additions
- Invalid amounts (negative, zero, non-numeric)
- Invalid/malformed dates
- Invalid transaction types
- Missing/blank required fields
- Operations on non-existent IDs (update/delete)
- Duplicate-looking entries (unique ID guarantee)
- Partial updates
- Deletion correctness
- Category filtering
- Balance calculation correctness
- Data persistence across simulated restarts

All 13 tests pass with 0 failures and 0 errors. A full interactive CLI
session was also run manually end-to-end (add, view, filter, summarize,
update, delete) and its transcript saved as demonstration evidence.

## 6. Challenges Encountered

- **Ensuring updates don't corrupt validation**: An early version
  allowed partial updates to bypass validation. This was fixed by
  routing every update through the same `Expense` constructor used for
  new records, so an update can never produce an invalid record.
- **Avoiding data loss on crash during save**: Writing directly to the
  JSON file risked leaving a half-written, corrupt file if the program
  was interrupted. Solved with a write-to-temp-file-then-replace
  pattern.
- **Keeping IDs stable after deletion**: Naively reusing
  `len(records) + 1` as the next ID would cause collisions after a
  delete. Solved by tracking `max(existing IDs) + 1` instead.

## 7. Future Scope

- Web or desktop GUI front-end
- CSV/PDF export of reports
- Budgeting features with category limits and alerts
- Data visualization of spending trends
- Multi-user support

---
*This report accompanies the source code, README, and automated test suite submitted for evaluation.*
