class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rectangle1 = Rectangle( 10, 5)
rectangle2 = Rectangle( 9, 8)

print(rectangle2.calculate_area())
print