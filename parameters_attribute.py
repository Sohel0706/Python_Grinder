def process(items=[]):
    if "Python" not in items:	
	    items.append("Python")
    return items
 
print(process())
print(process())
print(process())

# output
# ['Python']
# ['Python']
# ['Python']


# reason
# the instance variables are returned once to a function
# once "Python" is appended it cannot be seen next time because 
# items still gets blank list passed to it according to the default value. 