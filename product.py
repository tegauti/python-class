class product:
    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def display_info(self):
        print("=====Product Information=====")
        print(f"The product is called {self.name}, it belongs to the {self.category} category. It is ${self.price}. There is{self.quantity} in stock.")
    
    def calculate_total(self):
        total = self.price * self.quantity
        print(f"The total value of the product in stock is {total}")
    
    def apply_discount(self, discount):
        discounted_price = self.price - (discount/ 100)  * self.price)
        print(f"A discount of {discount}% has been added")
        print(f"Price of product is now {discounted_price}")
        print(f"Original price: {self.price}........Discounted price is {discounted_price}")

    def check_stock(self):
        if self.quantity > 0:
            print("Product is available")
        else:
            print("Out of stock")


name = input("Enter Product Name")
price = float(input("Enter Product Price"))
quantity = int(input("Enter Product Quantity"))
category = input("Enter Product Category")
discount = int(input("Enter Product Discount"))

product1 = Product(name, price, quantity, category)
product1.display_info()
product1.calculate_total()
product1.apply_discount()
product1.check_stock()
