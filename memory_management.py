import sys
a = [100, 200]
print(sys.getrefcount(a))
b = a
print(sys.getrefcount(a))
a = b
print(sys.getrefcount(a))
a = [500]
print(sys.getrefcount(a))