#write your code inside main function
from itertools import permutations
input_str = input()
n = int(input())
count = 0

def freq(word1):
  dic = {}
  for letter in word1:
    if letter in dic.keys():
      dic[letter] += 1
    else:
      dic[letter] = 1
  return dic

def sequential_permutations(input_str):
  perm_list = []
  perms = permutations(input_str, n)
  for perm in perms:
    perm_list.append(''.join(perm))
  selected = []
  for sub in perm_list:
    word = sub
    input = input_str
    while len(word) > 0 and len(input) > 0:
      letter_a = word[0]
      letter_b = input[0]
      if letter_a == letter_b:
        word = word[1:]
        input = input[1:]
      else:
        input = input[1:]
    if len(word) == 0:
      selected.append(sub)
    selected = list(set(selected))

  final = []
  for word in selected:
    flag = 1
    freq_dict = freq(word)
    for i in freq_dict.values():
      if i > 1:
        flag = 0
    if flag == 1:
      final.append(word)
  print(final)

sequential_permutations(input_str)
