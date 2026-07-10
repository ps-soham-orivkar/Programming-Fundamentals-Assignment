class Order:

    def __init__(self, customer, cart):

        self.customer = customer
        self.cart = cart

    def generate_bill(self):

        print("\n========== BILL ==========")

        self.customer.display_customer()

        print("\nPurchased Products\n")

        total = 0

        for product in self.cart.products:
            product.display_product()
            total += product.get_price()

        print("--------------------------")
        print(f"Grand Total : ₹{total}")

        print("\nThank You For Shopping!")