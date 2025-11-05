# models/category.py
class Category:
    def __init__(self, name, description=''):
        self.name = name
        self.description = description
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def get_products(self):
        return self.products
