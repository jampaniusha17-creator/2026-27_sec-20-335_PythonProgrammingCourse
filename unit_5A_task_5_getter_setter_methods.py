
class Student:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # Getter method
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # Setter method
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age!")

# Creating an object
s1 = Student("Krishna", 20)

# Accessing values using getter methods
print("Student Name:", s1.get_name())
print("Student Age:", s1.get_age())

# Modifying values using setter methods
s1.set_name("Rahul")
s1.set_age(21)

# Displaying updated values
print("\nAfter updating:")
print("Student Name:", s1.get_name())
print("Student Age:", s1.get_age())
