import sqlite3
from datetime import datetime
class DatabaseManager:
    def __init__(self):
        # Initialize the database connection and cursor
        self.connection = sqlite3.connect('finance.db')  # Connect to the SQLite database
        self.cursor = self.connection.cursor()  # Create a cursor object

        # Create tables if they don't exist
        self.create_tables()

    def create_tables(self):
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            date TEXT DEFAULT (datetime('now'))  -- Set a default value or make this column optional
        )
    ''')
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            date TEXT DEFAULT (datetime('now'))  -- Set a default value or make this column optional
        )
    ''')
        self.connection.commit()

        

    def add_income(self, amount):
    # Insert income into the database with the current date
        self.cursor.execute('INSERT INTO income (amount, date) VALUES (?, ?)', (amount, datetime.now().strftime('%Y-%m-%d')))
        self.connection.commit()

    def add_expense(self, amount):
    # Insert expense into the database with the current date
        self.cursor.execute('INSERT INTO expenses (amount, date) VALUES (?, ?)', (amount, datetime.now().strftime('%Y-%m-%d')))
        self.connection.commit()


    def get_total_income(self):
        # Get the total income from the database
        self.cursor.execute('SELECT SUM(amount) FROM income')
        result = self.cursor.fetchone()
        return result[0] if result[0] is not None else 0.0

    def get_total_expenses(self):
        # Get the total expenses from the database
        self.cursor.execute('SELECT SUM(amount) FROM expenses')
        result = self.cursor.fetchone()
        return result[0] if result[0] is not None else 0.0

    def close(self):
        # Close the database connection
        self.connection.close()
