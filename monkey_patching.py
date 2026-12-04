# Moneky patching : Dynamically modifying a class or module at runtime.

import math
math.sqrt = lambda x: x ** 0.5
print(math.sqrt(16))

math.pow = lambda x, y : (x ** y) // 10
print(math.pow(15, 2))

import original_module

def patched_method(self): # Function used to do monkey patching to custom class defined in original_module.py
    return "Hello from patched module"

original_module.MyClass.say_hello = patched_method
obj = original_module.MyClass()
print(obj.say_hello())