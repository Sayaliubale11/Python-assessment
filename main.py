'''
Q1)
classProduct:
def__init__(self,name,price):
self.name=name
self.price=price

p1=Product("Laptop",50000)
print(p1.name)
```

a) Error

b) Laptop

c) Product

d) 50000



Answer: a) error


### Q2

Which keyword is used to define a class in Python?

a) object

b) class

c) def

d) self


Answer: b) class


### Q4

Which function is automatically called when an object of a class is created?

a) start()

b) create()

c) init()

d) `__init__()`


Answer: d) __init__()


### Q5

Which feature is used for pattern matching in Python 3.10+?

a) switch

b) if else

c) match case

d) select case

Answer: c) match case


### Q6

Write a **function** that calculates the **final price of a product including GST**.

GST Rules:

Electronics → 18%

Clothing → 5%

Books → 0%

Function format:

```
defcalculate_price(price,category):
```

Example:

```
Input: price = 1000, category = "electronics"
Output: 1180
'''


def calculate_price(price, category):
    category= category.lower()

    if category =="electronics":
        gst= 0.18
    elif category =="clothing":
        gst= 0.05
    elif category=="books":
        gst=0
    else:
        gst=0

    final_price=price+ (price*gst)
    return final_price

print(calculate_price(1000, "electronics"))



choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Viewing products...")
    case 2:
        print("Adding product to cart...")
    case 3:
        print("Proceeding to checkout...")
    case 4:
        print("Exiting the program...")
    case _:
        print("Invalid choice")
'''
Write a function that **counts total items in a shopping cart**.

Example:

```
cart= ["Laptop","Mouse","Keyboard"]
```

Output:

```
Total items in cart: 3
    
'''

def count_items(cart):
    total = len(cart)
    print("Total items in cart:", total)

cart = ["Laptop", "Mouse", "Keyboard"]
count_items(cart)

'''
# Mini E-commerce System

 must build a **menu-driven e-commerce system** using:

- Functions
- Classes & Objects
- Lists
- `match-case`
- Logical programming

# Part 1 — Product Class

Create a class called **Product** with the following attributes:

```
product_id
name
price
category
```

Create a method:

```
display_product()
```

Example output:

```
Product ID: 101
Name: Laptop
Price: 50000
Category: Electronics
```
'''

# Product Class

class Product:
    def __init__(self, pid, name, price, category):
        self.pid = pid
        self.name = name
        self.price = price
        self.category = category

    # Method to display product details
    def display_product(self):
        print(self.pid, self.name, self.price, self.category)



# Cart Class

class Cart:
    def __init__(self):
        self.products = []   # list to store cart products

    # Add product to cart
    def add_product(self, product):
        self.products.append(product)
        print(product.name, "added to cart")

    # View cart items
    def view_cart(self):
        print("\nItems in Cart:")
        for p in self.products:
            print(p.name, "-", p.price)



# GST Price Calculation Function

def calculate_final_price(price, category):

    if category.lower() == "electronics":
        gst = 0.18
    elif category.lower() == "clothing":
        gst = 0.05
    elif category.lower() == "books":
        gst = 0
    else:
        gst = 0

    return price + (price * gst)



# Cart Total + Discount Function

def calculate_cart_total(cart):

    total = 0

    # Calculate price with GST
    for product in cart.products:
        total += calculate_final_price(product.price, product.category)

    # Discount rules
    discount = 0
    if total > 50000:
        discount = 0.10
    elif total > 20000:
        discount = 0.05

    discount_amount = total * discount
    final_amount = total - discount_amount

    print("\nCart Total:", int(total))
    print("Discount Applied:", int(discount * 100), "%")
    print("Final Amount:", int(final_amount))



# Predefined Products (Part 6)

products = [
    Product(101, "Laptop", 50000, "Electronics"),
    Product(102, "Mobile", 20000, "Electronics"),
    Product(103, "Shirt", 1500, "Clothing"),
    Product(104, "Book", 500, "Books")
]



# Menu System using match-case

cart = Cart()

while True:

    print("\n------ MENU ------")
    print("1 View Products")
    print("2 Add Product to Cart")
    print("3 View Cart")
    print("4 Calculate Cart Total")
    print("5 Exit")

    choice = int(input("Enter Choice: "))

    match choice:

        # View products
        case 1:
            print("\nAvailable Products")
            for p in products:
                p.display_product()

        # Add product to cart
        case 2:
            pid = int(input("Enter Product ID: "))

            found = False
            for p in products:
                if p.pid == pid:
                    cart.add_product(p)
                    found = True

            if not found:
                print("Product not found")

        # View cart
        case 3:
            cart.view_cart()

        # Calculate cart total
        case 4:
            calculate_cart_total(cart)

        # Exit
        case 5:
            print("Exiting program...")
            break

        # Invalid choice
        case _:
            print("Invalid choice")