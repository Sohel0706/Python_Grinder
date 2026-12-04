# List comprehension
sent = "The quick brown fox"
list1 = [x for x in sent]
print(list1)

# Dictionary comprehension
sent = "ABCDEFG"
numb = "1234567"
dict1 = {x : y for (x, y) in zip(sent, numb)}
print(dict1)

# List comprehension with if statement
numb = "1234567"
list2 = [int(x) for x in numb if int(x) % 2 == 0]
print(list2)

# List comprehension
numb = "123456789"
list3 = [int(x) * 100 if int(x) % 2 == 1 else int(x) for x in numb]
print(list3)

ll = [[1, 2], [3, 4], [5, 6, 7], [8, 9, 10, 11]]
print("==========================")
print([x for y in ll for x in y if x % 2 == 0])