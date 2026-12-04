import functools
def decorator_with_args(arg1, arg2):
    def actual_decorator(func):
        @functools.wraps(func) #Preserves original function name and docstring
        def wrapper(*args, **kwargs):
            print(f"Decorator arguments : {arg1}, and {arg2}")
            print(f"Calling function {func.__name__}")
            result = func(*args, **kwargs)
            print(f"Result : {result}")
            return result
        return wrapper
    return actual_decorator

@decorator_with_args(3, 60)
def funct(x, y):
    return f"Function executing : x = {x}, y = {y}"
    
result = funct(10, 100)

#==================================================================================
print("========================")
import time

def deco_with_args(**kw):
    def actual_deco(func):
        @functools.wraps(func) #Preserves original function name and docstring
        def wrapper(*args, **kwargs):
            time_s = time.time()
            print(f"Rate is : {kw.items()}")
            print(f"Calling function : {func.__name__}")
            result = func(*args, **kwargs)
            print(f"Result = {result}")
            time_e = time.time()
            print(f"Time taken = {time_e - time_s}")
            return result
        return wrapper
    return actual_deco

@deco_with_args(rate = 3, time = 60)
def divide(x, y):
    return x / y

result = divide(102, 10)



            