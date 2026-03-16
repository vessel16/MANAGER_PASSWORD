import tkinter as tk
from tkinter import messagebox, ttk
import sys
import os

# Добавляем корень проекта в пути
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.password_manager import PasswordManager
from storage.storage_manager import StorageManager
from models.password import PasswordEntry
from gui.dialog import PasswordDialog  # Диалоговое окно создадим следующим шагом

class MainWindow:
    def __init__(self):
        self.manager = PasswordManager()
        self.storage = StorageManager()
        
        # Загрузка данных при старте
        data = self.storage.load()
        for item in data:
            self.manager.entries.append(PasswordEntry.from_dict(item))

        self.root = tk.Tk()
        self.root.title("Менеджер Паролей")
        self.root.geometry("600x400")

        self._setup_ui()
        self._update_list()

    def _setup_ui(self):
        # Верхняя панель кнопок
        frame_top = tk.Frame(self.root, pady=10)
        frame_top.pack(fill=tk.X)

        tk.Button(frame_top, text="Добавить", command=self.add_entry).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="Редактировать", command=self.edit_entry).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_top, text="Удалить", command=self.delete_entry).pack(side=tk.LEFT, padx=5)
        
        # Поиск
        tk.Label(frame_top, text="Поиск:").pack(side=tk.LEFT, padx=(20, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search) # При вводе текста запускать поиск
        tk.Entry(frame_top, textvariable=self.search_var).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Таблица (Treeview)
        columns = ("service", "username", "password")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        self.tree.heading("service", text="Сервис")
        self.tree.heading("username", text="Логин")
        self.tree.heading("password", text="Пароль")
        
        self.tree.column("service", width=150)
        self.tree.column("username", width=150)
        self.tree.column("password", width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Двойной клик для редактирования
        self.tree.bind("<Double-1>", lambda e: self.edit_entry())

    def _update_list(self, entries=None):
        # Очистка списка
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Если передан конкретный список (для поиска), показываем его, иначе все
        data_to_show = entries if entries is not None else self.manager.get_entries()
        
        for entry in data_to_show:
            # Скрываем пароль звездочками
            display_pass = "*" * len(entry.password)
            self.tree.insert("", tk.END, values=(entry.service, entry.username, display_pass))

    def on_search(self, *args):
        query = self.search_var.get()
        if query:
            results = self.manager.search_entries(query)
            self._update_list(results)
        else:
            self._update_list()

    def add_entry(self):
        dialog = PasswordDialog(self.root)
        self.root.wait_window(dialog.top) # Ждем закрытия окна
        if dialog.result:
            service, username, password, note = dialog.result
            new_entry = PasswordEntry(service, username, password, note)
            self.manager.add_entry(new_entry)
            self.save_and_refresh()

    def edit_entry(self):
        selected = self.tree.selection()
        if not selected: return
        
        index = self.tree.index(selected[0])
        # Берем актуальные данные
        current_entry = self.manager.get_entries()[index]
        
        dialog = PasswordDialog(self.root, current_entry)
        self.root.wait_window(dialog.top)
        if dialog.result:
            service, username, password, note = dialog.result
            updated_entry = PasswordEntry(service, username, password, note)
            self.manager.update_entry(index, updated_entry)
            self.save_and_refresh()

    def delete_entry(self):
        selected = self.tree.selection()
        if not selected: return
        if messagebox.askyesno("Подтверждение", "Удалить запись?"):
            index = self.tree.index(selected[0])
            self.manager.delete_entry(index)
            self.save_and_refresh()

    def save_and_refresh(self):
        self.storage.save(self.manager)
        self.on_search() # Обновить вид с учетом фильтра

    def run(self):
        self.root.mainloop()