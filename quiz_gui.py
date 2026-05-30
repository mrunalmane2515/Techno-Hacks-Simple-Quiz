import tkinter as tk
from tkinter import messagebox

# Quiz Data
quiz = [
    {"question": "What is the capital of India?", "answer": "New Delhi"},
    {"question": "Which planet is known as the Red Planet?", "answer": "Mars"},
    {"question": "What is 5 + 7?", "answer": "12"},
    {"question": "Who wrote 'Hamlet'?", "answer": "Shakespeare"},
    {"question": "What is the boiling point of water (°C)?", "answer": "100"}
]

score = 0
question_index = 0

# GUI Setup
window = tk.Tk()
window.title("Simple Quiz Application")
window.geometry("500x300")

question_label = tk.Label(window, text="", font=("Arial", 14), wraplength=450)
question_label.pack(pady=30)

answer_entry = tk.Entry(window, font=("Arial", 12))
answer_entry.pack(pady=10)

submit_btn = tk.Button(window, text="Submit Answer", font=("Arial", 12))
submit_btn.pack(pady=10)


# Functions
def show_question():
    question_label.config(text=quiz[question_index]["question"])
    answer_entry.delete(0, tk.END)


def submit_answer():
    global score, question_index
    user_answer = answer_entry.get().strip()
    correct_answer = quiz[question_index]["answer"]

    if user_answer.lower() == correct_answer.lower():
        messagebox.showinfo("Result", "Correct!")
        score += 1
    else:
        messagebox.showinfo("Result", f"Wrong! Correct answer: {correct_answer}")

    question_index += 1
    if question_index < len(quiz):
        show_question()
    else:
        messagebox.showinfo("Quiz Completed", f"Your score: {score}/{len(quiz)}")
        window.destroy()


submit_btn.config(command=submit_answer)

show_question()  # show first question

window.mainloop()
