def check_grade(grade):
    if grade < 55:
        print("FAILED")
        return grade

    elif grade > 55 and grade < 90:
        print("NORMAL")
        return grade + 10

    else:
        print("EXCELLENT")
        return grade + 15


def calculate_average(grades):
    total = 0

    for grade in grades:
        total += grade

    return total / len(grades)


grades = [53, 95, 83]
new_grades = []

for grade in grades:
    new_grade = check_grade(grade)
    new_grades.append(new_grade)

average = calculate_average(new_grades)

print("New grades:", new_grades)
print("Average:", average)


