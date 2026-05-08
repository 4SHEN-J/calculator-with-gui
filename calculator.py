import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        self.expression = ""
        self.result_var = tk.StringVar()

        # Display
        self.create_display()
        # Buttons
        self.create_buttons()
        # Bindings
        self.bind_keys()

    def create_display(self):
        display_frame = tk.Frame(self.root, height=100, bg="#2c3e50")
        display_frame.pack(expand=True, fill="both")

        display = tk.Entry(
            display_frame, 
            textvariable=self.result_var, 
            font=("Arial", 32, "bold"), 
            bg="#34495e", 
            fg="white", 
            bd=0, 
            justify="right",
            insertbackground="white"
        )
        display.pack(expand=True, fill="both", padx=10, pady=20)

    def create_buttons(self):
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(expand=True, fill="both")

        buttons = [
            'C', 'CE', '%', '/',
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+',
            '0', '.', '='
        ]

        # Button positions
        row = 0
        col = 0
        for button in buttons:
            action = lambda x=button: self.on_button_click(x)
            
            # Special styling for operators and equal
            bg_color = "#34495e"
            fg_color = "white"
            if button in ['/', '*', '-', '+', '=', '%']:
                bg_color = "#e67e22"
            elif button in ['C', 'CE']:
                bg_color = "#e74c3c"

            btn = tk.Button(
                button_frame, 
                text=button, 
                font=("Arial", 18, "bold"),
                bg=bg_color,
                fg=fg_color,
                activebackground="#1abc9c",
                activeforeground="white",
                bd=0,
                command=action
            )
            
            # Grid config
            if button == '0':
                btn.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=2, pady=2)
                col += 1
            elif button == '=':
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            else:
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

        # Configure grid weights
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == '=':
            self.calculate()
        elif char == 'C':
            self.expression = ""
            self.result_var.set("")
        elif char == 'CE':
            self.expression = self.expression[:-1]
            self.result_var.set(self.expression)
        elif char == '%':
            try:
                self.expression = str(eval(self.expression) / 100)
                self.result_var.set(self.expression)
            except:
                self.result_var.set("Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.result_var.set(self.expression)

    def calculate(self):
        if not self.expression:
            return
        try:
            # Simple eval for educational purposes
            result = eval(self.expression)
            # Remove trailing .0 if integer
            if result == int(result):
                result = int(result)
            self.result_var.set(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            self.result_var.set("Error: /0")
            self.expression = ""
        except Exception:
            self.result_var.set("Error")
            self.expression = ""

    def bind_keys(self):
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<Escape>", lambda e: self.on_button_click('C'))
        self.root.bind("<BackSpace>", lambda e: self.on_button_click('CE'))
        # Bind numbers and operators
        for char in "0123456789+-*/.%":
            self.root.bind(char, lambda e, c=char: self.on_button_click(c))

if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
