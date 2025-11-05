class Product:
    def __init__(self, product_id, name, price, quantity, category=None):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def is_available(self, qty):
        return self.quantity >= qty

    def decrease_stock(self, qty):
        self.quantity -= qty
