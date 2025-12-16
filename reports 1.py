import streamlit as st
import sqlite3
import pandas as pd

def get_conn():
    return sqlite3.connect("inventory.db")

st.title("📊 Smart Inventory & Billing - Reports (SQLite)")

menu = st.sidebar.selectbox(
    "Select Report",
    [
        "Low Stock Products (<10)",
        "Daily Sales Summary",
        "Top 5 Best-Selling Products",
        "Customer Purchase History"
    ]
)

conn = get_conn()

# -------------------- REPORT 1 ---------------------
if menu == "Low Stock Products (<10)":
    st.header("📉 Low Stock Products")

    df = pd.read_sql("""
        SELECT product_name, stock
        FROM products
        WHERE stock < 10;
    """, conn)

    st.dataframe(df)

# -------------------- REPORT 2 ---------------------
elif menu == "Daily Sales Summary":
    st.header("📅 Daily Sales Summary")

    df = pd.read_sql("""
        SELECT
            invoices.invoice_date,
            SUM(invoice_items.total_price) AS total_sales
        FROM invoices
        JOIN invoice_items ON invoices.invoice_id = invoice_items.invoice_id
        GROUP BY invoices.invoice_date
        ORDER BY invoices.invoice_date;
    """, conn)

    st.bar_chart(df.set_index("invoice_date"))
    st.dataframe(df)

# -------------------- REPORT 3 ---------------------
elif menu == "Top 5 Best-Selling Products":
    st.header("🔥 Top 5 Best-Selling Products")

    df = pd.read_sql("""
        SELECT
            p.product_name,
            SUM(i.quantity) AS total_sold
        FROM invoice_items i
        JOIN products p ON p.product_id = i.product_id
        GROUP BY p.product_name
        ORDER BY total_sold DESC
        LIMIT 5;
    """, conn)

    st.dataframe(df)

# -------------------- REPORT 4 ---------------------
elif menu == "Customer Purchase History":
    st.header("🧍 Customer Purchase History")

    customer_df = pd.read_sql("SELECT customer_id, customer_name FROM customers;", conn)

    customer_map = {
        row["customer_name"]: row["customer_id"]
        for _, row in customer_df.iterrows()
    }

    selected = st.selectbox("Select Customer", list(customer_map.keys()))
    cid = customer_map[selected]

    df = pd.read_sql(f"""
        SELECT 
            invoices.invoice_id,
            invoices.invoice_date,
            products.product_name,
            invoice_items.quantity,
            invoice_items.total_price
        FROM invoices
        JOIN invoice_items ON invoices.invoice_id = invoice_items.invoice_id
        JOIN products ON products.product_id = invoice_items.product_id
        WHERE invoices.customer_id = {cid}
        ORDER BY invoices.invoice_date;
    """, conn)

    st.dataframe(df)

conn.close()
