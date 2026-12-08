a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b) # FLOOR DIVISION
print(a ** b) # EXPONENT (10 raised to the power of 3)
print(a % b) # MODULUS

# ASSIGNMENT OPERATORS
x = 10
x+=5
x-=5
x*=5
x/=5

# COMPARISON OPERATORS
print(10 == 10)
print(10 !== 5)
print(10 > 5)
print(10 < 5)
print(10>= 10)
print(10 <= 5)

# LOGICAL OPERATORS
age = 20
student = True

print(age >= 18 and student)
print(age >= 18 or student)
print(not student)

# IDENTITY OPERATORS
a = [1, 2]
b = a
c = [1, 2]

print(a is b)
print(a is c)
print(a is not c)

# MEMBERSHIP OPERATORS
fruits = ['Apple', "Mango", "Orange" ]
print("Apple" in fruits)
print