import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
from fpdf import FPDF
import csv
from datetime import datetime

DB_PATH = "db/restaurant.db"

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            phone TEXT,
            item TEXT,
            qty INTEGER,
            price REAL,
            total REAL,
            order_time TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_order(customer_name, phone, bill_items):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    order_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for item, qty, price, total in bill_items:
        cursor.execute('''
            INSERT INTO sales (customer_name, phone, item, qty, price, total, order_time)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (customer_name, phone, item, qty, price, total, order_time))

    conn.commit()
    conn.close()

# ---------- MAIN APP ----------
class RestaurantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Billing System")

        # Customer details
        customer_frame = tk.Frame(root)
        customer_frame.pack(pady=5)

        tk.Label(customer_frame, text="Customer Name:").grid(row=0, column=0)
        self.customer_name = tk.Entry(customer_frame)
        self.customer_name.grid(row=0, column=1, padx=5)

        tk.Label(customer_frame, text="Phone:").grid(row=0, column=2)
        self.customer_phone = tk.Entry(customer_frame)
        self.customer_phone.grid(row=0, column=3, padx=5)

        # Menu items
        self.menu_items = {
            "Pizza": 200,
            "Burger": 100,
            "Pasta": 150,
            "Coffee": 80
        }

        self.item_var = tk.StringVar()
        self.qty_var = tk.IntVar(value=1)

        menu_frame = tk.Frame(root)
        menu_frame.pack(pady=5)

        tk.Label(menu_frame, text="Select Item:").grid(row=0, column=0)
        self.item_cb = ttk.Combobox(menu_frame, textvariable=self.item_var, values=list(self.menu_items.keys()))
        self.item_cb.grid(row=0, column=1, padx=5)

        tk.Label(menu_frame, text="Quantity:").grid(row=0, column=2)
        tk.Entry(menu_frame, textvariable=self.qty_var, width=5).grid(row=0, column=3, padx=5)

        tk.Button(menu_frame, text="Add Item", command=self.add_item).grid(row=0, column=4, padx=5)

        # Bill area
        self.tree = ttk.Treeview(root, columns=("Item", "Qty", "Price", "Total"), show="headings")
        self.tree.heading("Item", text="Item")
        self.tree.heading("Qty", text="Qty")
        self.tree.heading("Price", text="Price")
        self.tree.heading("Total", text="Total")
        self.tree.pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Generate Bill", command=self.generate_bill).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="View Sales Report", command=self.show_report).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Export Bill as PDF", command=self.export_pdf).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Export Sales CSV", command=self.export_csv).grid(row=0, column=3, padx=5)

    # ---------- FUNCTIONS ----------
    def add_item(self):
        item = self.item_var.get()
        qty = self.qty_var.get()

        if item not in self.menu_items:
            messagebox.showerror("Error", "Please select a valid item.")
            return

        price = self.menu_items[item]
        total = qty * price
        self.tree.insert("", "end", values=(item, qty, price, total))

    def generate_bill(self):
        customer = self.customer_name.get()
        phone = self.customer_phone.get()

        if not customer or not phone:
            messagebox.showerror("Error", "Enter customer name and phone.")
            return

        bill_items = []
        for row in self.tree.get_children():
            bill_items.append(self.tree.item(row)["values"])

        if not bill_items:
            messagebox.showerror("Error", "No items in bill.")
            return

        save_order(customer, phone, bill_items)
        messagebox.showinfo("Success", "Bill saved successfully!")

        self.tree.delete(*self.tree.get_children())
        self.customer_name.delete(0, tk.END)
        self.customer_phone.delete(0, tk.END)

    def show_report(self):
        report_win = tk.Toplevel(self.root)
        report_win.title("Sales Report")

        tree = ttk.Treeview(report_win, columns=("ID", "Name", "Phone", "Item", "Qty", "Price", "Total", "Time"), show="headings")
        for col in ("ID", "Name", "Phone", "Item", "Qty", "Price", "Total", "Time"):
            tree.heading(col, text=col)
        tree.pack(fill="both", expand=True)

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sales")
        rows = cursor.fetchall()
        conn.close()

        for row in rows:
            tree.insert("", "end", values=row)

    def export_pdf(self):
        customer = self.customer_name.get()
        phone = self.customer_phone.get()

        if not customer or not phone:
            messagebox.showerror("Error", "Enter customer details before exporting.")
            return

        bill_items = []
        for row in self.tree.get_children():
            bill_items.append(self.tree.item(row)["values"])

        if not bill_items:
            messagebox.showerror("Error", "No items to export.")
            return

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, txt="Restaurant Bill", ln=True, align="C")
        pdf.cell(200, 10, txt=f"Customer: {customer} | Phone: {phone}", ln=True, align="L")
        pdf.cell(200, 10, txt=f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="L")
        pdf.ln(10)

        pdf.cell(50, 10, "Item", 1)
        pdf.cell(30, 10, "Qty", 1)
        pdf.cell(40, 10, "Price", 1)
        pdf.cell(40, 10, "Total", 1)
        pdf.ln()

        for item, qty, price, total in bill_items:
            pdf.cell(50, 10, str(item), 1)
            pdf.cell(30, 10, str(qty), 1)
            pdf.cell(40, 10, str(price), 1)
            pdf.cell(40, 10, str(total), 1)
            pdf.ln()

        total_amount = sum([x[3] for x in bill_items])
        pdf.cell(160, 10, "Grand Total", 1)
        pdf.cell(40, 10, str(total_amount), 1)

        file = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
        if file:
            pdf.output(file)
            messagebox.showinfo("Success", f"Bill exported as {file}")

    def export_csv(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM sales")
        rows = cursor.fetchall()
        conn.close()

        file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if file:
            with open(file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Customer Name", "Phone", "Item", "Qty", "Price", "Total", "Order Time"])
                writer.writerows(rows)
            messagebox.showinfo("Success", f"Sales exported to {file}")

# ---------- RUN APP ----------
if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = RestaurantApp(root)
    root.mainloop()



