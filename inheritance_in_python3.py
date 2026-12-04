class A:
    def process(self):
        print("A processed")

class B:
    pass

class C:
    pass

class D(C, B, A):
    pass

obj = D()
print(D.__mro__)
obj.process()