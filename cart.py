class Cart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.get_name()} added to cart.")

    def remove_product(self, product_id):

        for product in self.products:

            if product.get_product_id() == product_id:
                self.products.remove(product)
                print("Product removed.")
                return

        print("Product not found.")

    def view_cart(self):

        if len(self.products) == 0:
            print("\nCart is Empty\n")
            return

        print("\n----- Shopping Cart -----")

        total = 0

        for product in self.products:
            product.display_product()
            total += product.get_price()

        print("--------------------------")
        print(f"Total : ₹{total}")

    def calculate_total(self):

        total = 0

        for product in self.products:
            total += product.get_price()

        return total