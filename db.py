# db.py
import sqlite3

DB_PATH = 'store.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    # customers table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            address TEXT
        )
    ''')

    # products table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            category TEXT
        )
    ''')

    # orders table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            date TEXT NOT NULL,
            status TEXT NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    ''')

    # order_items table
    conn.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY (order_id) REFERENCES orders (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')

    # seed products if empty
    cur = conn.execute('SELECT COUNT(*) AS c FROM products')
    if cur.fetchone()['c'] == 0:
        conn.execute("INSERT INTO products (name, price, quantity, category) VALUES ('Milk', 2.5, 100, 'Dairy')")
        conn.execute("INSERT INTO products (name, price, quantity, category) VALUES ('Bread', 3.0, 50, 'Bakery')")
        conn.execute("INSERT INTO products (name, price, quantity, category) VALUES ('Chips', 3.5, 40, 'Snacks')")

    conn.commit()
    conn.close()
