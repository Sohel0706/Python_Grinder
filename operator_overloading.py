class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Following methods are called magic methods or dunder methods
    def __add__(self, other):
        return str(self.x + other.x) + "," + str(self.y + other.y)
    
    def __sub__(self, other):
        return str(self.x - other.x) + "," + str(self.y - other.y)
    
    def __mul__(self, other):
        return str(self.x * other.x) + "," + str(self.y * other.y)
    
    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        else:
            return False
        
    def __lt__(self, second):
        if self.x < second.x and self.y < second.y:
            return True
        else:
            return False
    
v1 = Vector(4, 9)
v2 = Vector(3, 2)
v3 = Vector(3, 2)
v4 = Vector(1, 1)
print(v1 + v2)
print(v1 - v2)
print(v1 * v2)
print(v1 == v2)
print(v1 < v2)
print(v2 == v3)
print(v4 < v3)