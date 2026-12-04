def permutations(s):
    if len(s) == 0:
        return []
    elif len(s) == 1:
        return [s]
    elif len(s) > 1:
        result = []
        for i in range(len(s)):
            remaining = s[ : i] + s[i + 1 : ]
            perms = permutations(remaining)

            for perm in perms:
                result.append(s[i] + perm)
        
        return result
    
print(permutations("abbc"))