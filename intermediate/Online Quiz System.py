questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Delhi", "B. Mumbai", "C. Chennai", "D. Kolkata"],
        "answer": "A"
    },
    {
        "question": "Which language is used for AI?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. Java"],
        "answer": "B"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["A. 5", "B. 6", "C. 8", "D. 10"],
        "answer": "C"
    }
]

score = 0

print("===== Online Quiz System =====")

for i, q in enumerate(questions, start=1):
    print(f"\nQuestion {i}: {q['question']}")

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\n===== Quiz Result =====")
print(f"Your Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage}%")

if percentage >= 70:
    print("Result: Pass")
else:
    print("Result: Fail")