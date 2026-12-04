class Vehicle:
    def __init__(self, company):
        self.company = company

    def print_company(self):
        print("Company : ", self.company)

class Car(Vehicle):
    def __init__(self, company, model, year):
        super().__init__(company)
        self.model = model
        self.year = year

    def print_car(self):
        print(self.company, "-", self.model, "-", self.year)

car1 = Car("Honda", "Civic", 2016)
car1.print_car()
car1.print_company()
