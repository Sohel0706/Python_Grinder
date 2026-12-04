class Animal:
    def speak(self):
        print("OOO Animal speaking OOO")

class Dog(Animal):
    def speak(self):
        print("Bark !!!")

class Cat(Animal):
    def speak(self):
        print("Meow !!!")

d = Dog()
c = Cat()
d.speak()
c.speak() # This is method overriding
# When same name method is called but different outputs come