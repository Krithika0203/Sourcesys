class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}, Salary: ₹{self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def display(self):
        print(f"Manager: {self.name}, Salary: ₹{self.salary}, Dept: {self.department}")

emp1 = Employee("Arun", 30000)
mgr1 = Manager("Priya", 60000, "IT")

emp1.display()
mgr1.display()