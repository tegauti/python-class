from abc import ABC, abstractmethod

class RentalVehicle(ABC):
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    @abstractmethod
    def calculate_rental_cost(self):
        pass

    @abstractmethod
    def get_vehicle_info(self):
        pass

    @abstractmethod
    def get_rental_rules(self):
        pass

from rental_vehicle import RentalVehicle

class CarRental(RentalVehicle):
    def __init__(self, name, duration, seats):
        super().__init__