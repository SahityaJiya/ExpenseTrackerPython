import mysql.connector
from tkinter import *
from tkinter import messagebox, ttk
from tkinter.ttk import Combobox
from PIL import Image, ImageTk
import matplotlib.pyplot as plt

# ---------------- MySQL Connection ----------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Deepshikha@2911",
    database="expense_tracker"
)
cur = con.cursor()

# ---------------- Tkinter Window ----------------
win = Tk()
win.title("Expense Tracker System")
win.geometry("750x580")
win.config(bg="#E8F6F3")

# ---------------- Functions ----------------
def add_transaction():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()
    type_ = type_var.get()
    note = note_entry.get()

    if date == "" or category == "Select Category" or amount == "":
        messagebox.showerror("Error", "All fields are required!")
    else:
        try:
            amount = float(amount)
            query = "INSERT INTO transactions (date, category, amount, type, note) VALUES (%s, %s, %s, %s, %s)"
            cur.execute(query, (date, category, amount, type_, note))
            con.commit()
            messagebox.showinfo("Success", "Transaction added successfully!")
            clear_fields()
            view_transactions()
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number!")

def clear_fields():
    date_entry.delete(0, END)
    category_entry.set("Select Category")
    amount_entry.delete(0, END)
    note_entry.delete(0, END)
    type_var.set("Expense")

def view_transactions():
    for row in tree.get_children():
        tree.delete(row)
    cur.execute("SELECT * FROM transactions")
    rows = cur.fetchall()
    for row in rows:
        tree.insert("", END, values=row)

def show_summary():
    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Income'")
    income = cur.fetchone()[0] or 0

    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Expense'")
    expense = cur.fetchone()[0] or 0

    balance = income - expense
    messagebox.showinfo("Summary", f"💰 Total Income: ₹{income}\n💸 Total Expense: ₹{expense}\n🧾 Balance: ₹{balance}")

def show_graph():
    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Income'")
    income = cur.fetchone()[0] or 0

    cur.execute("SELECT SUM(amount) FROM transactions WHERE type='Expense'")
    expense = cur.fetchone()[0] or 0

    labels = ["Income", "Expense"]
    values = [income, expense]
    colors = ["#2ECC71", "#E74C3C"]

    plt.figure(figsize=(5, 5))
    plt.title("Income vs Expense")
    plt.pie(values, labels=labels, autopct="%1.1f%%", colors=colors, startangle=90)
    plt.show()

# ---------------- GUI Layout --------------------

# Logo and Title
try:
    img = Image.open("logoexpensetracker.png")
    img = img.resize((50, 50))
    logo = ImageTk.PhotoImage(img)
except Exception as e:
    logo = None
    print("⚠ Image is not loaded:", e)

title_frame = Frame(win, bg="#E8F6F3")
title_frame.pack(pady=10)

if logo:
    img_label = Label(title_frame, image=logo, bg="#E8F6F3")
    img_label.pack(side=LEFT, padx=10)

Label(title_frame, text="EXPENSE TRACKER SYSTEM",
      font=("Arial", 18, "bold"), bg="#E8F6F3", fg="#117864").pack(side=LEFT)

# Input Form Frame
frame = Frame(win, bg="#E8F6F3")
frame.pack(pady=10)

Label(frame, text="Date (YYYY-MM-DD):", bg="#E8F6F3").grid(row=0, column=0, padx=10, pady=5)
date_entry = Entry(frame)
date_entry.grid(row=0, column=1)

Label(frame, text="Category:", bg="#E8F6F3").grid(row=1, column=0, padx=10, pady=5)
category_entry = Combobox(frame, values=["Food", "Travel", "Shopping", "Rent", "Bills", "Salary", "Others"], state="readonly")
category_entry.grid(row=1, column=1)
category_entry.set("Select Category")

Label(frame, text="Amount:", bg="#E8F6F3").grid(row=2, column=0, padx=10, pady=5)
amount_entry = Entry(frame)
amount_entry.grid(row=2, column=1)

Label(frame, text="Type:", bg="#E8F6F3").grid(row=3, column=0, padx=10, pady=5)
type_var = StringVar(value="Expense")
OptionMenu(frame, type_var, "Income", "Expense").grid(row=3, column=1)

Label(frame, text="Note:", bg="#E8F6F3").grid(row=4, column=0, padx=10, pady=5)
note_entry = Entry(frame)
note_entry.grid(row=4, column=1)

Button(frame, text="Add Transaction", command=add_transaction, bg="#117A65", fg="white", width=20).grid(row=5, columnspan=2, pady=10)

# ---------------- Treeview ----------------
cols = ("ID", "Date", "Category", "Amount", "Type", "Note")
tree = ttk.Treeview(win, columns=cols, show="headings", height=10)
tree.pack(pady=10)

for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=110)

# ---------------- Buttons ----------------
Button(win, text="Show Summary", command=show_summary, bg="#1A5276", fg="white", width=18).pack(pady=3)
Button(win, text="Show Graph", command=show_graph, bg="#5D6D7E", fg="white", width=18).pack(pady=3)
Button(win, text="Exit", command=win.destroy, bg="#947A26", fg="white", width=18).pack(pady=10)

# ---------------- Run ----------------
view_transactions()
win.mainloop()