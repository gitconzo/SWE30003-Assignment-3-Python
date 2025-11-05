class OrderItem:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price

    @property
    def line_total(self):
        return self.quantity * self.price
