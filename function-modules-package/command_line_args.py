import sys

# file = sys.argv[0]
# name = sys.argv[1]
# age = sys.argv[2]

# print(f"File name : {file}")
# print(f"Name : {name}")
# print(f"Age : {age}")


# addition
def add(num1, num2):
    return num1 + num2


# subtraction
def sub(num1, num2):
    return num1 - num2


# multiplication
def multiplication(num1, num2):
    return num1 * num2


# division
def division(num1, num2):
    return num1 / num2


# floor division
def floor_division(num1, num2):
    return num1 // num2


# modulus
def modulus(num1, num2):
    return num1 % num2


# exponentiation
def exponentiation(num1, num2):
    return num1 ** num2


num1 = float(sys.argv[1])
operator = sys.argv[2]
num2 = float(sys.argv[3])

if operator == "add":
    print(add(num1, num2))

elif operator == "sub":
    print(sub(num1, num2))

elif operator == "multiplication":
    print(multiplication(num1, num2))

elif operator == "division":
    print(division(num1, num2))

elif operator == "floor_division":
    print(floor_division(num1, num2))

elif operator == "modulus":
    print(modulus(num1, num2))

elif operator == "exponentiation":
    print(exponentiation(num1, num2))

else:
    print("Invalid operator")