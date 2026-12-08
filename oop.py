Class Student:
    name = "Fortune"
    age = 14

student1 = Student()
print(student1.name)
print(student1.age)    


Class Student:
    def__init__(self, name, age, course):
        self.name = name
        self.age = age
        self.cousre = course


    def intoduce(self):
        print(f"My nameis {self.name}")
        print(f"I am {self.age} yrs old")
        print(f"I am studying {self.course}")

name = input("Enter your name:")
age = int(input("Enter your age:"))
course = input("Enter your course:")


student1 = Student("Tega", 13, "Python")
student2 = Student("Fortune", 15, "Java")

print(student1.introduce())
print(student2.intoduce())


print(student1.name)
print(student2.course)


product.name = 