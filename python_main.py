# advanced_expense_tracker.py
import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
import pandas as pd
# ------------------ File paths ------------------
DATA_FOLDER = "data"
EXPORT_FOLDER = "exports"
DATA_FILE = os.path.join(DATA_FOLDER, "expenses.json")

os.makedirs(DATA_FOLDER, exist_ok=True)
os.makedirs(EXPORT_FOLDER, exist_ok=True)

# ------------------ Data Handling ------------------
def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses, date, category, amount, description):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(amount)
        expense = {"date": date, "category": category, "amount": amount, "description": description}
        expenses.append(expense)
        save_expenses(expenses)
        return True, "Expense added successfully!"
    except ValueError:
        return False, "Invalid input! Check date and amount."

# ------------------ GUI ------------------
class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Expense Tracker")
        self.root.geometry("800x550")
        self.expenses = load_expenses()

        # Tabs
        self.tab_control = ttk.Notebook(root)
        self.tab_add = ttk.Frame(self.tab_control)
        self.tab_view = ttk.Frame(self.tab_control)
        self.tab_monthly = ttk.Frame(self.tab_control)
        self.tab_category = ttk.Frame(self.tab_control)
        self.tab_yearly = ttk.Frame(self.tab_control)

        self.tab_control.add(self.tab_add, text="Add Expense")
        self.tab_control.add(self.tab_view, text="View Expenses")
        self.tab_control.add(self.tab_monthly, text="Monthly Summary")
        self.tab_control.add(self.tab_category, text="Category Pie")
        self.tab_control.add(self.tab_yearly, text="Yearly Summary")
        self.tab_control.pack(expand=1, fill="both")

        self.create_add_tab()
        self.create_view_tab()
        self.create_monthly_tab()
        self.create_category_tab()
        self.create_yearly_tab()

    # ------------------ Add Tab ------------------
    def create_add_tab(self):
        frame = self.tab_add
        tk.Label(frame, text="Date (YYYY-MM-DD)").grid(row=0, column=0, pady=5, padx=5)
        tk.Label(frame, text="Category").grid(row=1, column=0, pady=5, padx=5)
        tk.Label(frame, text="Amount (R)").grid(row=2, column=0, pady=5, padx=5)
        tk.Label(frame, text="Description").grid(row=3, column=0, pady=5, padx=5)

        self.entry_date = tk.Entry(frame)
        self.entry_date.insert(0, datetime.today().strftime("%Y-%m-%d"))
        self.entry_category = tk.Entry(frame)
        self.entry_amount = tk.Entry(frame)
        self.entry_description = tk.Entry(frame)

        self.entry_date.grid(row=0, column=1, pady=5, padx=5)
        self.entry_category.grid(row=1, column=1, pady=5, padx=5)
        self.entry_amount.grid(row=2, column=1, pady=5, padx=5)
        self.entry_description.grid(row=3, column=1, pady=5, padx=5)

        tk.Button(frame, text="Add Expense", command=self.add_expense_gui).grid(row=4, column=0, columnspan=2, pady=10)

    def add_expense_gui(self):
        date = self.entry_date.get()
        category = self.entry_category.get()
        amount = self.entry_amount.get()
        description = self.entry_description.get()
        success, msg = add_expense(self.expenses, date, category, amount, description)
        messagebox.showinfo("Info", msg)
        if success:
            self.update_treeview()

    # ------------------ View Tab ------------------
    def create_view_tab(self):
        frame = self.tab_view
        filter_frame = tk.Frame(frame)
        filter_frame.pack(pady=5)

        tk.Label(filter_frame, text="Filter by Category:").pack(side="left", padx=5)
        self.filter_var = tk.StringVar()
        self.filter_entry = tk.Entry(filter_frame, textvariable=self.filter_var)
        self.filter_entry.pack(side="left", padx=5)
        tk.Button(filter_frame, text="Apply Filter", command=self.update_treeview).pack(side="left", padx=5)
        tk.Button(filter_frame, text="Clear Filter", command=self.clear_filter).pack(side="left", padx=5)

        self.tree = ttk.Treeview(frame, columns=("Date", "Category", "Amount", "Description"), show="headings")
        for col in ("Date", "Category", "Amount", "Description"):
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        tk.Button(frame, text="Export to CSV", command=self.export_csv).pack(pady=5)
        self.update_treeview()

    def update_treeview(self):
        category_filter = self.filter_var.get().lower()
        for row in self.tree.get_children():
            self.tree.delete(row)
        for e in self.expenses:
            if category_filter and category_filter not in e["category"].lower():
                continue
            self.tree.insert("", "end", values=(e["date"], e["category"], f"R{e['amount']:.2f}", e["description"]))

    def clear_filter(self):
        self.filter_var.set("")
        self.update_treeview()

    # ------------------ Monthly Tab ------------------
    def create_monthly_tab(self):
        frame = self.tab_monthly
        tk.Button(frame, text="Generate Monthly Summary", command=self.generate_monthly_summary).pack(pady=20)

    def generate_monthly_summary(self):
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to summarize!")
            return
        df = pd.DataFrame(self.expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')
        monthly_total = df.groupby('month')['amount'].sum()
        monthly_total.plot(kind='bar', color='skyblue', title='Monthly Expenses')
        plt.ylabel("Amount (R)")
        plt.xlabel("Month")
        plt.tight_layout()
        plt.show()

    # ------------------ Category Pie Tab ------------------
    def create_category_tab(self):
        frame = self.tab_category
        tk.Button(frame, text="Show Category Pie Chart", command=self.generate_category_pie).pack(pady=20)

    def generate_category_pie(self):
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to summarize!")
            return
        df = pd.DataFrame(self.expenses)
        category_total = df.groupby('category')['amount'].sum()
        category_total.plot(kind='pie', autopct='%1.1f%%', startangle=90, title='Spending by Category')
        plt.ylabel("")
        plt.tight_layout()
        plt.show()

    # ------------------ Yearly Tab ------------------
    def create_yearly_tab(self):
        frame = self.tab_yearly
        tk.Button(frame, text="Generate Yearly Summary", command=self.generate_yearly_summary).pack(pady=20)

    def generate_yearly_summary(self):
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to summarize!")
            return
        df = pd.DataFrame(self.expenses)
        df['date'] = pd.to_datetime(df['date'])
        df['year'] = df['date'].dt.year
        yearly_total = df.groupby('year')['amount'].sum()
        yearly_total.plot(kind='bar', color='lightgreen', title='Yearly Expenses')
        plt.ylabel("Amount (R)")
        plt.xlabel("Year")
        plt.tight_layout()
        plt.show()

    # ------------------ Export ------------------
    def export_csv(self):
        if not self.expenses:
            messagebox.showinfo("Info", "No expenses to export!")
            return
        filepath = filedialog.asksaveasfilename(defaultextension=".csv", initialdir=EXPORT_FOLDER,
                                                filetypes=[("CSV files","*.csv")])
        if filepath:
            df = pd.DataFrame(self.expenses)
            df.to_csv(filepath, index=False)
            messagebox.showinfo("Info", f"Expenses exported to {filepath}")

# ------------------ Run App ------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()

try:
    # existing GUI code here
    root.mainloop()
except Exception as e:
    print("Error:", e)
    input("Press Enter to exit...")

