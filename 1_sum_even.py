def sum_even(*numbers):
    total = 0
    for number in numbers:
        if number % 2 == 0:
            total += number
    return total


print(sum_even(1, 2, 3, 4, 5, 6))
