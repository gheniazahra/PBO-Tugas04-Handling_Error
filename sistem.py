class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors

    def honk(self):
        print("Beep! Beep!")

class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)
        self.load_capacity = load_capacity

    def load(self,weight):
        print(f"Loaded {weight} kg.")

def main():
    my_car = Car("Toyota", "Corolla", 4)
    my_truck = Truck("Ford", "F-150", 1000)

    my_car.drive()
    my_car.honk()

    my_truck.drive()
    my_truck.load(1200)

if __name__ == "__main__":
    main()