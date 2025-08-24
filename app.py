import streamlit as st
from ui.main_ui import run_ui

def main():
    st.set_page_config(page_title="Restaurant Billing System", layout="wide")
    st.title("🍽️ Restaurant Billing System")
    run_ui()

if __name__ == "__main__":
    main()
