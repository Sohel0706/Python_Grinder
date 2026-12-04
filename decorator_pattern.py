#Decorator is a built in feature in python used to modify a function's behaviour at execution time.
#But decorator pattern is a object oriented approach used to modify a class' behaviour at run time.

#example decorator pattern :
class Coffee():
    def cost(self):
        return 5

class MilkDecorator:
    def __init__(self, coffee):
        self._coffee = coffee

    def cost(self):
        print("Rs. 2 added for milk")
        return self._coffee.cost() + 2
    
class SugarDecorator:
    def __init__(self, coffee):
        self._coffee = coffee

    def cost(self):
        print("Rs 3 added for sugar")
        return self._coffee.cost() + 3
    
coffee_object = Coffee()
milk_coffee = MilkDecorator(coffee_object)
sugar_milk_coffee = SugarDecorator(milk_coffee)

print(f"Final price = {sugar_milk_coffee.cost()}")
