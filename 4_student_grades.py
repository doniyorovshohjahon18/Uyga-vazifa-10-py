def student_grades(**students):
    total = 0
    for grade in students.values():
        total += grade
    return total


print(student_grades(Ali=5, Vali=4, Hasan=5))
