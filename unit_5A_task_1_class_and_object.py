# Creating a class
class Student:
    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Student Course:", self.course)


# Creating an object
s1 = Student("Krishna", 20, "Python")

# Accessing attributes
print("Name:", s1.name)
print("Age:", s1.age)
print("Course:", s1.course)

# Accessing method
s1.display()