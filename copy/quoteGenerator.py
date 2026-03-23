import tkinter as tk
import random
# QuoteGenerator - folder name
# QuoteGenerator.py - name of file
class QuoteGeneratorApp:
    def __init__(self, root, quotes):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("600x300")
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
            text="ПОЛУЧИТЬ ЦИТАТУ",
            command=self.show_random_quote,
            width=18,
            fg = "white",
            bg = "#4a2c69",
            font = ("Arial", 14, "bold")
        )
        self.new_quote_btn.pack()

        # Show one quote at start
        self.show_random_quote()

    def show_random_quote(self):
        quote = random.choice(self.quotes)
        self.quote_label.config(text=f"“{quote}”")

if __name__ == "__main__":
    sample_quotes = [
        "Красота нужна нам, чтобы нас любили мужчины; а глупость – чтобы мы любили мужчин.",
        "Жизнь слишком коротка, чтобы тратить ее на диеты, жадных мужчин и плохое настроение. ",
        "Я не толстый, я просто такой красивый, что выхожу за рамки. ",
        "Бывают люди, которым вредно помогать: чем больше для них делают, тем менее они склонны делать для себя сами.",
        "Я понял, в чем ваша беда. Вы слишком серьезны. Умное лицо – это еще не признак ума, господа. Все глупости на земле делаются именно с этим выражением лица... Улыбайтесь, господа... Улыбайтесь.",
        "Было нечего надеть, стало некуда носить.",
        "Для начала они прочли лекцию насчет трезвости, но выручили такие гроши, что даже на выпивку не хватило."
    ]

    root = tk.Tk()
    app = QuoteGeneratorApp(root, sample_quotes)
    root.mainloop()
