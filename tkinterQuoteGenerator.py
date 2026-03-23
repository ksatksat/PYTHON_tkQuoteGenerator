import tkinter as tk
import random # Folder: python_name/quote | File: quote.py
class QuoteGeneratorApp:
    def __init__(self, root, quotes):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("500x200")
        self.quotes = quotes
        # Label to display quotes
        self.quote_label = tk.Label(
            self.root,
            text="",
            wraplength=480,
            justify="center",
            font=("Helvetica", 14, "italic")
        )
        self.quote_label.pack(pady=20)
        # Button to get a new quote
        self.new_quote_btn = tk.Button(
            self.root,
            text="New Quote",
            command=self.show_random_quote,
            width=15
        )
        self.new_quote_btn.pack()
        # Show one quote at start
        self.show_random_quote()
    def show_random_quote(self):
        quote = random.choice(self.quotes)
        self.quote_label.config(text=f"“{quote}”") # ”  “ => they are located inside WIN+.

if __name__ == "__main__": # != < > <= >= ==
    sample_quotes = [
        "The best way to predict the future is to invent it. \U0001F60E",
        "Life is what happens when you're busy making other plans.\U0001F92A",
        "Do not watch the clock. Do what it does. Keep going.\U0001F60D",
        "The only limit to our realization of tomorrow is our doubts of today.\U0001F634",
        "In the middle of every difficulty lies opportunity.\U0001F976",
        "What you get by achieving your goals is not as important as what you become by achieving your goals.\U0001F920"
    ]
    root = tk.Tk()
    app = QuoteGeneratorApp(root, sample_quotes)
    root.mainloop()
