def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
# Custom package initialization file
from MyPackage import addition
from MyPackage import subtraction
from MyPackage import multiplication

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", addition.add(a, b))
print("Subtraction:", subtraction.subtract(a, b))
print("Multiplication:", multiplication.multiply(a, b))