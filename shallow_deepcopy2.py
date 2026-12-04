import copy

class MyClass:

    def __init__(self, numbers):
        self.numbers = numbers

    def __repr__(self):
        return str(self.numbers)

    def shallow_copy(self): # Copies the top level object, nested objects are referenced
        shallow_obj = copy.copy(self.numbers)
        print(f"Shallow copy object : {shallow_obj}")

    def deep_copy(self): # Copies the full object recursively, nested objects are newly created
        deep_obj = copy.deepcopy(self)
        print(f"Deep copy object : {deep_obj}")

    def update_numbers(self, numb):
        self.numbers[0].append(numb)

obj1 = MyClass([[1, 2], [3, 4]])
print(f"Original object : {obj1}")
obj1.update_numbers(100)
obj_shallow = obj1.shallow_copy()
obj_deep = obj1.deep_copy()