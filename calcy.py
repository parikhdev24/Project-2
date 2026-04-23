import tkinter as tk
from math import *

BG_COLOR = "#000000"
BTN_DARK = "#333333"
BTN_LIGHT = "#A5A5A5"
BTN_ORANGE = "#FF9F0A"
TEXT_COLOR = "white"

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.configure(bg=BG_COLOR)
        self.root.geometry("280x500")

        self.expression = ""
        self.history = []

        # Top bar
        top_frame = tk.Frame(root, bg=BG_COLOR)
        top_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(top_frame, text="History", command=self.show_history,
                  bg=BTN_LIGHT, fg="black", bd=0).pack(side=tk.LEFT)

        # Display
        self.display = tk.Entry(root, font=("Helvetica", 28),
                                bg=BG_COLOR, fg=TEXT_COLOR,
                                bd=0, justify='right',
                                insertbackground='white')
        self.display.pack(fill=tk.BOTH, ipadx=8, ipady=20, padx=10, pady=10)

        self.frame = tk.Frame(root, bg=BG_COLOR)
        self.frame.pack()

        self.create_buttons()
        self.bind_keys()

    # ✅ FIXED KEYBOARD INPUT
    def bind_keys(self):
        for key in "0123456789":
            self.root.bind_all(key, lambda e, k=key: self.click(k))

        for key in ['+', '-', '*', '/', '.']:
            self.root.bind_all(key, lambda e, k=key: self.click(k))

        self.root.bind_all('<Return>', lambda e: self.evaluate())
        self.root.bind_all('<BackSpace>', lambda e: self.backspace())
        self.root.bind_all('<Escape>', lambda e: self.clear())

    def click(self, value):
        self.expression += str(value)
        self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.update_display()

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_display()

    # ✅ SAFE EVAL
    def evaluate(self):
        try:
            result = str(eval(self.expression, {"__builtins__": None}, vars()))
            self.history.append(self.expression + " = " + result)
            self.expression = result
            self.update_display()
        except:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")
            self.expression = ""

    def show_history(self):
        win = tk.Toplevel(self.root)
        win.title("History")
        win.configure(bg=BG_COLOR)
        text = tk.Text(win, bg=BG_COLOR, fg="white")
        text.pack(fill=tk.BOTH)
        for item in self.history:
            text.insert(tk.END, item + "\n")

    def create_button(self, parent, text, command, bg, fg="white"):
        return tk.Button(parent, text=text, command=command,
                         bg=bg, fg=fg,
                         font=("Helvetica", 16),
                         bd=0, width=4, height=2)

    def create_buttons(self):
        buttons = [
            ('C', self.clear, BTN_LIGHT, 'black'), ('√', lambda: self.click('sqrt('), BTN_LIGHT, 'black'),
            ('x²', lambda: self.click('**2'), BTN_LIGHT, 'black'), ('/', lambda: self.click('/'), BTN_ORANGE),

            ('7', lambda: self.click('7'), BTN_DARK), ('8', lambda: self.click('8'), BTN_DARK),
            ('9', lambda: self.click('9'), BTN_DARK), ('*', lambda: self.click('*'), BTN_ORANGE),

            ('4', lambda: self.click('4'), BTN_DARK), ('5', lambda: self.click('5'), BTN_DARK),
            ('6', lambda: self.click('6'), BTN_DARK), ('-', lambda: self.click('-'), BTN_ORANGE),

            ('1', lambda: self.click('1'), BTN_DARK), ('2', lambda: self.click('2'), BTN_DARK),
            ('3', lambda: self.click('3'), BTN_DARK), ('+', lambda: self.click('+'), BTN_ORANGE),

            ('0', lambda: self.click('0'), BTN_DARK), ('00', lambda: self.click('00'), BTN_DARK), ('.', lambda: self.click('.'), BTN_DARK),
            ('=', self.evaluate, BTN_ORANGE),

            ('sin', lambda: self.click('sin('), BTN_LIGHT, 'black'),
            ('cos', lambda: self.click('cos('), BTN_LIGHT, 'black'),
            ('tan', lambda: self.click('tan('), BTN_LIGHT, 'black'),
        ]

        row = 0
        col = 0

        for item in buttons:
            text, cmd, color = item[0], item[1], item[2]
            fg = item[3] if len(item) > 3 else 'white'

            btn = self.create_button(self.frame, text, cmd, color, fg)
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

            col += 1
            if col > 3:
                col = 0
                row += 1

        for i in range(4):
            self.frame.columnconfigure(i, weight=1)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()