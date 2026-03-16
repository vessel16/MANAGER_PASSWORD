import sys
import os

# Добавляем корень проекта в пути, чтобы Python нашел папку models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.password import PasswordEntry

class PasswordManager:
    def __init__(self):
        self.entries = []

    def add_entry(self, entry: PasswordEntry):
        self.entries.append(entry)

    def delete_entry(self, index):
        if 0 <= index < len(self.entries):
            del self.entries[index]

    def update_entry(self, index, entry: PasswordEntry):
        if 0 <= index < len(self.entries):
            self.entries[index] = entry

    def get_entries(self):
        return self.entries

    def search_entries(self, query):
        query = query.lower()
        results = []
        for entry in self.get_entries():
            if (query in entry.service.lower() or 
                query in entry.username.lower()):
                results.append(entry)
        return results