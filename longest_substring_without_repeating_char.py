def Solution(s):
    s = s.lower()
    l = len(s)
    max_count = 0
    max_sub = ""

    for i in range(l):
        visited = [False] * 26
        for j in range(i, l):
            if visited[ord(s[j]) - ord('a')] == True:
                break
            else:
                visited[ord(s[j]) - ord('a')] = True
                max_count = max(max_count, (j - i + 1))
                if len(s[i : (j + 1)]) > len(max_sub):
                    max_sub = s[i : (j + 1)]
    return (max_count, max_sub)

print(Solution("aaaaa"))
print(Solution("Abcde"))
print(Solution("AAAbcDEE"))
print(Solution("aaaabcde"))
print(Solution("aaaabbcdee"))

