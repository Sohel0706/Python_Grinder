class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self, start):
        return self
    
    def __next__(self):
        while self.current >= 0:
            ret_val = self.current
            self.current -= 1
            return ret_val
        else:
            raise StopIteration
        
countdown_obj = CountDown(5)
try:
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
    print(countdown_obj.__next__())
except StopIteration:
    print("Iterator object exhausted")


