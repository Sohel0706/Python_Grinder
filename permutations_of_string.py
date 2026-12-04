def permus(string, i = 0):
    if i == len(string):
        print("".join(string))
    
    for j in range(i, len(string)):
        words = [c for c in string]

        words[i], words[j] = words[j], words[i]

        permus(words, i + 1)

permus("ABC")

import itertools
def combinations(string, n):
    combins = itertools.combinations(string, n)
    for combin in combins:
        print("".join(combin))

combinations("pqrst", 3)

