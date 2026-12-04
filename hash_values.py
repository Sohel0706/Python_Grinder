a = [1, 2, 3]
b = [1, 2, 3]
c = a
print("For similar value list : ")
print(a == b) # True
print(a is b) # False
print(c is b) # False
print(id(a))
print(id(b))
print(id(c))

a = (1, 2, 3)
b = (1, 2, 3)
c = a
print("For similar value tuple : ")
print(a == b) # True
print(a is b) # True
print(c is b) # True
print(hash(a))
print(hash(b))
print(hash(c))

a = "abc"
b = "abc"
c = a
print("For similar value string : ")
print(a == b) # True
print(a is b) # True
print(c is b) # True
print(hash(a))
print(hash(b))
print(hash(c))

a = {1, 2, 3, 4, 5}
b = {1, 2, 3, 4, 5}
c = a
print("For similar value set")
print(a == b) # True
print(a is b) # False
print(c is b) # False
print(id(a))
print(id(b))
print(id(c))

a = {"a" : 1, "b" : 2, "c" : 3}
b = {"a" : 1, "b" : 2, "c" : 3}
c = a
print("For similar value dictionary")
print(a == b) # True
print(a is b) # False
print(c is b) # False
print(id(a))
print(id(b))
print(id(c))


