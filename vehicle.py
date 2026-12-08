#Polymorphism without Inheritance
class Car:
    def move(self):
        print("The car is driving")

class Boat:
    def move(self):
        print("The boat is sailing")

car = Car()
boat = Boat()

car.move()
boat.move()


#Polymorphism with Inheritance
class Vehile:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

    def move(self):
        print("Car moves on land")    

car1 = Car()        
car1.move()
car1.drive()