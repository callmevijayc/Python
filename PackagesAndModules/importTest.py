from packages.maths import add, subtract, multiply, divide

result_add = add(10, 5)
print(f"Addition: {result_add}")
result_subtract = subtract(10, 5)
print(f"Subtraction: {result_subtract}")
result_multiply = multiply(10, 5)
print(f"Multiplication: {result_multiply}")
result_divide = divide(10, 5)
print(f"Division: {result_divide}")
result_divide_zero = divide(10, 0)
print(f"Division by zero: {result_divide_zero}")


from packages import maths
result_add = maths.add(20, 10)
print(f"Addition using module: {result_add}")
result_subtract = maths.subtract(20, 10)
print(f"Subtraction using module: {result_subtract}")   


from packages.maths import *
result_multiply = multiply(20, 10)
print(f"Multiplication using wildcard import: {result_multiply}")
result_divide = divide(20, 10)
print(f"Division using wildcard import: {result_divide}")       

from packages.subpackages.welcome import welcomeMessage
message = welcomeMessage("Alice")
print(message)