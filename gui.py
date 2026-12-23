import tkinter as tk
from tkinter import ttk, messagebox
from cart import cart, add_item, item_total, cart_total


def refresh():
    table.delete(*table.get_children())
    for item in cart:
        table.insert("", "end", values=(
            item["name"], item["price"], item["quantity"],
            f'{item.get("discount", 0)}%', f"{item_total(item):.1f} тг"))
    total_label.config(text=f"Жалпы сома: {cart_total():.1f} тг")


def on_add():
    name = name_entry.get().strip()
    try:
        price = int(price_entry.get())
        quantity = int(quantity_entry.get())
        discount = int(discount_entry.get() or 0)
    except ValueError:
        messagebox.showerror("Қате", "Баға, сан және жеңілдік бүтін сан болуы керек.")
        return
    if not name or price <= 0 or not 0 <= discount <= 100:
        messagebox.showerror("Қате", "Атауын жазыңыз. Баға 0-ден үлкен, жеңілдік 0-100 болуы керек.")
        return
    before = len(cart)
    add_item(name, price, quantity, discount)
    if len(cart) == before:
        messagebox.showerror("Қате", "Саны 0-ден үлкен болуы керек.")
        return
    for entry in (name_entry, price_entry, quantity_entry, discount_entry):
        entry.delete(0, "end")
    name_entry.focus()
    refresh()


window = tk.Tk()
window.title("Интернет-дүкен себеті")
window.geometry("820x520")

tk.Label(window, text="Интернет-дүкен себеті", font=("Arial", 20, "bold")).pack(pady=12)

form = tk.Frame(window)
form.pack(pady=5)
entries = []
for column, text in enumerate(["Өнім атауы", "Бағасы (тг)", "Саны", "Жеңілдік (%)"]):
    tk.Label(form, text=text).grid(row=0, column=column, padx=6)
    entry = tk.Entry(form, width=18)
    entry.grid(row=1, column=column, padx=6)
    entries.append(entry)
name_entry, price_entry, quantity_entry, discount_entry = entries
tk.Button(form, text="Себетке қосу", command=on_add).grid(row=1, column=4, padx=6)

columns = ["Атауы", "Бағасы", "Саны", "Жеңілдік", "Сомасы"]
table = ttk.Treeview(window, columns=columns, show="headings", height=12)
for column in columns:
    table.heading(column, text=column)
    table.column(column, width=150, anchor="center")
table.pack(padx=15, pady=15, fill="both", expand=True)

total_label = tk.Label(window, font=("Arial", 16, "bold"))
total_label.pack(pady=10)

refresh()
window.mainloop()