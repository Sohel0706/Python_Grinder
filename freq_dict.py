s = input()
alphabets = "abcdefghijklmnopqrstuvwxyz"
freq_dict = dict()
for alphabet in alphabets:
    freq_dict[alphabet] = s.count(alphabet)

