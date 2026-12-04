def func():
    for i in range(10):
        yield i

print("Before for")
for i in func():
    print(i)

def func2(max):
    for i in range(max):
        if i % 2 == 0:
            yield i

gen = func2(10)
print("+++++++++Using next++++++++++")
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))


def generate_permu():
    word = "ABCD"
    from itertools import combinations
    combins = combinations(word, 3)
    for combin in combins:
        yield combin

generator_object = generate_permu()

try:
    print("".join(next(generator_object)))
    print("-".join(next(generator_object)))
    print(next(generator_object))
    print(next(generator_object))
    print(next(generator_object))
    print(next(generator_object))
except:
    print("Generator object exhausted")
else:
    print("Generator object not exhausted")
finally:
    print("End of generating")
