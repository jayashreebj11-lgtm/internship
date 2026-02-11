class ShoppingCart:
    
    def __init__(self, items):
        self.items = list(items)

    def __getitem__(self, index):
        return self.items[index]

    def __setitem__(self, index, value):
        self.items[index] = value

    def __repr__(self):
        return f"ShoppingCart({self.items})"

cart = ShoppingCart(["Laptop", "Phone", "Headphones"])

print("Item at index 0:", cart[0])

cart[1] = "Smart Watch"

print("Updated Cart:", cart)
