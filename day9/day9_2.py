class Mobile:
    
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Mobile):
            return NotImplemented
        return self.brand == other.brand and self.model == other.model

    def __repr__(self):
        return f"Mobile(brand='{self.brand}', model='{self.model}', price={self.price})"


mobile1 = Mobile("Apple", "iPhone 15", 80000)
mobile2 = Mobile("Apple", "iPhone 15", 85000)
mobile3 = Mobile("Samsung", "Galaxy S23", 75000)

print("mobile1 == mobile2:", mobile1 == mobile2)  
print("mobile1 == mobile3:", mobile1 == mobile3) 
print("mobile2 == mobile3:", mobile2 == mobile3)  
