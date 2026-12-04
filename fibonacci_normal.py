def fibonacci(n):
    a = 0
    b = 1
    c = 1
    print("0 1", end = " ")
    while c <= n:
        c = a + b
        a = b
        b = c
        if c > n:
            break
        print(c, end = " ")
        
fibonacci(20)