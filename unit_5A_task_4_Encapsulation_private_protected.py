
class Student:
    def __init__(self, name, age, marks):
        self.name = name       # Public attribute
        self._age = age        # Protected attribute
        self.__marks = marks   # Private attribute

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self._age)
        print("Student Marks:", self.__marks)

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")


# Creating an object
s1 = Student("Krishna", 20, 85)

# Accessing public and protected attributes
print("Name:", s1.name)
print("Age:", s1._age)

# Accessing private attribute through method
print("Marks:", s1.get_marks())

# Updating private attribute
s1.set_marks(95)

print("\nAfter Updating Marks:")
s1.display()
