# repositories/customer_repository.py
from db import get_db_connection

class CustomerRepository:
    def create(self, name, email, password_hash, address=None):
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO customers (name, email, password, address) VALUES (?, ?, ?, ?)',
            (name, email, password_hash, address)
        )
        conn.commit()
        customer_id = cur.lastrowid
        conn.close()
        return customer_id

    def find_by_email(self, email):
        conn = get_db_connection()
        row = conn.execute(
            'SELECT * FROM customers WHERE email = ?',
            (email,)
        ).fetchone()
        conn.close()
        return row

    def find_by_id(self, customer_id):
        conn = get_db_connection()
        row = conn.execute(
            'SELECT * FROM customers WHERE id = ?',
            (customer_id,)
        ).fetchone()
        conn.close()
        return row

customer_repository = CustomerRepository()
