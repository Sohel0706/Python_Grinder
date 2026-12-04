l1 = [100, 56, 87, 45, 30]

largest = float("-inf")
second_largest = float("-inf")

for x in l1:
    if x > largest:
        largest = x
    if largest > x > second_largest:
        second_largest = x

print(largest)
print(second_largest)