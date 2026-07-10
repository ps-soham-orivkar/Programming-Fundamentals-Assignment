class User:

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name


class Customer(User):

    def __init__(self, user_id, name):
        super().__init__(user_id, name)

    def display_customer(self):
        print(f"Customer ID : {self.user_id}")
        print(f"Customer Name : {self.name}")