class A:
    pass

class B(A):
    pass

class C(B, A): #order is also important
    pass

# class D(B, C): #order is also important : Gives TypeError : Cannot create consistent MRO
#     pass

class E(C, B):
    pass

print(C.__mro__)
print(E.__mro__)
# print(D.__mro__)

#C3 linearization first looks at the order then depth