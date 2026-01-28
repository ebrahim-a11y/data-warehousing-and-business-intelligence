n = int(input("Number of courses: "))

total_points = 0
total_credits = 0

for i in range(n):
    name = input("\nCourse name: ")
    credit = int(input("Credit hours: "))
    marks = int(input("Marks: "))

    if marks >= 85:
        gp = 4.0
    elif marks >= 80:
        gp = 3.7
    elif marks >= 75:
        gp = 3.3
    elif marks >= 70:
        gp = 3.0
    elif marks >= 65:
        gp = 2.7
    elif marks >= 60:
        gp = 2.3
    elif marks >= 55:
        gp = 2.0
    elif marks >= 50:
        gp = 1.7
    else:
        gp = 0.0

    total_points += gp * credit
    total_credits += credit

gpa = total_points / total_credits
print("GPA:", round(gpa, 2))
