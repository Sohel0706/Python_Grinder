l1 = "teacher"
l2 = "cheater"

dict1 = {}
dict2 = {}

def anagr(l1, l2):
    for x, y in zip(l1, l2):
        if x in dict1:
            dict1[x] += 1
        else:
            dict1[x] = 1
        if y in dict2:
            dict2[y] += 1
        else:
            dict2[y] = 1

    print("Dict 1 =",dict1)
    print("Dict 2=",dict2)
    if dict1 == dict2:
        return True
    else:
        return False
    
print(anagr(l1, l2))

#Dictionaries are equal if content is same irrespective of order 
a = {"a" : 1, "b" : 2, "c" : 3}
b = {"c" : 3, "b" : 2, "a" : 1}
print(a == b)
