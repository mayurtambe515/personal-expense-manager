"""
Data model for a single financial record (Expense or Income entry).
"""

from datetime import datetime

from .exceptions import (
    InvalidAmountError,
    InvalidDateError,
    InvalidTypeError,
    EmptyFieldError,
)

VALID_TYPES = ("Expense", "Income")
DATE_FORMAT = "%Y-%m-%d"


class Expense:
    """
    Represents one transaction (an expense or an income entry).

    Validation happens at construction time so that an Expense object,
    once created, is guaranteed to hold clean, usable data.
    """

    def __init__(self, record_id, date, category, description, amount,
                 record_type):
        self.id = record_id
        self.date = self._validate_date(date)
        self.category = self._validate_text(category, "Category")
        self.description = self._validate_text(description, "Description")
        self.amount = self._validate_amount(amount)
        self.type = self._validate_type(record_type)

    @staticmethod
    def _validate_date(date_str):
        if not date_str or not str(date_str).strip():
            raise InvalidDateError("Date cannot be empty.")
        try:
            datetime.strptime(str(date_str).strip(), DATE_FORMAT)
        except ValueError:
            raise InvalidDateError(
                f"Invalid date '{date_str}'. Expected format: YYYY-MM-DD."
            )
        return str(date_str).strip()

    @staticmethod
    def _validate_text(value, field_name):
        if value is None or not str(value).strip():
            raise EmptyFieldError(f"{field_name} cannot be empty.")
        return str(value).strip()

    @staticmethod
    def _validate_amount(amount):
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            raise InvalidAmountError(f"Amount '{amount}' is not a valid number.")
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")
        return round(amount, 2)

    @staticmethod
    def _validate_type(record_type):
        if record_type not in VALID_TYPES:
            raise InvalidTypeError(
                f"Type must be one of {VALID_TYPES}, got '{record_type}'."
            )
        return record_type

    def to_dict(self):
        """Serialize this record to a plain dict for JSON persistence."""
        return {
            "id": self.id,
            "date": self.date,
            "category": self.category,
            "description": self.description,
            "amount": self.amount,
            "type": self.type,
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild an Expense object from a dict loaded from JSON."""
        return cls(
            record_id=data["id"],
            date=data["date"],
            category=data["category"],
            description=data["description"],
            amount=data["amount"],
            record_type=data["type"],
        )

    def __str__(self):
        sign = "-" if self.type == "Expense" else "+"
        return (f"[{self.id}] {self.date} | {self.category:<15} | "
                f"{self.description:<25} | {sign}{self.amount:.2f} ({self.type})")
