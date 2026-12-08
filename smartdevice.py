from abc import ABC, abstractmethod

classSmartDevice(ABC):
    def __init__(self, name):
        self.name = name
        self._is_on = False

        @abstractmethod
        def turn_on(self):
            pass

        def display_info(self):
            print(f"Device: {self.name}")

class SmartLight(SmartDevice):
    def __init__(self, name, brightness):
        super(). __init__(name)
        self.brightness = brightness

    def turn_on(self):
        self._is_on = True
        print(f"{self.name} is lighting the room")

    def turn_off(self):
        self._is_on = False
        print(f"{self.name} has been switched off")


    def get_status(self):
        if self._is_on:
            return f"ON - Brightness: {self.brightness}"
        else:
            return "OFF"

    def change_brightness(self, brightness):
        if 0 <= brightness >= 100:
            self.brightness = brightness
            print("Brightness updated")
        else:
            print("Brightness must be between 0 and 100")
                    

class SmartAC(SmartDevice):
    def __init__(self, name, temperature):
        super().__init__(name)
        self.temperature = temperature

    def turn_on(self):
        self._is_on = True
        print(f"{self.name} has started cooling the room")

    def turn_off(self):
        self._is_on = False
        print(f"{self.name} has been switched off")


    def get_status(self):
        if self._is_on:
            return f"ON - Temperature: {self.temperature}C"
        else:
            return "OFF"    

    def set_temperature(self, temperature):
        if 16 <= temperature >= 30:
            self.temperature = temperature
            print("Temperature updated")
        else:
            print("Temperature must be between 16 to 30C")            


light = SmartLight("Bedroom Light", 75)
ac = SmartAC("Living Room AC", 16)

light.turn_on()
light.display_info()
print(light.get_status())

light.change_brightness(13)
print(light.get_status())

ac.turn_on()
ac.display_info()
print(ac.get_status())

ac.set_temperature(25)
print(ac.get_status())

ac.turn_off()































































































