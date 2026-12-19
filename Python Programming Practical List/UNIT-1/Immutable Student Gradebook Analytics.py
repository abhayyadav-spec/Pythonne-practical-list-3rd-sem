# Name: Abhay Yadav
# Roll Number: RU-25-10038
# Unit: 1
# Question: 1.3
# Program: Immutable Student Gradebook Analytics

print("========== STUDENT GRADEBOOK ==========")

n = int(input("Enter number of students: "))

if n <= 0:
    print("Number of students must be positive.")
    raise SystemExit

students = []

subjects = ["Python", "DSA", "Maths", "English"]

# Student Data Entry
for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input("Enter marks in " + subject + ": "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Enter valid marks.")

    # Nested Tuple
    student = (roll_no, name, tuple(marks))
    students.append(student)

# Convert list into immutable tuple
students = tuple(students)

print("\n========== STUDENT RESULT ==========")

results = []

for student in students:
    roll, name, marks = student

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 33:
        grade = "D"
    else:
        grade = "F"

    results.append((roll, name, total, percentage, grade))

    print("\nRoll Number:", roll)
    print("Name:", name)
    print("Marks:", marks)
    print("Total:", total)
    print("Percentage: {:.2f}%".format(percentage))
    print("Grade:", grade)

# Topper and Lowest Scorer
topper = max(results, key=lambda x: x[3])
lowest = min(results, key=lambda x: x[3])

print("\n========== CLASS ANALYSIS ==========")

print("Class Topper:", topper[1])
print("Topper Percentage:", round(topper[3], 2), "%")

print("Lowest Scorer:", lowest[1])
print("Lowest Percentage:", round(lowest[3], 2), "%")

# Subject-wise Average
print("\nSubject-wise Average:")

for i in range(4):
    total_marks = 0

    for student in students:
        total_marks += student[2][i]

    average = total_marks / n

    print(subjects[i], "Average:", round(average, 2))

# Students passing all subjects
passing_count = 0

for student in students:
    marks = student[2]

    if all(mark >= 33 for mark in marks):
        passing_count += 1

print("\nStudents Passing All Subjects:", passing_count)

# Ranking by Percentage
ranked_students = sorted(
    results,
    key=lambda x: x[3],
    reverse=True
)

print("\n========== STUDENT RANKING ==========")

ranked_names = tuple(student[1] for student in ranked_students)

for rank, student in enumerate(ranked_students, start=1):
    print(
        "Rank:", rank,
        "| Name:", student[1],
        "| Percentage:", round(student[3], 2), "%",
        "| Grade:", student[4]
    )

print("\nRanked Tuple of Students:")
print(ranked_names)