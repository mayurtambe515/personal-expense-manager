"""
Core business logic: CRUD, filtering, sorting and summary reporting
for the Personal Expense Manager.
"""

from datetime import datetime
from collections import defaultdict

from .models import Expense
from .storage import JSONStorage
from .exceptions import RecordNotFoundError


class ExpenseManager:
    def __init__(self, storage: JSONStorage = None):
        self.storage = storage or JSONStorage()
        self._records = []
        self._next_id = 1
        self._load()

    # ---------- persistence ----------

    def _load(self):
        raw = self.storage.load()
        loaded = []
        for item in raw:
            try:
                loaded.append(Expense.from_dict(item))
            except Exception as e:
                print(f"Skipping corrupt record {item.get('id', '?')}: {e}")
        self._records = loaded
        self._next_id = (max((r.id for r in self._records), default=0) + 1)

    def _save(self):
        self.storage.save([r.to_dict() for r in self._records])

    # ---------- CRUD ----------

    def add_expense(self, date, category, description, amount, record_type):
        record = Expense(self._next_id, date, category, description,
                          amount, record_type)
        self._records.append(record)
        self._next_id += 1
        self._save()
        return record

    def update_expense(self, record_id, **fields):
        record = self.get_by_id(record_id)
        updated_data = record.to_dict()
        for key in ("date", "category", "description", "amount", "type"):
            if key in fields and fields[key] is not None:
                updated_data[key] = fields[key]
        new_record = Expense.from_dict(updated_data)
        index = self._records.index(record)
        self._records[index] = new_record
        self._save()
        return new_record

    def delete_expense(self, record_id):
        record = self.get_by_id(record_id)
        self._records.remove(record)
        self._save()
        return record

    def get_by_id(self, record_id):
        for r in self._records:
            if r.id == record_id:
                return r
        raise RecordNotFoundError(f"No record found with ID {record_id}.")

    def list_all(self):
        return list(self._records)

    # ---------- search / filter / sort ----------

    def filter_by_category(self, category):
        return [r for r in self._records
                if r.category.lower() == category.lower().strip()]

    def filter_by_type(self, record_type):
        return [r for r in self._records if r.type == record_type]

    def filter_by_date_range(self, start_date, end_date):
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        result = []
        for r in self._records:
            d = datetime.strptime(r.date, "%Y-%m-%d")
            if start <= d <= end:
                result.append(r)
        return result

    def search_description(self, keyword):
        keyword = keyword.lower().strip()
        return [r for r in self._records if keyword in r.description.lower()]

    def sort_by(self, records, key="date", reverse=False):
        valid_keys = {"date", "amount", "category"}
        if key not in valid_keys:
            key = "date"
        return sorted(records, key=lambda r: getattr(r, key), reverse=reverse)

    # ---------- summaries ----------

    def total_by_type(self, record_type):
        return round(sum(r.amount for r in self._records if r.type == record_type), 2)

    def balance(self):
        return round(self.total_by_type("Income") - self.total_by_type("Expense"), 2)

    def summary_by_category(self):
        totals = defaultdict(float)
        for r in self._records:
            if r.type == "Expense":
                totals[r.category] += r.amount
        return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))

    def summary_by_month(self):
        totals = defaultdict(float)
        for r in self._records:
            month_key = r.date[:7]  # YYYY-MM
            signed = r.amount if r.type == "Income" else -r.amount
            totals[month_key] += signed
        return dict(sorted(totals.items()))
