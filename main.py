import random

quotes = [
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Stay positive, work hard, make it happen.", "Unknown"),
    ("Every day is a new beginning.", "Unknown")
]

quote, author = random.choice(quotes)

print("\nRandom Quote")
print("------------------------")
print(quote)
print("- " + author)