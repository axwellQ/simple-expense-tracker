import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# === Настройки стиля ===
BG_COLOR = "#f5f7fa"
PRIMARY_COLOR = "#26c6da"  # бирюзовый
SECONDARY_COLOR = "#4fc3f7"
TEXT_COLOR = "#263238"
FONT = ("Segoe UI", 10)
HEADER_FONT = ("Segoe UI", 14, "bold")
BUTTON_FONT = ("Segoe UI", 10, "bold")

DATA_FILE = "expenses.json"


# === Функции ===
def load_expenses():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_expenses():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def add_expense():
    category = category_entry.get().strip()
    amount_str = amount_entry.get().strip()

    if not category or not amount_str:
        messagebox.showwarning("⚠️ Ошибка", "Введите категорию и сумму!")
        return

    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning("⚠️ Ошибка", "Сумма должна быть положительным числом!")
        return

    expenses[category] = expenses.get(category, 0) + amount
    save_expenses()
    update_display()

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.focus()


def update_display():
    for item in tree.get_children():
        tree.delete(item)

    total = 0
    for i, (cat, amt) in enumerate(expenses.items()):
        tag = "even" if i % 2 == 0 else "odd"
        tree.insert("", "end", values=(cat, f"{amt:.2f} ₽"), tags=(tag,))
        total += amt

    total_label.config(text=f"💰 Итого: {total:.2f} ₽")


# === Окно ===
root = tk.Tk()
root.title("💰 Трекер расходов")
root.geometry("520x460")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

# Заголовок
header = tk.Label(
    root,
    text="📊 Мой бюджет",
    font=HEADER_FONT,
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
header.pack(pady=(20, 10))

# Фрейм ввода
input_frame = tk.Frame(root, bg=BG_COLOR)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Категория:", bg=BG_COLOR, font=FONT).grid(row=0, column=0, sticky="e", padx=(0, 8))
category_entry = tk.Entry(input_frame, width=20, font=FONT, relief="flat", bg="#e0f7fa", highlightthickness=1,
                          highlightcolor=PRIMARY_COLOR)
category_entry.grid(row=0, column=1, ipady=3)

tk.Label(input_frame, text="Сумма:", bg=BG_COLOR, font=FONT).grid(row=0, column=2, sticky="e", padx=(15, 8))
amount_entry = tk.Entry(input_frame, width=12, font=FONT, relief="flat", bg="#e0f7fa", highlightthickness=1,
                        highlightcolor=PRIMARY_COLOR)
amount_entry.grid(row=0, column=3, ipady=3)

add_btn = tk.Button(
    input_frame,
    text="➕ Добавить",
    command=add_expense,
    font=BUTTON_FONT,
    bg=PRIMARY_COLOR,
    fg="white",
    relief="flat",
    padx=15,
    pady=5,
    cursor="hand2"
)
add_btn.grid(row=0, column=4, padx=(15, 0))

# Таблица
tree_frame = tk.Frame(root, bg=BG_COLOR)
tree_frame.pack(pady=10, padx=20, fill="both", expand=True)

columns = ("Категория", "Сумма")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)

# Стиль таблицы
style = ttk.Style()
style.configure("Treeview",
                background="white",
                fieldbackground="white",
                font=FONT,
                rowheight=28
                )
style.configure("Treeview.Heading",
                font=("Segoe UI", 10, "bold"),
                background="#e0f7fa"
                )
style.map("Treeview", background=[("selected", "#b2ebf2")])

tree.heading("Категория", text="🏷️ Категория")
tree.heading("Сумма", text="💵 Сумма")
tree.column("Категория", width=300, anchor="w")
tree.column("Сумма", width=120, anchor="e")

# Чередующиеся цвета строк
tree.tag_configure("even", background="#f9f9f9")
tree.tag_configure("odd", background="#ffffff")

tree.pack(side="left", fill="both", expand=True)

# Полоса прокрутки (на случай большого списка)
scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
scrollbar.pack(side="right", fill="y")
tree.configure(yscrollcommand=scrollbar.set)

# Итог
total_label = tk.Label(
    root,
    text="💰 Итого: 0.00 ₽",
    font=("Segoe UI", 12, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
total_label.pack(pady=(5, 15))

# Загрузка и запуск
expenses = load_expenses()
update_display()
category_entry.focus()

root.mainloop()