def fact(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * fact(n - 1)
    

for i in range(7):
    j = 0
    while j <= i:
        print(round(fact(i)/(fact(i - j) * fact(j))), end = " ")
        j += 1
    print()