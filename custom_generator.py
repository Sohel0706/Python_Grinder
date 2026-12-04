def genobj(max = 0):
    i = 0
    while i <= max:
        yield i
        i += 1

g1 = genobj(7)
for x in g1:
    print(x)
