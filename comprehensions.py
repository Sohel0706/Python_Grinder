list1 = [x for x in "Sentence"]
print(list1)

list2 = [2,6,23,7,3,5,22,78,45,34,32]

#Taking  all even elements from list into set
set1 = {x for x in list2 if x % 2 == 0}
print(set1)

districts = ["New Jersey", "Florida", "California", "Washington", "Texas"]
pincodes = [1, 2, 3, 4, 5]
dict1 = {x : y for (x, y) in zip(districts, pincodes)}
print(dict1)

#With conditionals
list3 = [2,6,23,7,3,5,22,78,45,34,32]
list4 = [x for x in list3 if x % 2 != 0]
print(list4)

list5 = [x if x % 2 != 0 else -1 for x in list3]
print(list5)