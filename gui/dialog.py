import tkinter as tk
from tkinter import messagebox

class PasswordDialog:
    def __init__(self, parent, entry=None):
        self.result = None
        self.top = tk.Toplevel(parent)
        self.top.title("Детали")
        self.top.geometry("300x250")
        self.top.grab_set() # Блокирует главное окно, пока открыто это

        tk.Label(self.top, text="Сервис:").pack(pady=2)
        self.e_service = tk.Entry(self.top)
        self.e_service.pack(fill=tk.X, padx=20)

        tk.Label(self.top, text="Логин:").pack(pady=2)
        self.e_username = tk.Entry(self.top)
        self.e_username.pack(fill=tk.X, padx=20)

        tk.Label(self.top, text="Пароль:").pack(pady=2)
        self.e_password = tk.Entry(self.top, show="*")
        self.e_password.pack(fill=tk.X, padx=20)
        
        # Галочка "Показать пароль"
        self.var_show = tk.BooleanVar()
        tk.Checkbutton(self.top, text="Показать пароль", variable=self.var_show, command=self.toggle_password).pack(pady=5)

        tk.Label(self.top, text="Заметка:").pack(pady=2)
        self.e_note = tk.Entry(self.top)
        self.e_note.pack(fill=tk.X, padx=20)

        btn_frame = tk.Frame(self.top)
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text="Сохранить", command=self.on_save).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Отмена", command=self.top.destroy).pack(side=tk.LEFT, padx=10)

        # Если редактируем - заполняем поля
        if entry:
            self.e_service.insert(0, entry.service)
            self.e_username.insert(0, entry.username)
            self.e_password.insert(0, entry.password)
            self.e_note.insert(0, entry.note)

    def toggle_password(self):
        if self.var_show.get():
            self.e_password.config(show="")
        else:
            self.e_password.config(show="*")

    def on_save(self):
        if self.e_service.get() and self.e_password.get():
            self.result = (self.e_service.get(), self.e_username.get(), self.e_password.get(), self.e_note.get())
            self.top.destroy()
        else:
            messagebox.showerror("Ошибка", "Заполните Сервис и Пароль")