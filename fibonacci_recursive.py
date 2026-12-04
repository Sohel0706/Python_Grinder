def fibonacci_recursive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
    
def print_fib(n):
    if n < 1:
        print("Please insert positive integer greater than zero")
    else:
        for i in range(n):
            print(fibonacci_recursive(i))

print_fib(20)