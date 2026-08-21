"""
Custom exception classes for the Personal Expense Manager.

Using dedicated exception types (instead of generic ValueError everywhere)
makes error handling in main.py explicit and easy to explain in a viva.
"""


class ExpenseManagerError(Exception):
    """Base class for all application-specific errors."""
    pass


class InvalidAmountError(ExpenseManagerError):
    """Raised when an amount is missing, non-numeric, zero, or negative."""
    pass


class InvalidDateError(ExpenseManagerError):
    """Raised when a date string does not match the expected YYYY-MM-DD format."""
    pass


class InvalidTypeError(ExpenseManagerError):
    """Raised when transaction type is not 'Expense' or 'Income'."""
    pass


class RecordNotFoundError(ExpenseManagerError):
    """Raised when an operation references an expense ID that does not exist."""
    pass


class EmptyFieldError(ExpenseManagerError):
    """Raised when a required text field (category/description) is blank."""
    pass
