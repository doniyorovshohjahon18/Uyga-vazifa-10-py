def min_positive(*numbers):
    smallest = None
    for number in numbers:
        if number > 0 and (smallest is None or number < smallest):
            smallest = number
    return smallest


print(min_positive(-3, 5, 2, 0, 8))
