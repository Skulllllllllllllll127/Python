import tkinter as tk
import random

# Main window
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("400x300")
window.config(bg="lightblue")

# Game choices
choices = ["Rock", "Paper", "Scissors"]

# Function to play game
def play(user_choice):
    comp_choice = random.choice(choices)
    result = ""

    if user_choice == comp_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result = "You Win! 🎉"
    else:
        result = "You Lose! 😢"

    result_label.config(text=f"You: {user_choice} | Computer: {comp_choice}\n{result}")

# UI Elements
title_label = tk.Label(window, text="Rock Paper Scissors", font=("Arial", 18), bg="lightblue")
title_label.pack(pady=10)

btn_frame = tk.Frame(window, bg="lightblue")
btn_frame.pack()

rock_btn = tk.Button(btn_frame, text="Rock", width=10, command=lambda: play("Rock"))
paper_btn = tk.Button(btn_frame, text="Paper", width=10, command=lambda: play("Paper"))
scissors_btn = tk.Button(btn_frame, text="Scissors", width=10, command=lambda: play("Scissors"))

rock_btn.grid(row=0, column=0, padx=10)
paper_btn.grid(row=0, column=1, padx=10)
scissors_btn.grid(row=0, column=2, padx=10)

result_label = tk.Label(window, text="", font=("Arial", 14), bg="lightblue")
result_label.pack(pady=20)

# Run the application
window.mainloop()
