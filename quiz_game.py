# ==========================================
#        PYTHON QUIZ GAME (10 Questions)
# ==========================================

score = 0

questions = [
    {
        "question": "1. What is the capital of Pakistan?",
        "options": ["A. Lahore", "B. Karachi", "C. Islamabad", "D. Quetta"],
        "answer": "C"
    },
    {
        "question": "2. Which language is used to write Python programs?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "3. How many days are there in a week?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "4. Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "B"
    },
    {
        "question": "5. What is 10 + 15?",
        "options": ["A. 20", "B. 25", "C. 30", "D. 35"],
        "answer": "B"
    },
    {
        "question": "6. Which keyword is used to create a loop in Python?",
        "options": ["A. if", "B. print", "C. for", "D. input"],
        "answer": "C"
    },
    {
        "question": "7. Which animal is called the King of the Jungle?",
        "options": ["A. Tiger", "B. Lion", "C. Elephant", "D. Bear"],
        "answer": "B"
    },
    {
        "question": "8. Which number comes after 99?",
        "options": ["A. 98", "B. 100", "C. 101", "D. 102"],
        "answer": "B"
    },
    {
        "question": "9. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. /*", "C. #", "D. --"],
        "answer": "C"
    },
    {
        "question": "10. Which function is used to take input from the user?",
        "options": ["A. print()", "B. input()", "C. int()", "D. len()"],
        "answer": "B"
    }
]

print("=" * 50)
print("        WELCOME TO THE QUIZ GAME")
print("=" * 50)
print("Each correct answer = 1 mark")
print("Total Questions = 10\n")

for q in questions:
    print(q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("\nEnter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct answer is {q['answer']}\n")

print("=" * 50)
print("              QUIZ FINISHED")
print("=" * 50)

print(f"Your Score: {score}/10")

percentage = (score / 10) * 100
print(f"Percentage: {percentage}%")

if score == 10:
    print("🏆 Excellent! Perfect Score!")
elif score >= 8:
    print("🎉 Very Good!")
elif score >= 5:
    print("👍 Good Job!")
else:
    print("📚 Keep Practicing!")

print("=" * 50)