# Parent class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Creating an object of child class
d = Dog()

# Accessing parent class method
d.eat()

# Accessing child class method
d.bark()