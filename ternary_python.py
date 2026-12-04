x = [1, 2, 3, 4, 5]

first = "even" if x[0] % 2 == 0 else "odd"

print(first)

y = ["even" if k % 2 == 0 else "odd" for k in x]

print(y)

z = [k for k in x if k % 2 == 0]

print(z)