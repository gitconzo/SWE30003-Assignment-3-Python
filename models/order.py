from datetime import datetime

class Order:
    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.date = datetime.now()
        self.status = 'Created'
        self.items = []
        self.total = 0

    def add_item(self, order_item):
        self.items.append(order_item)

    def calculate_total(self):
        self.total = sum(i.line_total for i in self.items)
        return self.total
