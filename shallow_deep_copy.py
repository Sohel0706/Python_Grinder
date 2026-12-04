import copy

class Car:

    def __init__(self, brand, colors):
        self.brand = brand
        self.colors = colors

    def __repr__(self):
        output = "Brand : {0} | Colors : {1}".format(self.brand, self.colors)
        return output


honda_colors = ["Red", "Blue"]
honda_obj = Car("Honda", honda_colors)
print("Original honda obj : ", honda_obj)

honda_deep = copy.deepcopy(honda_obj)
honda_shallow = copy.copy(honda_obj)

honda_obj.colors.append("Green")
print("Obj after adding color : ", honda_obj)

print("Honda shallow : ", honda_shallow)

print("Honda deep : ", honda_deep)



