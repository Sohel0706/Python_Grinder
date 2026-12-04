t1 = (1, 2, 3, 4, 5)
print(t1)

t2 = (1, 2, 3, {4, 5}, 6)
print(t2)

t3 = (1, 2, 3)
t4 = (4, 5)
print(t3 + t4)
#tuples can be concatenated

dict = {}
print(type(dict))

# set2 = {1, 2, 3, [4, 5]} #mutable data type cannot be added to set in python
# previous line gives error
# print(set2)

my_set_of_sets = {frozenset({1, 2}), frozenset({3, 4})}
print(my_set_of_sets) 