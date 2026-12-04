from itertools import combinations, permutations

word = "ABCD"

combins = combinations(word, 3)
# print(list(combins))
print("_________Combinations_________")
for combin in combins:
    print("".join(combin))

permus = permutations(word, 3)
print("__________Permutations_________")
print(list(permus))