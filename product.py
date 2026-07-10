class Product:

    def __init__(self, product_id, name, price):
        self.__product_id = product_id
        self.__name = name
        self.__price = price

    # Getters
    def get_product_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    # Setter
    def set_price(self, price):
        self.__price = price

    def display_product(self):
        print(
            f"{self.__product_id} | {self.__name} | ₹{self.__price}"
        )