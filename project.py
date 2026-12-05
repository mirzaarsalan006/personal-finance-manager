import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import Canvas
from database_manager import DatabaseManager
from datetime import datetime

class FinanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Manager")
        self.root.geometry("800x600")
        self.root.config(bg="#f0f0f0")

        self.db_manager = DatabaseManager() 
        # Style setup
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Add a title label
        self.title_label = tk.Label(root, text="Personal Finance Management System", font=("Helvetica", 18, "bold"), bg="#f0f0f0", fg="#333")
        self.title_label.pack(pady=20)

        # Create a notebook (tabs) for different sections
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True)

        # Add Dashboard tab
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.dashboard_frame, text="Dashboard")

        # Add Income tab
        self.income_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.income_frame, text="Income")

        # Add Expenses tab
        self.expense_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.expense_frame, text="Expenses")

        # Add Reports tab
        self.report_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.report_frame, text="Reports")

        # Add methods to populate these tabs
        self.create_dashboard()
        self.create_income_section()
        self.create_expense_section()
        self.create_report_section()
         # Initialize database manager
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_dashboard(self):
        # Initial dashboard setup
        label = tk.Label(self.dashboard_frame, text="Welcome to your finance dashboard!", font=("Helvetica", 14), bg="#f0f0f0")
        label.pack(pady=10)

        # Labels for displaying the current balance, income, and expenses
        self.balance_label = tk.Label(self.dashboard_frame, text="", font=("Helvetica", 12), bg="#f0f0f0")
        self.balance_label.pack(pady=5)

        self.income_label = tk.Label(self.dashboard_frame, text="", font=("Helvetica", 12), bg="#f0f0f0")
        self.income_label.pack(pady=5)

        self.expense_label = tk.Label(self.dashboard_frame, text="", font=("Helvetica", 12), bg="#f0f0f0")
        self.expense_label.pack(pady=5)

        # Call to update the dashboard with initial values
        self.update_dashboard()

    def update_dashboard(self):
        """Fetch the latest income, expenses, and balance, and update the labels."""
        total_income = self.db_manager.get_total_income()
        total_expenses = self.db_manager.get_total_expenses()
        current_balance = total_income - total_expenses

        # Update the labels with the latest values
        self.balance_label.config(text=f"Current Balance: ${current_balance:.2f}")
        self.income_label.config(text=f"Total Income: ${total_income:.2f}")
        self.expense_label.config(text=f"Total Expenses: ${total_expenses:.2f}")


    def create_income_section(self):
        # Income section widgets
        label = tk.Label(self.income_frame, text="Track your income", font=("Helvetica", 14), bg="#f0f0f0")
        label.pack(pady=10)

        # Form to add income
        income_entry_label = tk.Label(self.income_frame, text="Enter Income Amount: ", font=("Helvetica", 12))
        income_entry_label.pack(pady=5)
        self.income_entry = tk.Entry(self.income_frame)
        self.income_entry.pack(pady=5)

        # Add button to submit income
        self.income_add_button = tk.Button(self.income_frame, text="Add Income", command=self.add_income, bg="#4CAF50", fg="white")
        self.income_add_button.pack(pady=10)

    def create_expense_section(self):
        # Expense section widgets
        label = tk.Label(self.expense_frame, text="Track your expenses", font=("Helvetica", 14), bg="#f0f0f0")
        label.pack(pady=10)

        # Form to add expense
        expense_entry_label = tk.Label(self.expense_frame, text="Enter Expense Amount: ", font=("Helvetica", 12))
        expense_entry_label.pack(pady=5)
        self.expense_entry = tk.Entry(self.expense_frame)
        self.expense_entry.pack(pady=5)

        # Add button to submit expense
        self.expense_add_button = tk.Button(self.expense_frame, text="Add Expense", command=self.add_expense, bg="#F44336", fg="white")
        self.expense_add_button.pack(pady=10)

    def create_report_section(self):
        # Report section widgets
        label = tk.Label(self.report_frame, text="View your financial reports", font=("Helvetica", 14), bg="#f0f0f0")
        label.pack(pady=10)

        # Placeholder for graphs/charts (can use libraries like matplotlib)
        canvas = Canvas(self.report_frame, width=400, height=300)
        canvas.pack()

    def add_income(self):
        income = self.income_entry.get()
        if income.isdigit():
            self.db_manager.add_income(float(income))  # Insert income into the database
            messagebox.showinfo("Success", f"Income of ${income} added!")
            self.update_dashboard()
        else:
            messagebox.showwarning("Invalid input", "Please enter a valid number for income.")

    def add_expense(self):
        expense = self.expense_entry.get()
        if expense.isdigit():
            self.db_manager.add_expense(float(expense))  # Insert expense into the database
            messagebox.showinfo("Success", f"Expense of ${expense} added!")
            self.update_dashboard()
        else:
            messagebox.showwarning("Invalid input", "Please enter a valid number for expense.")

    def close_app(self):
        self.db_manager.close()  # Close the database connection
        self.root.destroy()  # Close the Tkinter window

# Main function
if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceApp(root)
    root.mainloop()


