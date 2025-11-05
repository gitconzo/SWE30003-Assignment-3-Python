class Payment:
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount
        self.status = 'PENDING'

    def process(self):
        # fake successful payment
        self.status = 'SUCCESS'
