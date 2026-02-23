class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"Product: {self.name}, Price: ₹{self.price}")

p1 = Product("Laptop", 75000)
p1.display()