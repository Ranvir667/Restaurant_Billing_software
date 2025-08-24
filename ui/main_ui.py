import streamlit as st
import pandas as pd
import json
from util.calculator import calculate_bill
from util.db_utils import save_order, get_sales_report

MENU_FILE = "data/menu.csv"
BILLS_FILE = "data/sample_bills.json"
SALES_FILE = "data/sales_report.csv"

def run_ui():
    menu_df = pd.read_csv(MENU_FILE)

    st.sidebar.header("📋 Menu")
    st.sidebar.dataframe(menu_df)

    st.subheader("🛒 Place Your Order")
    order = {}
    for _, row in menu_df.iterrows():
        qty = st.number_input(f"{row['Item']} (₹{row['Price']})", min_value=0, step=1)
        if qty > 0:
            order[row['Item']] = {"price": row['Price'], "qty": qty}

    gst = st.checkbox("Apply GST (5%)", value=True)
    discount = st.slider("Discount (%)", 0, 30, 0)

    if st.button("Generate Bill"):
        if order:
            bill, total = calculate_bill(order, gst=gst, discount=discount)
            st.json(bill)

            # Save bill
            with open(BILLS_FILE, "a") as f:
                f.write(json.dumps(bill) + "\n")

            save_order(bill)
            st.success(f"✅ Order saved! Final Total: ₹{total}")
        else:
            st.warning("⚠️ Please select at least one item!")

    st.subheader("📊 Sales Report")
    if st.button("Show Sales Report"):
        sales_df = get_sales_report()
        st.dataframe(sales_df)
        sales_df.to_csv(SALES_FILE, index=False)
