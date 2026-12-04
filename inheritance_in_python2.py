class Person:
    def __init__(self, name):
        self.name = name

    def __repr__(self) -> dict:
        return {"Person" : self.name}

    def print_name(self):
        print(f"Person name : {self.name}")

class Company:
    def __init__(self, company):
        self.company = company

    def __repr__(self) -> dict:
        return self.company

    def print_company_name(self):
        print(f"Company name : {self.company}")

class Designation(Company):
    def __init__(self, company, designation):
        super().__init__(company)
        self.designation = designation

        def __repr__(self) -> dict:
            return {"Compnay": self.company, "Designation": self.designation}

class EmployeeWithDesignation(Person, Designation):
    def __init__(self, name, company, designation, salary):
        self.name = Person(name)
        self.designation = Designation(company, designation)
        self.salary = salary

    def __repr__(self) -> tuple:
        return self.name, self.designation, self.salary

    def check_mro(self):
        print(f"MRO of class EmployeeWithDesignation : {EmployeeWithDesignation.__mro__}")

emp_with_designation_obj = EmployeeWithDesignation("Sohel", "Forgeahead", "Software Engineer", "100000")
emp_with_designation_obj.check_mro()

emp_with_designation_obj = EmployeeWithDesignation("Rakesh", "Birlasoft", "Senior Software Engineer", "200000")
emp_with_designation_obj.check_mro()

print(emp_with_designation_obj)