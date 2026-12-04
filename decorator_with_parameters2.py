import functools
import time

def deco_with_args(*args, **kwargs):
    def actual_decorator(func):
        @functools.wraps(func) # To preserve original function name and docstring
        def wrapper(*argus, **kwargus):
            time_s = time.time()
            print(f"Function name : {func.__name__}")
            print(f"Decorator positional arguments : {args}\nDecorator keyword arguments : {kwargs}")
            print(f"Function positional arguments : {argus}\nFunction keyword arguments : {kwargus}")
            result = func(*argus, **kwargus)
            print(f"Time taken : {time.time() - time_s}")
            return result
        return wrapper
    return actual_decorator
    
@deco_with_args(1, 2, 3, rate=3, time=60)
def floor_division(x, y, **kwargs):
    """
    Docstring for floor_division
    
    :param x: Numerator
    :param y: Denominator
    :param kwargs: Keyword arguments for printing sake
    """
    return x // y

result = floor_division(140, 12, a = 100, b = 200)
print(result)
floor_division.__doc__ # To print docstrings
help(floor_division)