import tkinter as tk
import random

# Data
subjects = [
    "SRK",
    "Cockroach Janta Party",
    "Gen Z Azadi",
    "BJP",
    "Capround for HSC"
]

actions = [
    "supports",
    "opposes",
    "criticizes",
    "defends",
    "ignores"
]

places_or_things = [
    "at Amravati",
    "Upcoming ruling Party",
    "Will get soon",
    "hacking CJP",
    "available for 3 days"
]


def generate_headline():
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_things)

    headline = f"BREAKING NEWS:\n{subject} {action} {place}"

    headline_label.config(text=headline)


root = tk.Tk()
root.title("Fake News Headline Generator")
root.geometry("500x300")
root.configure(bg="black")


title_label = tk.Label(
    root,
    text="Fake News Generator",
    font=("Arial", 20, "bold"),
    bg="black",
    fg="red"
)
title_label.pack(pady=15)


headline_label = tk.Label(
    root,
    text="Click the button to generate headline",
    font=("Arial", 14),
    wraplength=450,
    bg="black",
    fg="white"
)
headline_label.pack(pady=30)


generate_btn = tk.Button(
    root,
    text="Generate Headline",
    font=("Arial", 12, "bold"),
    command=generate_headline,
    bg="red",
    fg="white"
)
generate_btn.pack(pady=10)


exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12),
    command=root.quit
)
exit_btn.pack(pady=10)


root.mainloop()