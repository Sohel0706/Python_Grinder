"""
Namespace : It is a container (mapping of names -> objects) where names are defined.

1. Built-in namespace : It is the outermost namespace. 
Functions like len(), range(), print(), Exception 
are defined in it and hence accessible throughout the program.

2. Global namespace : Defined at the top level of a module.

3. Local namespace : Names defined inside a function

4. Enclosing namespace

LEGB rule : Local then Enclosing then Global then Built-in
"""

x = 10 # Global namespace
def print_x():
    x = 5 # Local namespace
    print(x)

print_x()

print("=======================================")
def print_y():
    y = 100 # Enclosing namespace
    def inner():
        print(y) # Inner uses enclosing y
    inner()

print_y()

print("=======================================")
p = 50
def print_p():
    p = 40
    def inner():
        p = 30
        print(p) # 30 is printed
    inner()

print_p()
print("=======================================")
q = 555
def print_q():
    print(q) # Local -> Global -> Built-in

print_q()
print("=======================================++++")
r = "global"

def print_r():
    # r = r + "s" # UnboundLocalError: cannot access local variable 'r' where it is not associated with a value
    print(r)
    # Gives an error if r is defined within the function

print_r()
print("=======================================")
s = 100
def print_s():
    global s
    s += 1 # Modifying global variable inside function
    print(s)

print_s()
print("=======================================")
t = 100
def print_t():
    t = 111
    def inner():
        nonlocal t
        t = t + 44 # Modifying enclosing variable inside nested function
        print(t)
    inner()

print_t()
print("=======================================")
def func():
    def inner():
        k = 125
        print(f"Printing k from local namespace : {k}")
    inner()
    # print(f"Printing k from outside scope : {k}") # Gives NameError: name 'k' is not defined
func()

