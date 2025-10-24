# Day 20: Student Grade Calculator
# Classic simple version — similar to examples found in old Python study books

def calculate_average(marks):
    total = 0
    for m in marks:
        total = total + m
    average = total / len(marks)
    return average

def assign_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"

print("=== Student Grade Calculator ===\n")

students = []

# Collect information for 3 students
for i in range(3):
    print("Enter details for Student", i + 1)
    name = input("Name: ")

    marks = []
    for j in range(3):
        mark = int(input("Enter mark " + str(j + 1) + ": "))
        marks.append(mark)

    average = calculate_average(marks)
    grade = assign_grade(average)

    students.append((name, marks, average, grade))
    print("-" * 30)

# Here we display the results
print("\n=== Final Student Reports ===")
for student in students:
    print("Name:", student[0])
    print("Marks:", student[1])
    print("Average:", round(student[2], 2))
    print("Final Grade:", student[3])
    print()
