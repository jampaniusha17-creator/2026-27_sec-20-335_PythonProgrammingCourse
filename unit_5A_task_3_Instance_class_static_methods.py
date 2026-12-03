
class Student:
    school = "ABC College"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    # Class Method
    @classmethod
    def display_school(cls):
        print("School:", cls.school)

    # Static Method
    @staticmethod
    def welcome():
        print("Welcome to Python Programming!")


# Creating an object
s1 = Student("Krishna", 20)

# Calling instance method
print("Instance Method:")
s1.display()

# Calling class method
print("\nClass Method:")
Student.display_school()

# Calling static method
print("\nStatic Method:")
Student.welcome()
