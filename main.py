from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
import hashlib
from datetime import datetime

from db import init_db, get_db_connection

# domain / model layer
from models.catalogue import Catalogue
from models.shopping_cart import ShoppingCart
from models.checkout import Checkout

# repositories
from repositories.customer_repository import customer_repository
from repositories.order_repository import save_order
from repositories.product_repository import (
    get_all_available,
    get_by_id as get_product_by_id
)

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# init database
init_db()


# helpers for cart --> session
def load_cart_from_session():
    raw = session.get('cart', {})
    cart = ShoppingCart()
    for pid, qty in raw.items():
        product = get_product_by_id(int(pid))
        if product:
            cart.add_item(product, qty)
    return cart


def save_cart_to_session(cart: ShoppingCart):
    raw = {}
    for item in cart.items:
        raw[str(item.product.product_id)] = item.quantity
    session['cart'] = raw


# customer register / login
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        password_plain = request.form['password']
        address = request.form.get('address', '')

        if not name or not email or not password_plain:
            flash('All fields required')
            return redirect(url_for('register'))

        password_hash = hashlib.sha256(password_plain.encode()).hexdigest()

        try:
            customer_repository.create(name, email, password_hash, address)
            flash('Registered successfully')
            return redirect(url_for('login'))
        except Exception:
            flash('Email already exists')

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip()
        password_plain = request.form['password']
        password_hash = hashlib.sha256(password_plain.encode()).hexdigest()

        user_row = customer_repository.find_by_email(email)
        if user_row and user_row['password'] == password_hash:
            session['user_id'] = user_row['id']
            session['user_name'] = user_row['name']
            flash('Logged in')
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# catalogue / home page
@app.route('/')
def index():
    products = get_all_available()
    return render_template('index.html', products=products)


# cart
@app.route('/add_to_cart/', methods=['POST'])
def add_to_cart_no_id():
    product_id = int(request.form['product_id'])
    qty = int(request.form.get('quantity', 1))

    cart = load_cart_from_session()
    product = get_product_by_id(product_id)

    if not product:
        flash('Product not found')
        return redirect(url_for('index'))

    if not product.is_available(qty):
        flash('Not enough stock')
        return redirect(url_for('index'))

    cart.add_item(product, qty)
    save_cart_to_session(cart)
    flash('Added to cart')
    return redirect(url_for('index'))


@app.route('/cart')
def cart_view():
    cart = load_cart_from_session()
    items = [{
        'product': ci.product,
        'quantity': ci.quantity,
        'subtotal': ci.subtotal
    } for ci in cart.items]
    return render_template('cart.html', items=items, total=cart.total())


@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    cart = load_cart_from_session()
    cart.remove_item(product_id)
    save_cart_to_session(cart)
    return redirect(url_for('cart_view'))


# checkout
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    cart = load_cart_from_session()

    if cart.is_empty():
        flash('Cart empty')
        return redirect(url_for('index'))

    if request.method == 'POST':
        customer_id = session.get('user_id')
        checkout_obj = Checkout(cart)
        order = checkout_obj.to_order(customer_id)
        order.status = 'Paid'

        order_id = save_order(order)
        session.pop('cart', None)
        flash(f'Order {order_id} placed successfully. Payment processed (fake).')
        return redirect(url_for('index'))

    return render_template('checkout.html')


# admin
@app.route('/admin/products', methods=['GET', 'POST'])
def admin_products():
    if session.get('user_id') != 1:
        flash('Admin only')
        return redirect(url_for('index'))

    conn = get_db_connection()
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        category = request.form['category']
        conn.execute(
            'INSERT INTO products (name, price, quantity, category) VALUES (?, ?, ?, ?)',
            (name, price, quantity, category)
        )
        conn.commit()
        flash('Product added')

    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('admin_products.html', products=products)


@app.route('/admin/report')
def admin_report():
    if session.get('user_id') != 1:
        flash('Admin only')
        return redirect(url_for('index'))
    conn = get_db_connection()
    sales = conn.execute('SELECT SUM(total) AS s FROM orders').fetchone()['s'] or 0
    conn.close()
    return render_template('report.html', sales=sales)


if __name__ == '__main__':
    app.run(debug=True)
