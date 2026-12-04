class CustomIterator:

    def __init__(self, lower, upper):
        self.upper = upper
        self.current = lower

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.upper:
            raise StopIteration
        else:
            retval = self.current
            self.current += 1
            return retval
        
iterator1 = CustomIterator(12, 21)
print(next(iterator1))
print(next(iterator1))
print("=====================")
iterator2 = CustomIterator(5, 14)
for nums in iterator2:
    print(nums)