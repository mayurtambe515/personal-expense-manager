"""
Handles reading and writing expense records to a JSON file on disk.

Kept separate from ExpenseManager so persistence logic (file I/O,
error handling for corrupt/missing files) is isolated and easy to
unit test or swap out later (e.g. for a database).
"""

import json
import os


class JSONStorage:
    def __init__(self, filepath="data/expenses.json"):
        self.filepath = filepath
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

    def load(self):
        """Return a list of raw dicts from the JSON file. Empty list if missing/corrupt."""
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except (json.JSONDecodeError, OSError) as e:
            print(f"Warning: could not read data file ({e}). Starting with empty ledger.")
            return []

    def save(self, records):
        """Persist a list of dicts to the JSON file (atomic-ish via temp file)."""
        temp_path = self.filepath + ".tmp"
        try:
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(records, f, indent=2)
            os.replace(temp_path, self.filepath)
        except OSError as e:
            raise IOError(f"Failed to save data: {e}")
