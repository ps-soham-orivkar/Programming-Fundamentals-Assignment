from shopping_mart import ShoppingMart
from cart import Cart
from user import Customer
from order import Order


def main():

    print("======================================")
    print("      WELCOME TO ONLINE SHOPPING MART")
    print("======================================")

    customer_name = input("Enter your name: ")

    customer = Customer(1, customer_name)

    mart = ShoppingMart()
    mart.load_products()

    cart = Cart()

    while True:

        print("\n========== MENU ==========")
        print("1. View Products")
        print("2. Add Product to Cart")
        print("3. Remove Product from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            mart.display_products()

        elif choice == "2":

            mart.display_products()

            product_id = int(input("Enter Product ID: "))

            product = mart.find_product(product_id)

            if product:
                cart.add_product(product)
            else:
                print("Invalid Product ID!")

        elif choice == "3":

            cart.view_cart()

            product_id = int(input("Enter Product ID to remove: "))

            cart.remove_product(product_id)

        elif choice == "4":

            cart.view_cart()

        elif choice == "5":

            if len(cart.products) == 0:
                print("Your cart is empty!")
            else:
                order = Order(customer, cart)
                order.generate_bill()
                break

        elif choice == "6":

            print("Thank you for visiting our store!")
            break

        else:

            print("Invalid Choice! Please try again.")


if __name__ == "__main__":
    main()