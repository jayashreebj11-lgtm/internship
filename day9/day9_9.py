class Employee:
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __gt__(self, other):
        if not isinstance(other, Employee):
            return NotImplemented
        return self.salary > other.salary

    def __lt__(self, other):
        if not isinstance(other, Employee):
            return NotImplemented
        return self.salary < other.salary

    def __repr__(self):
        return f"Employee(name='{self.name}', salary={self.salary})"

e1 = Employee("Rahul", 50000)
e2 = Employee("Anita", 70000)

print("e1 > e2:", e1 > e2)
print("e1 < e2:", e1 < e2)
