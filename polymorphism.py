# Parent Class
class Vehicle:
    def move(self):
        pass  # to be overridden by child classes


# Child Class 1
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


# Child Class 2
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


# Child Class 3
class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Child Class 4
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚴")


# --- Example Usage ---
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()
