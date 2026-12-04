def func(*args, **kwargs):
    for arg in args:
        print(arg)

    for key, item in kwargs.items():
        print(f"Key = {key}, Item = {item}")

    print("---------------Done----------------------")


func(10, 15)
func(10, 15, x = 100)
# func(x = 5, y = 10, 100) ##Gives SyntaxError: positional argument follows keyword argument
func(5, 10, a = 100, b = 200, c = 300)