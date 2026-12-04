class Stack:

    def __init__(self, top = -1):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        return self.stack.pop(-1)
    
    def print_stack(self):
        print("Printing stack")
        for x in self.stack[::-1]:
            print(x)

stack = Stack()
stack.push(3)
stack.push(7)
stack.push(1)
stack.push(12)
stack.push(9)
stack.print_stack()
print("Popping")
print(stack.pop())
stack.print_stack()
print("Popping")
print(stack.pop())
stack.print_stack()
stack.push(100)
stack.print_stack()
