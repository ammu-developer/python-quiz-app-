
# Python Quiz Application
# Mini Project - Version 1

questions = [
    {
        "question": "1. What is the full form of CPU?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Personal Unit",
            "C. Central Program Utility",
            "D. Control Processing Unit"
        ],
        "answer": "A"
    },
    {
        "question": "2. Which language is commonly used for AI?",
        "options": [
            "A. HTML",
            "B. Python",
            "C. CSS",
            "D. XML"
        ],
        "answer": "B"
    },
    {
        "question": "3. What is the output of 5 + 3?",
        "options": [
            "A. 6",
            "B. 7",
            "C. 8",
            "D. 9"
        ],
        "answer": "C"
    },
    {
        "question": "4. Which one is a database?",
        "options": [
            "A. MySQL",
            "B. Python",
            "C. HTML",
            "D. CSS"
        ],
        "answer": "A"
    },
    {
        "question": "5. Which symbol is used for comments in Python?",
        "options": [
            "A. //",
            "B. #",
            "C. <!--",
            "D. **"
        ],
        "answer": "B"
    }
]

score = 0

print("================================")
print("     PYTHON QUIZ APPLICATION")
print("================================")

name = input("Enter your name: ")

print("\nWelcome,", name)
print("Answer all 5 questions.")
print("================================")

for q in questions:

    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").strip().upper()

    if answer == q["answer"]:
        print("Correct answer!")
        score += 1

    elif answer in ["A", "B", "C", "D"]:
        print("Wrong answer!")
        print("Correct answer is:", q["answer"])

    else:
        print("Invalid option!")

print("\n================================")
print("          QUIZ RESULTS")
print("================================")

total = len(questions)

percentage = (score / total) * 100

print("Student Name:", name)
print("Total Questions:", total)
print("Correct Answers:", score)
print("Wrong Answers:", total - score)
print("Percentage:", percentage, "%")

if score >= 3:
    print("Result: Good Job!")
else:
    print("Result: Keep Practising!")

print("================================")
print("       THANK YOU!")
print("================================")
