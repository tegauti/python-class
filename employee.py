class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Department: {self.department}")

    def work(self):
        print(f"{self.name} is working")

    def get_bonus(self):
        return self.salary * 0.05


class SoftwareEngineer(Employee):
    def __init__(self, name, salary, department, programmingLanguage):
        super().__init__(name, salary, department)
        self.programmingLanguage = programmingLanguage

    def skill(self):
        print(f"{self.name} codes in {self.programmimgLanguage}")

    def work(self):
        print(f"{self.name} is developing software")

    def get_bonus(self):
        return self.salary * 0.10    

class ProductManager(Employee):
    def __init__(self, name, salary, department, product):
        super().__init__(name, salary, department)
        self.product = product

    def plan_product(self):
        print(f"{self.name} is planning {self.product}")    

    def work(self):
        print(f"{self.name} is planning product features")

    def get_bonus(self):
        return self.salary * 0.15


swe1 = SOftwareEngineer("Tega", 500000, "Developer Tools", "Python")
swe2 = SoftwareEngineer("Fortune", 430000, "Delivery Engine", "Java")

print(swe1.get_bonus())
print(pm1.get_bonus())

pm1.plan_product()
pm1.display_info()
swe1.display_info()
swe2.display_info()

swe1.work()
swe1.skill()


#POLYMORPHISM WITH A FUNCTION, IT NEEDS OBJECTS AS THE PARAMETERS
def start.work(employee):
    employee.work()

swe1 = SOftwareEngineer("Tega", 500000, "Developer Tools", "Python")
swe2 = SoftwareEngineer("Fortune", 430000, "Delivery Engine", "Java")

#YOU PASS OBJECTS AS THE ARGUMENTS
start_work(swe1)