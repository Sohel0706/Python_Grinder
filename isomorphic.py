"""
Docstring for isomorphic :
example : egg and add are isomorphic

"""
def isomorphic(a, b):
    if len(a) == len(b):
        a_mapping = {}
        b_mapping = {}
        
        for a,b in zip(a, b):
            if  a in a_mapping and a_mapping[a] != b:
                return False
            if b in b_mapping and b_mapping[b] != a:
                return False
            
            a_mapping[a] = b
            b_mapping[b] = a
        return True
    else:
        return False
    
a = "fuddu"
b = "gimmi"

print(isomorphic(a, b))
























# a = "add"
# b = "egg"

# def check_isomorphic(a,b):
#     if len(a) != len(b):
#         return False 
        
#     a_mapping = {}
#     b_mapping = {}
    
#     for char1, char2 in zip(a,b):
#         if char1 in a_mapping and a_mapping[char1] != char2:
#             return False 
#         if char2 in b_mapping and b_mapping[char2] != char1:
#             return False 
            
#         a_mapping[char1] = char2
#         b_mapping[char2] = char1


#     return True 
    
# print(check_isomorphic(a,b))