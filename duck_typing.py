class Duck:
    def quack(self):
        print("Quack!")

class Person:
    def quack(self):
        print("I'm mimicking a duck!")

def make_it_quack(animal):
    animal.quack()

# Using duck typing
duck = Duck()
person = Person()

make_it_quack(duck)  # Output: Quack!
make_it_quack(person) # Output: I'm mimicking a duck!