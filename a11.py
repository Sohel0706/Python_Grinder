# l = [1, 2, 3, 4, 5]
# def rem(l):
#     for i in range(len(l)):
#         l.remove(l[i])

# rem(l)

# print(l)

"""
This gives IndexError
"""


d = {"a" : 1, "b" : 2, "c" : 3}
for x in d:
    del d[x]

print(d)

"""
Why this error occurs

When you do:

for x in d:


Python creates an iterator over the dictionary’s keys.

Inside the loop:

del d[x]


you are modifying the dictionary’s size while iterating over it.

Python explicitly forbids this for dictionaries because:

Keys are stored in a hash table

Deleting keys changes the internal structure

Continuing iteration would be unsafe and unpredictable

So Python stops immediately with an error.
"""