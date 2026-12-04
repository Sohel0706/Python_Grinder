from dataclasses import dataclass

@dataclass
class Employee:
    empid: int
    name: str
    salary: int

emp1 = Employee(101, "Salman", 60000)
emp2 = Employee(102, "Rakesh", 500000)

print(emp1.__str__())
print(emp2)

# dataclass is a decorator which reduces boilerplate code by automatically inheriting
# methods like __str__(), __repr__(), __eq__()
