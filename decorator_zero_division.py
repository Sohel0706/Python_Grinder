def deco(func):

    def inner(numerator, denominator):
        if denominator == 0:
            return "Zero division exception"
        else:
            return func(numerator, denominator)
        
    return inner

@deco
def func(x, y):
    return x / y

print(func(10, 0))
print(int(func(15, 3)))
print(int(func(10, 3))) #converts double to int and removes digits after .