def deco(func):

    def inner(*args, **kwargs):
        print("We are inside inner now")
        return func(*args, **kwargs)
    
    return inner

@deco
def funct(x, y):
    return x * y

print(funct(5, 10))