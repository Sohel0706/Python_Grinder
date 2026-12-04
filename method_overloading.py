def add(a, b=0):
    return a + b

print(add(5, 10))
print(add(5)) # This is method overloading 
# when same method can be used with different parameter signatures

def iterate(a, *b):
    sum = 0
    for x in b:
        sum += x
    sum += a
    return sum

print(iterate(10, 5, 2, 1))
print(iterate(10)) # This is also method overloading
