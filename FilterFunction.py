numbers = [1, 2, 3, 4, 5]
# Using filter to get only even numbers from the list
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

def is_even(x):
    return x % 2 == 0   
even_numbers_func = list(filter(is_even, numbers))
print(even_numbers_func)


numwers2 = [6, 7, 8, 9, 10]
# Using filter to get only even numbers from the second list
even_numbers2 = list(filter(lambda x: x % 2 == 0 and x >7, numwers2))
print(even_numbers2)