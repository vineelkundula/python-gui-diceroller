import tkinter as tk
import random
from dice_ascii import dice_funcs

root = tk.Tk()
root.title("ASCII Dice Roller")
root.geometry("300x400")

# Dice display
dice_label = tk.Label(root, text="", font=("Courier", 16), justify="left")
dice_label.pack(pady=20)

# Total games
total_games = 0
total_label = tk.Label(root, text="Games played: 0")
total_label.pack()

# Roll dice function
def roll_dice(num=1):
    global total_games
    total_games += 1

    result_text = ""
    for _ in range(num):
        roll = random.randint(1,6)
        result_text += dice_funcs[roll]() + "\n\n"

    dice_label.config(text=result_text)
    total_label.config(text=f"Games played: {total_games}")

# Buttons
btn1 = tk.Button(root, text="Roll 1 Dice", command=lambda: roll_dice(1))
btn1.pack(pady=5)

btn2 = tk.Button(root, text="Roll 2 Dice", command=lambda: roll_dice(2))
btn2.pack(pady=5)

quit_btn = tk.Button(root, text="Quit", command=root.destroy)
quit_btn.pack(pady=10)

root.mainloop()
