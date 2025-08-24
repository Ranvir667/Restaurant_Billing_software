import sqlite3
import pandas as pd

DB_PATH = "db/restaurant.db"

def init_db():
    """Initialize the database and create sales table if not exists."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT,
            qty INTEGER,
            price REAL,
            total REAL
        )
    ''')
    conn.commit()
    conn.close()

def save_order(bill):
    """Save an order into the sales table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for item in bill["items"]:
        cursor.execute(
            "INSERT INTO sales (item, qty, price, total) VALUES (?, ?, ?, ?)", 
            (item["item"], item["qty"], item["price"], bill["total"])
        )
    conn.commit()
    conn.close()

def get_sales_report():
    """Fetch full sales report as a DataFrame."""
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM sales", conn)
    conn.close()
    return df


   