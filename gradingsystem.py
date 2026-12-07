
# SIMPLE STUDENT GRADING SYSTEM

print("===== STUDENT GRADING SYSTEM =====")

# Collect student's details
name = input("Enter student's name: ")
score = float(input("Enter student's score (0-100): "))

# Determine student's grade
if score < 0 or score > 100:
    print("Invalid score! Enter a score between 0 and 100.")

elif score >= 70:
    grade = "A"
    remark = "Excellent"

elif score >= 60:
    grade = "B"
    remark = "Very Good"

elif score >= 50:
    grade = "C"
    remark = "Good"

elif score >= 45:
    grade = "D"
    remark = "Pass"

elif score >= 40:
    grade = "E"
    remark = "Fair"

else:
    grade = "F"
    remark = "Fail"

# Display student's result
if 0 <= score <= 100:
    print("\n===== STUDENT RESULT =====")
    print("Student Name:", name)
    print("Score:", score)
    print("Grade:", grade)
    print("Remark:", remark)
