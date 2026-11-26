
# Student Performance Trend Analysis

student_name = input("Enter student name: ")

subjects = ["Python", "Mathematics", "English",
            "Computer Science", "Electronics"]

marks = []

# Accept marks for three examinations
for subject in subjects:
    subject_marks = []

    print("\nEnter marks for", subject)

    for exam in range(3):
        while True:
            mark = int(input("Examination " + str(exam + 1) + ": "))

            if mark >= 0 and mark <= 100:
                subject_marks.append(mark)
                break
            else:
                print("Invalid marks! Enter marks between 0 and 100.")

    marks.append(subject_marks)

# Analyze student performance
total_average = 0
weak_subjects = []

print("\n====== PERFORMANCE REPORT ======")
print("Student Name:", student_name)

for i in range(len(subjects)):

    average = sum(marks[i]) / 3
    total_average = total_average + average

    first_exam = marks[i][0]
    last_exam = marks[i][2]

    print("\nSubject:", subjects[i])
    print("Exam 1 Marks:", first_exam)
    print("Exam 2 Marks:", marks[i][1])
    print("Exam 3 Marks:", last_exam)
    print("Average Marks:", round(average, 2))

    # Compare examination performance
    if last_exam > first_exam:
        print("Performance: Improved")
    elif last_exam < first_exam:
        print("Performance: Declined")
    else:
        print("Performance: No Change")

    # Identify consistently weak subjects
    if (marks[i][0] < 35 and
        marks[i][1] < 35 and
        marks[i][2] < 35):

        weak_subjects.append(subjects[i])

# Calculate overall percentage
overall_percentage = total_average / len(subjects)

print("\n====== FINAL ANALYSIS ======")
print("Overall Average:", round(total_average, 2))
print("Overall Percentage:", round(overall_percentage, 2), "%")

print("Consistently Weak Subjects:")

if len(weak_subjects) == 0:
    print("No consistently weak subjects")
else:
    for subject in weak_subjects:
        print(subject)

# Classify student performance
if overall_percentage >= 75:
    print("Classification: DISTINCTION")
elif overall_percentage >= 60:
    print("Classification: FIRST CLASS")
elif overall_percentage >= 50:
    print("Classification: SECOND CLASS")
else:
    print("Classification: THIRD CLASS")

print("================================")
