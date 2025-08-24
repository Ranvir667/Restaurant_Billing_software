from db import get_connection

def generate_report():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT item, SUM(qty), SUM(total) FROM sales GROUP BY item")
    rows = cursor.fetchall()
    conn.close()

    print("\n--- SALES REPORT ---")
    for row in rows:
        print(f"{row[0]} | Quantity Sold: {row[1]} | Total: ₹{row[2]}")
