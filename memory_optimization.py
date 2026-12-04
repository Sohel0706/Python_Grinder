# When working with large datasets, 
# generators are preferred because they yield values one at a time 
# instead of loading everything into memory.

def read_large_file(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line.strip()

for line in read_large_file("data.txt"):
    print(line)