import tkinter as tk
import random

quotes = [
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Stay positive, work hard, make it happen.", "Unknown"),
    ("Every day is a new beginning.", "Unknown")
]

def new_quote():
    quote, author = random.choice(quotes)
    quote_label.config(text=quote)
    author_label.config(text="- " + author)

root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("600x400")
root.configure(bg="#EAF6FF")

quote_label = tk.Label(
    root,
    text="",
    wraplength=500,
    font=("Arial", 16, "bold"),
    bg="#EAF6FF"
)
quote_label.pack(pady=30)

author_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "italic"),
    bg="#EAF6FF"
)
author_label.pack()

button = tk.Button(
    root,
    text="New Quote",
    command=new_quote,
    font=("Arial", 12)
)
button.pack(pady=20)
new_quote()
root.mainloop()