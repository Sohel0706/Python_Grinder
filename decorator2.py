def deco(func):
    def inner(x, y):
        if y == 0:
            return "Denominator is zero. Cant divide."
        else:
            return func(x, y)
    return inner

@deco
def divide(x, y):
    return x / y


print(divide(5, 0))
print(divide(10, 2))
print(divide(11, 0))