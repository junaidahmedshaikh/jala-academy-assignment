"""

Problem Title: Real-World Inheritance: Vehicle Hierarchy
"""


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print("Vehicle starts moving.")

    def stop(self):
        print("Vehicle stops moving.")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def start(self):
        super().start()
        print("Car is starting its engine.")

    def stop(self):
        super().stop()
        print("Car is stopping its engine.")


class ElectricCar(Car):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity

    def start(self):
        super().start()
        print("ElectricCar is powering up its electric motor silently.")

    def stop(self):
        super().stop()
        print("ElectricCar is applying regenerative braking to stop.")


if __name__ == "__main__":
    print("--- Creating an Electric Car ---")
    my_ev = ElectricCar("Tesla", "Model S", "100 kWh")
    print(f"Brand: {my_ev.brand}, Model: {my_ev.model}, Battery: {my_ev.battery_capacity}")

    print("\n--- Testing Methods ---")
    my_ev.start()
    print()
    my_ev.stop()
