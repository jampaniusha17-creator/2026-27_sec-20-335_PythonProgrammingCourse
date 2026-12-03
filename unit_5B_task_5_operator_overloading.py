
class Number:
    def __init__(self, value):
        self.value = value

    # Overloading + operator
    def __add__(self, other):
        return Number(self.value + other.value)

    # Overloading - operator
    def __sub__(self, other):
        return Number(self.value - other.value)

    # Display result
    def display(self):
        print(self.value)


# Creating objects
n1 = Number(20)
n2 = Number(10)

# Performing operator overloading
sum_result = n1 + n2
sub_result = n1 - n2

print("Addition:")
sum_result.display()

print("Subtraction:")
sub_result.display()
