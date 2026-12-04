def deco(func):
    
    def inner(x, y):
        if y < 10:
            return func(x, y)
        else:
            return x * 10 / y
        
    return inner

@deco
def divide(x, y):
    return x / y

print(divide(10, 5))
print(divide(100, 15))

