
# Day 3: Research Dataset Analyzer

students = [
    {"name": "Rahim", "marks": 85, "attendance": 90, "department": "CSE"},
    {"name": "Karim", "marks": 72, "attendance": 80, "department": "EEE"},
    {"name": "Nadia", "marks": 95, "attendance": 95, "department": "CSE"},
    {"name": "Sadia", "marks": 45, "attendance": 60, "department": "BBA"},
    {"name": "Hasan", "marks": 65, "attendance": 75, "department": "CSE"},
    {"name": "Mim", "marks": 38, "attendance": 50, "department": "EEE"},
]


# 1. Calculate average marks
def calculate_average(data):
    return sum(student["marks"] for student in data) / len(data)


# 2. Find top performer
def find_top_student(data):
    return max(data, key=lambda x: x["marks"])


# 3. Filter passed students
def passed_students(data):
    return list(filter(lambda x: x["marks"] >= 40, data))


# 4. Sort students by marks
def rank_students(data):
    return sorted(data, key=lambda x: x["marks"], reverse=True)


# 5. Department-wise statistics
def department_statistics(data):
    departments = {}

    for student in data:
        dept = student["department"]

        if dept not in departments:
            departments[dept] = []

        departments[dept].append(student["marks"])

    for dept, marks in departments.items():
        average = sum(marks) / len(marks)
        print(f"{dept}: Average = {average:.2f}")


# 6. Generate report
try:
    print("\n===== RESEARCH DATASET REPORT =====")

    print("Total Students:", len(students))

    print("Average Marks:", round(calculate_average(students), 2))

    top = find_top_student(students)
    print("Top Student:", top["name"], top["marks"])

    print("\nPassed Students:")
    for student in passed_students(students):
        print(student["name"])

    print("\nStudent Ranking:")
    for rank, student in enumerate(rank_students(students), start=1):
        print(rank, student["name"], student["marks"])

    print("\nDepartment Statistics:")
    department_statistics(students)

except (ValueError, ZeroDivisionError, KeyError) as error:
    print("Error:", error)
