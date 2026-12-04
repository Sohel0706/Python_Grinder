class CreateCar:

    car_count = 0

    def __init__(self, brand, model, seats = "Information missing"):
        CreateCar.car_count += 1
        self.brand = brand
        self.model = model
        self.seats = seats

    # Instance method
    def update_seats(self, seats = None):
        self.seats = seats
        return self
    
    def __str__(self):
        print("Calling __str__\n")
        return "=================\nBrand : {self.brand}\nModel : {self.model}\nSeats : {self.seats}\n================="

    def __repr__(self):
        print("Calling __repr__\n")
        return f"----------------\nBrand : {self.brand}\nModel : {self.model}\nSeats : {self.seats}\n----------------"

    @classmethod
    def print_car_count(cls):
        return cls.car_count

    @staticmethod
    def wheel_circumference(radius):
        return 2 * 3.14 * radius
    
swift = CreateCar("Suzuki", "Swift Dezire")
swift.update_seats(4)
mercedes = CreateCar("Mercedes", "Benz")
print(swift)
print(mercedes)
print(f"Number of car objects created : {CreateCar.print_car_count()}")
print(f"Circumference for radius = 2ft : {CreateCar.wheel_circumference(2)}ft")
print(str(swift)) # Explicitly calls __str__
print(repr(swift)) # Explicitly calls __repr__

