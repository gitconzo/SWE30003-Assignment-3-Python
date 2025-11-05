from .order import Order
from .order_item import OrderItem

class Checkout:
    def __init__(self, cart):
        self.cart = cart

    def to_order(self, customer_id):
        order = Order(customer_id=customer_id)
        for ci in self.cart.items:
            oi = OrderItem(
                product_id=ci.product.product_id,
                name=ci.product.name,
                quantity=ci.quantity,
                price=ci.product.price
            )
            order.add_item(oi)
        order.calculate_total()
        return order
