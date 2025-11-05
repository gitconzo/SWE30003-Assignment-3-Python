# models/catalogue.py
from db import get_db_connection
from models.product import Product
from models.category import Category

class Catalogue:
    _instance = None

    def __init__(self):
        # name -> Category
        self.categories = {}
        self.products = []
        self._load_from_db()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = Catalogue()
        return cls._instance

    def _load_from_db(self):
        conn = get_db_connection()
        rows = conn.execute('SELECT * FROM products').fetchall()
        conn.close()

        for r in rows:
            product = Product(
                product_id=r['id'],
                name=r['name'],
                price=r['price'],
                quantity=r['quantity'],
                category=r['category']
            )
            self.products.append(product)

            if r['category']:
                cat_name = r['category']
                if cat_name not in self.categories:
                    self.categories[cat_name] = Category(cat_name)
                self.categories[cat_name].add_product(product)

    # display products
    def get_all_products(self):
        return self.products

    def get_categories(self):
        return list(self.categories.values())

    def get_products_by_category(self, category_name):
        cat = self.categories.get(category_name)
        if not cat:
            return []
        return cat.get_products()

    def search_products(self, query):
        q = query.lower()
        return [p for p in self.products if q in p.name.lower()]
