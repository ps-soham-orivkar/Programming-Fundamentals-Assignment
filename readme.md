# 🛒 Online Shopping Mart

## Project Overview

The **Online Shopping Mart** is a console-based application developed in **Python** using **Object-Oriented Programming (OOP)** concepts. It simulates a basic online shopping experience where customers can browse products, add products to a shopping cart, remove products, view their cart, and complete the purchase by generating a bill.

This project was developed to demonstrate the implementation of core OOP principles, including **Classes & Objects, Functions, Encapsulation, and Inheritance**.

---

# Features

* View available products
* Add products to the shopping cart
* Remove products from the shopping cart
* View all items in the cart
* Calculate the total bill
* Checkout and generate a bill
* Menu-driven console interface

---

# Technologies Used

* Python 3
* Object-Oriented Programming (OOP)

---

# Project Structure

```
OnlineShoppingMart/
│
├── main.py
├── product.py
├── user.py
├── cart.py
├── order.py
├── shopping_mart.py
├── README.md
└── .gitignore
```

---

# OOP Concepts Used

## 1. Classes and Objects

The project consists of the following classes:

* Product
* User
* Customer
* Cart
* Order
* ShoppingMart

Example:

```python
customer = Customer(1, "Rahul")
cart = Cart()
mart = ShoppingMart()
```

---

## 2. Functions

The project contains several functions that perform different operations.

Examples:

```python
load_products()
display_products()
find_product()
add_product()
remove_product()
view_cart()
calculate_total()
generate_bill()
```

These functions help organize the program into smaller, reusable parts.

---

## 3. Encapsulation

The **Product** class uses private attributes to protect data.

Example:

```python
class Product:

    def __init__(self, product_id, name, price):
        self.__product_id = product_id
        self.__name = name
        self.__price = price
```

The private variables are accessed using getter and setter methods.

Example:

```python
product.get_name()
product.get_price()
product.set_price(60000)
```

This ensures that product information cannot be modified directly from outside the class.

---

## 4. Inheritance

The **Customer** class inherits from the **User** class.

Example:

```python
class User:

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name


class Customer(User):

    def __init__(self, user_id, name):
        super().__init__(user_id, name)
```

Inheritance allows the Customer class to reuse the properties of the User class.

---

# Example Products

| Product ID | Product Name | Price   |
| ---------- | ------------ | ------- |
| 101        | Laptop       | ₹55,000 |
| 102        | Smartphone   | ₹25,000 |
| 103        | Headphones   | ₹2,000  |
| 104        | Keyboard     | ₹1,200  |
| 105        | Mouse        | ₹800    |

---

# How to Run the Project

## Step 1

Clone the repository.

```bash
git clone https://github.com/your-username/OnlineShoppingMart.git
```

## Step 2

Open the project folder.

```bash
cd OnlineShoppingMart
```

## Step 3

Run the application.

```bash
python main.py
```

---

# Sample Menu

```
======================================
      WELCOME TO ONLINE SHOPPING MART
======================================

Enter your name: Soham

========== MENU ==========
1. View Products
2. Add Product to Cart
3. Remove Product from Cart
4. View Cart
5. Checkout
6. Exit
```

---

# Example Execution

### View Products

```
========== Available Products ==========

101 | Laptop | ₹55000
102 | Smartphone | ₹25000
103 | Headphones | ₹2000
104 | Keyboard | ₹1200
105 | Mouse | ₹800
```

---

### Add Product to Cart

```
Enter Product ID: 101

Laptop added to cart.
```

---

### View Cart

```
----- Shopping Cart -----

101 | Laptop | ₹55000
105 | Mouse | ₹800

--------------------------
Total : ₹55800
```

---

### Remove Product

```
Enter Product ID to remove: 105

Product removed.
```

---

### Checkout

```
========== BILL ==========

Customer ID : 1
Customer Name : Rahul

Purchased Products

101 | Laptop | ₹55000

--------------------------
Grand Total : ₹55000

Thank You For Shopping!
```

---

# Expected Output

```
======================================
      WELCOME TO ONLINE SHOPPING MART
======================================

Enter your name: Soham

========== MENU ==========
1. View Products
2. Add Product to Cart
3. Remove Product from Cart
4. View Cart
5. Checkout
6. Exit

Enter your choice: 1

========== Available Products ==========

101 | Laptop | ₹55000
102 | Smartphone | ₹25000
103 | Headphones | ₹2000
104 | Keyboard | ₹1200
105 | Mouse | ₹800

Enter your choice: 2

Enter Product ID: 103

Headphones added to cart.

Enter your choice: 4

----- Shopping Cart -----

103 | Headphones | ₹2000

--------------------------
Total : ₹2000

Enter your choice: 5

========== BILL ==========

Customer ID : 1
Customer Name : Soham

Purchased Products

103 | Headphones | ₹2000

--------------------------
Grand Total : ₹2000

Thank You For Shopping!
```

---

# Future Enhancements

* Product quantity selection
* Product search
* Login and registration
* Discount coupons
* Online payment simulation
* Save orders using file handling
* Database integration
* Admin panel for product management

---

# Conclusion

The **Online Shopping Mart** project demonstrates the practical use of Object-Oriented Programming concepts in Python. It provides a simple shopping workflow while showcasing the use of classes, objects, functions, encapsulation, and inheritance in a clean and organized manner.

---

# Author

**Name:** Soham Orivkar

**GitHub:** https://github.com/ps-soham-orivkar
