
"""
try,except,finally,else are used for handling exceptions in Python.

combiations of try,except,finally,else:
    try,except
    try,except,finally
    try,except,else  
      try,except,finally, else
"""

try:
    # Code that might raise an exception
    a = 10 / 0  # This will raise a ZeroDivisionError
except ZeroDivisionError as zde:
    print(f"Cannot divide by zero: {zde}")  

except ValueError as e:
    print(f"Value error: {e}")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

finally:
    print("This block will always execute, regardless of exceptions.")



try:
    # Code that might raise an exception
    a = 10 / 2  # This will raise a ZeroDivisionError
except ZeroDivisionError as zde:
    print(f"Cannot divide by zero: {zde}")  

except ValueError as e:
    print(f"Value error: {e}")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

else:
    print("This block will execute if no exceptions are raised.")





try:
    # Code that might raise an exception
    a = 10 / 2  # This will raise a ZeroDivisionError
except ZeroDivisionError as zde:
    print(f"Cannot divide by zero: {zde}")  

except ValueError as e:
    print(f"Value error: {e}")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

else:
    print("This block will execute if no exceptions are raised.")

finally:
    print("This block will always execute, regardless of exceptions.")