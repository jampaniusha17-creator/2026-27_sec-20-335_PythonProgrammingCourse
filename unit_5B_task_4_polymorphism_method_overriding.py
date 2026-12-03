
class Animal:
    def sound(self):
        print("Animals make different sounds")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


class Cow(Animal):
    def sound(self):
        print("Cow moos")


# Creating objects
a1 = Dog()
a2 = Cat()
a3 = Cow()

# Calling overridden methods
a1.sound()
a2.sound()
a3.sound()
