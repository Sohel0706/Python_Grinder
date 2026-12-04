output = []
sentence = input()
word = input()
for i in range(len(sentence) - len(word) + 1):
    if(sentence[i : i + len(word)] == word):
        output.append((i, (i + len(word) - 1)))
    
if len(output) == 0:
    print((-1, -1))
else:
    for element in output:
        print(element)