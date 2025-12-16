import sqlite3

conn = sqlite3.connect("inventory.db")
cur = conn.cursor()

# Suppliers
cur.execute("""
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT NOT NULL,
    phone TEXT
);
""")

# Products
cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL NOT NULL,
    stock INTEGER NOT NULL,
    supplier_id INTEGER,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
);
""")

# Customers
cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    phone TEXT,
    email TEXT
);
""")

# Invoices
cur.execute("""
CREATE TABLE IF NOT EXISTS invoices (
    invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    invoice_date TEXT DEFAULT CURRENT_DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
""")

# Invoice Items
cur.execute("""
CREATE TABLE IF NOT EXISTS invoice_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id INTEGER,
    product_id INTEGER,
    quantity INTEGER NOT NULL,
    total_price REAL NOT NULL,
    FOREIGN KEY (invoice_id) REFERENCES invoices(invoice_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

# Sample Data
cur.executescript("""
INSERT INTO suppliers (supplier_name, phone) VALUES
('ElectroHub', '9991112222'),
('TechTrade', '8885554444');

INSERT INTO products (product_name, category, price, stock, supplier_id) VALUES
('Keyboard', 'Accessories', 1500, 20, 1),
('Mouse', 'Accessories', 800, 15, 1),
('Monitor', 'Display', 12000, 5, 2),
('Laptop', 'Computers', 55000, 7, 2),
('USB Cable', 'Accessories', 200, 50, 1);

INSERT INTO customers (customer_name, phone, email) VALUES
('John Doe', '9876543210', 'john@example.com'),
('Mary Jane', '8765432109', 'mary@example.com');

INSERT INTO invoices (customer_id, invoice_date) VALUES
(1, '2025-01-10'),
(2, '2025-01-11');

INSERT INTO invoice_items (invoice_id, product_id, quantity, total_price) VALUES
(1, 1, 2, 3000),
(1, 2, 1, 800),
(2, 4, 1, 55000);
""")

conn.commit()
conn.close()

print("SQLite DB created successfully!")
