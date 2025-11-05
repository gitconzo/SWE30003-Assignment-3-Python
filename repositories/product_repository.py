from db import get_db_connection
from models.product import Product

def get_all_available():
    conn = get_db_connection()
    rows = conn.execute(
        'SELECT * FROM products WHERE quantity > 0'
    ).fetchall()
    conn.close()
    return [Product(r['id'], r['name'], r['price'], r['quantity'], r['category']) for r in rows]

def get_by_id(product_id):
    conn = get_db_connection()
    r = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,)).fetchone()
    conn.close()
    if not r:
        return None
    return Product(r['id'], r['name'], r['price'], r['quantity'], r['category'])
