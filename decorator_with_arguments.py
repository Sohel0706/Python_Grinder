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

print("=========================")

# repeat and retry
def decorator_param(repeat, retry):
    def actual_decorator(func):
        @functools.wraps(func)
        def inner(*args, **kwargs):
            re_try = 1
            for x in range(repeat):
                result = func(*args, **kwargs)
                if result == "success":
                    return result
                else:
                    re_try += 1
                    if re_try == retry:
                        print("Retry exhausted")
                    else:
                        print(f"Retry no : {retry}")
                        continue
        return inner
    return actual_decorator

@decorator_param(repeat = 3, retry = 4)
def funcsan(x, y, z):
    print(f"x = {x}, y = {y}, z = {z}")
    x += 1
    if x == 4:
        return "success"
    else:
        return "unsuccess"

funcsan(x = 2, y = 3, z = 4)




            