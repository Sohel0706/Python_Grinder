# Walrus operator allows us to assign a value to a variable while in an expression

while (inp := input("Enter anything to display \nEnter 0 for exiting the program : ")) != "0":
    print(f"You entered {inp}")

# Useful in list comprehensions
lis = [y for x in range(10) if (y := x * 2) > 5]
print(lis)

sq_gt_3 = [q for p in range(10) if (q := p ** 2) > 9]
print(sq_gt_3)