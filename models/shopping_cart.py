from .cart_item import CartItem

class ShoppingCart:
    def __init__(self):
        self.items = []  # list[CartItem]

    def add_item(self, product, qty):
        for item in self.items:
            if item.product.product_id == product.product_id:
                item.quantity += qty
                return
        self.items.append(CartItem(product, qty))

    def remove_item(self, product_id):
        self.items = [i for i in self.items if i.product.product_id != product_id]

    def total(self):
        return sum(i.subtotal for i in self.items)

    def is_empty(self):
        return len(self.items) == 0
