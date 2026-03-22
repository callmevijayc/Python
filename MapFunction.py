def square(x):
    return x * x

numbers = [1, 2, 3, 4, 5]
# Using map to apply the square function to each element in the numbers list   
squared_numbers = list(map(square, numbers))
print(squared_numbers)

# Using lambda function with map to achieve the same result
squared_numbers_lambda = list(map(lambda x: x * x, numbers))
print(squared_numbers_lambda)


numbers2 = [6, 7, 8, 9, 10]
# Using map to add corresponding elements of two lists
added_numbers = list(map(lambda x, y: x + y, numbers, numbers2))
print(added_numbers)


