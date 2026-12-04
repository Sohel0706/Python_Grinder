class Person:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.phone_number == other.phone_number

    def __repr__(self):
        return f"<Name = {self.name}><Number = {self.phone_number}>"
    
    def __hash__(self):
        return hash((self.name, self.phone_number)) 
    # If __eq__ is defined without defining __hash__ we get error
    # because without __hash_ the object cannot be used as a dictionary key.
    # because on defining __eq__ has is set to None automatically making the object unhashable.



obj1 = Person("Sohel", 88888)
obj2 = Person("Salman", 44444)
obj3 = Person("Sohel", 88888)


d = dict()
d[obj1] = "xyz"
d[obj2] = "pqr"
d[obj3] = "abc" # obj1 and obj3 will be equal since we have used __eq__ along with __hash__

print(f"Id obj1 = {id(obj1)}\nId obj2 = {id(obj2)}\nId obj3 = {id(obj3)}")
print(f"Hash obj1 = {hash(obj1)}\nHash obj2 = {hash(obj2)}\nHash obj3 = {hash(obj3)}")
# Hash value of obj1 and obj3 are equal, thus they are treated as the same key in the dictionary
print(d)
print("=========================================================================")
class Vehicle:
    def __init__(self, brand, model, versions):
        self.brand = brand
        self.model = model
        self.versions = versions

    def __repr__(self):
        return f"{self.brand}-{self.model}-{self.versions}"

v1 = Vehicle("Mercedes", "Benz", [1.0, 2.0, 3.0])
v2 = Vehicle("Audi", "R8", [1.5, 2.5, 3.5]) # Even if list is used inside object it is hashable.
v3 = Vehicle("Mercedes", "Benz", [1.0, 2.0, 3.0]) # Hash value of v3 is different from v1 although they contain the same information

dd = dict()

dd[v1] = "abc"
dd[v2] = "def"
dd[v3] = "ghi"
print(f"Id v1 = {id(v1)}\nId v2 = {id(v2)}\nId v3 = {id(v3)}")
print(f"Hash v1 = {hash(v1)}\nHash v2 = {hash(v2)}\nHash v3 = {hash(v3)}")
print(dd)