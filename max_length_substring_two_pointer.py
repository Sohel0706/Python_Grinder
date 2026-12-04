def length_of_longest_substring(s):
    max_sub = ""
    char_index = {}
    max_length = left = 0
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        char_index[char] = right
        max_length = max(max_length, right - left + 1)
        max_sub = s[left : right + 1] if max_length > len(max_sub) else max_sub
        print(f"left = {left} right = {right}")
        print(f"char_index = {char_index}")
    return max_length, max_sub


s = "ABCABCDEFGHABCDAZZZZZZZZZZZ"

print(length_of_longest_substring(s))
