sent = "mississippi"
d = dict()
for letter in sent:
    if letter in d.keys():
        d[letter] += 1
    else:
        d[letter] = 1

print(max(d, key = d.get)) # buggy code for when there are more than one top frequency letter

max_freq = max(d.values())
print("Letter with maximum frequency(s)")
for key, value in d.items():
    if value == max_freq:
        print(f"{key}")