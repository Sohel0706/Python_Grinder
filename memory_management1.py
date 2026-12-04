a = (1, 2, 3)
b = (1, 2, 3)
c = a
 
print(a == b)  # True
print(a is b)  # True
print(a is c)  # True
print(hash(a))
print(hash(b))
print(hash(c)) # Three trues because the hash values are equal

a = [1, 2, 3]
b = [1, 2, 3]
c = a
# print(hash(a)) TypeError: unhashable type: 'list'
# print(hash(b))
# print(hash(c))
 
print(a == b)  # True 
print(a is b) # False
print(a is c) # True