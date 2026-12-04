x = 1,
print(x, type(x))

x = 1, 2, 3
print(x, type(x))

x = (1)
print(x, type(x))

x = {1, 2, 3, 4, 5}
print(x, type(x))

x = {}
print(x, type(x))

x = (1, 2, 3)
print(x, type(x))

x = (1, 2, 3, {1, 2, 3})
print(x, type(x))

x = (1, 2, 3, {"a" : 100, "b" : 200})
# We can put mutable datatype inside immutable datatype
print(x, type(x))
print("+++++++++++++++++++++++++++")
x[3].update({"c" : 50000})
x[3]["d"] = 30000
print(x, type(x))

x = {"a" : (1, 2, 3), "b" : (4, 5, 6)}
print(x, type(x))

# x = {1, 2, 3, {"a" : 100, "b" : 200}}
# But we cannot put mutable datatype inside a set because the element is not hashable.
# All elements in a set must be hashable for a set to properly work.
# print(x, type(x))
# The keys in a dictionary must also be hashable. 
# Thus mutable datatype e.g. list cannot be used as a dictionary key