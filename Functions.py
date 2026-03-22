def myFunction(x):
    return x * 2    

result = myFunction(5)
print(result)

def add(a, b):
    return a + b    
sum_result = add(3, 4)
print(sum_result)

def myFunction(*args):
    for arg in args:
        print(arg)

myFunction(1, 2, 3, 4, 5)

def myfunction(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")        

myfunction(name="Alice", age=30, city="New York")


def outerFunction(x=10):
  return x*x; 

add5 = outerFunction(5)
print(add5)

add10 = outerFunction()
print(add10)
