from tkinter import *
import random

# ---------------- WINDOW ---------------- #

root = Tk()
root.title("Python Quiz Game")
root.geometry("700x500")
root.config(bg="#0f172a")
root.resizable(False, False)

# ---------------- QUESTIONS ---------------- #

questions = [
    {
        "question": "Which keyword is used to create a function in Python?",
        "options": ["func", "define", "def"],
        "answer": "def"
    },

    {
        "question": "Which data type stores True or False?",
        "options": ["String", "Boolean", "Float"],
        "answer": "Boolean"
    },

    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*"],
        "answer": "#"
    },

    {
        "question": "Which function gives length of list/string?",
        "options": ["size()", "len()", "count()"],
        "answer": "len()"
    },

    {
        "question": "Which collection stores unique values?",
        "options": ["List", "Tuple", "Set"],
        "answer": "Set"
    }
]

random.shuffle(questions)

# ---------------- VARIABLES ---------------- #

question_index = 0
score = 0
time_left = 10
timer_id = None

# ---------------- FUNCTIONS ---------------- #

def start_timer():
    global time_left, timer_id

    timer_label.config(text=f"Time Left: {time_left}s")

    if time_left > 0:
        time_left -= 1
        timer_id = root.after(1000, start_timer)

    else:
        result_label.config(
            text="⏰ Time Up!",
            fg="orange"
        )

        disable_buttons()
        root.after(1000, next_question)


def reset_timer():
    global time_left, timer_id

    if timer_id:
        root.after_cancel(timer_id)

    time_left = 10
    start_timer()


def load_question():
    global question_index

    reset_timer()

    q = questions[question_index]

    question_label.config(
        text=f"Q{question_index + 1}. {q['question']}"
    )

    option1.config(
        text=q["options"][0],
        bg="#1e293b",
        command=lambda: check_answer(q["options"][0], option1)
    )

    option2.config(
        text=q["options"][1],
        bg="#1e293b",
        command=lambda: check_answer(q["options"][1], option2)
    )

    option3.config(
        text=q["options"][2],
        bg="#1e293b",
        command=lambda: check_answer(q["options"][2], option3)
    )

    result_label.config(text="")
    score_label.config(text=f"Score: {score}")


def check_answer(selected, button):
    global score

    disable_buttons()

    correct_answer = questions[question_index]["answer"]

    if selected == correct_answer:
        score += 1

        button.config(bg="green")

        result_label.config(
            text="✅ Correct Answer",
            fg="lightgreen"
        )

    else:
        button.config(bg="red")

        result_label.config(
            text=f"❌ Correct: {correct_answer}",
            fg="tomato"
        )

    score_label.config(text=f"Score: {score}")

    root.after(1000, next_question)


def disable_buttons():
    option1.config(state=DISABLED)
    option2.config(state=DISABLED)
    option3.config(state=DISABLED)


def enable_buttons():
    option1.config(state=NORMAL)
    option2.config(state=NORMAL)
    option3.config(state=NORMAL)


def next_question():
    global question_index

    question_index += 1

    if question_index < len(questions):

        enable_buttons()
        load_question()

    else:
        show_result()


def show_result():

    question_label.config(
        text=f"🎉 Quiz Finished\n\nYour Score: {score}/{len(questions)}"
    )

    timer_label.pack_forget()

    option1.pack_forget()
    option2.pack_forget()
    option3.pack_forget()

    result_label.config(text="")

    restart_btn.pack(pady=20)


def restart_quiz():
    global question_index, score

    question_index = 0
    score = 0

    random.shuffle(questions)

    option1.pack(pady=10)
    option2.pack(pady=10)
    option3.pack(pady=10)

    restart_btn.pack_forget()

    enable_buttons()
    load_question()

# ---------------- UI ---------------- #

title_label = Label(
    root,
    text="Python Quiz Game",
    font=("Arial", 24, "bold"),
    bg="#0f172a",
    fg="white"
)
title_label.pack(pady=20)

score_label = Label(
    root,
    text="Score: 0",
    font=("Arial", 14, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
score_label.pack()

timer_label = Label(
    root,
    text="Time Left: 10s",
    font=("Arial", 14, "bold"),
    bg="#0f172a",
    fg="#facc15"
)
timer_label.pack(pady=5)

question_label = Label(
    root,
    text="Question",
    font=("Arial", 18),
    wraplength=600,
    justify="center",
    bg="#0f172a",
    fg="white"
)
question_label.pack(pady=30)

button_style = {
    "font": ("Arial", 13),
    "width": 30,
    "height": 2,
    "bg": "#1e293b",
    "fg": "white",
    "activebackground": "#38bdf8",
    "activeforeground": "black",
    "bd": 0,
    "cursor": "hand2"
}

option1 = Button(root, **button_style)
option1.pack(pady=10)

option2 = Button(root, **button_style)
option2.pack(pady=10)

option3 = Button(root, **button_style)
option3.pack(pady=10)

result_label = Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#0f172a"
)
result_label.pack(pady=10)

restart_btn = Button(
    root,
    text="Restart Quiz",
    font=("Arial", 14, "bold"),
    bg="#22c55e",
    fg="white",
    bd=0,
    padx=20,
    pady=10,
    command=restart_quiz
)

# ---------------- START ---------------- #

load_question()

root.mainloop()


