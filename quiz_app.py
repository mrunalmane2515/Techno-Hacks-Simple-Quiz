# Simple Quiz Application

quiz = [
    {"question": "What is the capital of India?", "answer": "New Delhi"},
    {"question": "Which planet is known as the Red Planet?", "answer": "Mars"},
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "Who wrote 'Hamlet'?", "answer": "Shakespeare"},
    {"question": "What is the boiling point of water (°C)?", "answer": "100"}
]

score = 0

for q in quiz:
    user_answer = input(q["question"] + " ")
    if user_answer.strip().lower() == q["answer"].lower():
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer is: {q['answer']}\n")

print(f"Quiz Completed! Your score: {score}/{len(quiz)}")

if score == len(quiz):
    print("Excellent! You got all questions right!")
elif score >= len(quiz)//2:
    print("Good job! Keep learning.")
else:
    print("Better luck next time!")
