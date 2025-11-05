from db import get_db_connection

def save_order(order):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO orders (customer_id, date, status, total) VALUES (?, ?, ?, ?)',
        (order.customer_id, order.date.isoformat(), order.status, order.total)
    )
    order_id = cur.lastrowid
    for item in order.items:
        cur.execute(
            'INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)',
            (order_id, item.product_id, item.quantity, item.price)
        )
        # stock decrement
        cur.execute(
            'UPDATE products SET quantity = quantity - ? WHERE id = ?',
            (item.quantity, item.product_id)
        )
    conn.commit()
    conn.close()
    return order_id
