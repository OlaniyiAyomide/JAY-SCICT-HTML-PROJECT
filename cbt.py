
# SIMPLE CBT APPLICATION

questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Processing Unit",
                    "B. Computer Personal Unit",
                    "C. Central Program Utility",
                    "D. Control Processing Unit"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. HTML",
                    "B. CSS",
                    "C. JavaScript",
                    "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "What is the brain of a computer?",
        "options": ["A. Monitor",
                    "B. CPU",
                    "C. Keyboard",
                    "D. Mouse"],
        "answer": "B"
    },
    {
        "question": "Which of these is a Python data type?",
        "options": ["A. Integer",
                    "B. String",
                    "C. List",
                    "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["A. Read Access Memory",
                    "B. Random Access Memory",
                    "C. Run Access Module",
                    "D. Random Active Machine"],
        "answer": "B"
    }
]

name = input("Enter your name: ")
score = 0

print("\n===== WELCOME TO THE CBT EXAM =====")

for i, question in enumerate(questions, start=1):

    print(f"\nQuestion {i}: {question['question']}")

    for option in question["options"]:
        print(option)

    answer = input("Your answer (A/B/C/D): ").upper()

    if answer == question["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong answer!")

# Calculate result
total = len(questions)
percentage = (score / total) * 100

print("\n===== EXAM RESULT =====")
print("Student:", name)
print("Total Questions:", total)
print("Correct Answers:", score)
print("Percentage:", percentage, "%")

if percentage >= 70:
    print("Grade: A - Excellent")
elif percentage >= 60:
    print("Grade: B - Very Good")
elif percentage >= 50:
    print("Grade: C - Good")
elif percentage >= 40:
    print("Grade: D - Pass")
else:
    print("Grade: F - Fail")
