import json
import os

class StorageManager:
    def __init__(self, filename="passwords.json"):
        self.filename = filename

    def save(self, manager):
        # Преобразуем объекты в словари и сохраняем
        data = [entry.to_dict() for entry in manager.entries]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load(self):
        # Читаем файл и возвращаем список словарей
        try:
            if not os.path.exists(self.filename):
                return []
            with open(self.filename, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []