class A:
    def sum(a, b):
        return a + b

class B:
    def sum(a, b, c):
        return a + b + c

class C(A, B):
    pass

obj_C = C()
print(obj_C.sum(10, 11, 12)) # Since it follows the MRO 
# the method can't be overloaded through inheritance.