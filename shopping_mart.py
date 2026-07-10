from product import Product


class ShoppingMart:

    def __init__(self):
        self.products = []

    def load_products(self):

        self.products.append(Product(101, "Laptop", 55000))
        self.products.append(Product(102, "Smartphone", 25000))
        self.products.append(Product(103, "Headphones", 2000))
        self.products.append(Product(104, "Keyboard", 1200))
        self.products.append(Product(105, "Mouse", 800))

    def display_products(self):

        print("\n========== Available Products ==========\n")

        for product in self.products:
            product.display_product()

    def find_product(self, product_id):

        for product in self.products:

            if product.get_product_id() == product_id:
                return product

        return None