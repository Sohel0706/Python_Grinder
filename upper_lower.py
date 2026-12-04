x = input() 
output = ""
for letter in x:
    if letter.isupper():
        output += letter.lower()
    else:
        output += letter.upper()
print(output)