from math import factorial

n = int(input())

for i in range(n):
    j = 0
    while j <= i:
        print(int(factorial(i)/(factorial(j) * factorial(i - j))), end = " ")
        j += 1
    print()
    