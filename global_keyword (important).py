x = 10

def change():
    global x
    x = 20

print(f"Value of x before change : {x}")
change()
print(f"Value of x after change : {x}")

def change2():
    x = 100 # Creates a local variable called x, doesn't access the global variable

change2()

print(f"Value of x after change : {x}")

import config

def change3():
    config.version = 7.0
    config.name = "Fazal"
    config.friends = ["Sallu", "Rakku", "OishEEEk"]

print(f"Value before change : {config.version}, {config.name}, {config.friends}")
change3()
print(f"Value after change : {config.version}, {config.name}, {config.friends}")

# Acts differently in case of list
list1 = [100, 200, 300]

def change4():
    for item in list1:
        item += 50 # Doesn't change global list item value

print(f"List value before change : {list1}")
change4()
print(f"List value before change : {list1}")
print("---------------------------------")
list2 = [100, 200, 300]
def change5():
    for i in range(len(list2)):
        list2[i] += 50 # changes global list item value

print(f"List value before change : {list2}")
change5()
print(f"List value before change : {list2}")
print("=========================")
list3 = [300, 200, 100]
def change6():
    list3 = [100, 200, 300] # Doesn't change the global list, but creates new local variable

print(f"List value before change : {list3}")
change6()
print(f"List value before change : {list3}")

list4 = [300, 200, 100]
def change7():
    global list4 # Need to use global keyword because we are assigning new value to the global list
    list4 = [100, 200, 300]

print(f"List value before change : {list4}")
change7()
print(f"List value after change : {list4}")



