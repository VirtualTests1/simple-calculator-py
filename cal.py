from tkinter import *
import math

root = Tk()
root.title("科学计算器")
root.geometry("350x550")
root.minsize(350, 550)
root.resizable(True, True)
root.configure(bg="#1e1e2e")

root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

equation_text = ""
equation_label = StringVar()

def btn_click(number):
    global equation_text
    equation_text = equation_text + str(number)
    equation_label.set(equation_text)

def backspace():
    global equation_text
    equation_text = equation_text[:-1]
    equation_label.set(equation_text)

def clear():
    global equation_text
    equation_label.set("")
    equation_text = ""

def square():
    global equation_text
    try:
        result = str(float(eval(equation_text)) ** 2)
        equation_label.set(result)
        equation_text = result
    except:
        equation_label.set("error")
        equation_text = ""

def square_root():
    global equation_text
    try:
        result = str(math.sqrt(float(eval(equation_text))))
        equation_label.set(result)
        equation_text = result
    except:
        equation_label.set("error")
        equation_text = ""

def calculate():
    global equation_text
    try:
        total = str(eval(equation_text))
        equation_label.set(total)
        equation_text = total
    except SyntaxError:
        equation_label.set("syntax error")
        equation_text = ""
    except ZeroDivisionError:
        equation_label.set("divide by zero")
        equation_text = ""
    except:
        equation_label.set("error")
        equation_text = ""

def key_press(event):
    global equation_text
    key = event.char
    if key.isdigit() or key in "+-*/.%()":
        btn_click(key)
    elif event.keysym == "Return" or key == "=":
        calculate()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape" or key == "c" or key == "C":
        clear()

main_frame = Frame(root, bg="#1e1e2e")
main_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

main_frame.rowconfigure(0, weight=1)
main_frame.rowconfigure(1, weight=5)
main_frame.columnconfigure(0, weight=1)

display_frame = Frame(main_frame, bg="#2d2d3f", relief="flat")
display_frame.grid(row=0, column=0, sticky="nsew", pady=(0, 10))

display_frame.rowconfigure(0, weight=1)
display_frame.columnconfigure(0, weight=1)

label = Label(
    display_frame,
    textvariable=equation_label,
    bg="#2d2d3f",
    fg="#ffffff",
    font=("Arial", 24),
    anchor="e",
    padx=15,
    pady=15,
    relief="flat"
)
label.grid(row=0, column=0, sticky="nsew")

btnframe = Frame(main_frame, bg="#1e1e2e")
btnframe.grid(row=1, column=0, sticky="nsew")

for i in range(5):
    btnframe.columnconfigure(i, weight=1)

for i in range(5):
    btnframe.rowconfigure(i, weight=1)

btn_style = {
    "font": ("Arial", 14, "bold"),
    "relief": "flat",
    "bd": 0,
    "cursor": "hand2"
}

btn_clear = Button(btnframe, text="C", command=clear, bg="#f38ba8", fg="#1e1e2e", activebackground="#eba0ac", **btn_style)
btn_backspace = Button(btnframe, text="⌫", command=backspace, bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)
btn_modulus = Button(btnframe, text="%", command=lambda: btn_click("%"), bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)
btn_divide = Button(btnframe, text="/", command=lambda: btn_click("/"), bg="#89b4fa", fg="#1e1e2e", activebackground="#b4befe", **btn_style)
btn_sqrt = Button(btnframe, text="√", command=square_root, bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)

btn_clear.grid(row=0, column=0, sticky="nsew", padx=3, pady=3)
btn_backspace.grid(row=0, column=1, sticky="nsew", padx=3, pady=3)
btn_modulus.grid(row=0, column=2, sticky="nsew", padx=3, pady=3)
btn_divide.grid(row=0, column=3, sticky="nsew", padx=3, pady=3)
btn_sqrt.grid(row=0, column=4, sticky="nsew", padx=3, pady=3)

btn7 = Button(btnframe, text="7", command=lambda: btn_click(7), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn8 = Button(btnframe, text="8", command=lambda: btn_click(8), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn9 = Button(btnframe, text="9", command=lambda: btn_click(9), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn_multiply = Button(btnframe, text="×", command=lambda: btn_click("*"), bg="#89b4fa", fg="#1e1e2e", activebackground="#b4befe", **btn_style)
btn_square = Button(btnframe, text="x²", command=square, bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)

btn7.grid(row=1, column=0, sticky="nsew", padx=3, pady=3)
btn8.grid(row=1, column=1, sticky="nsew", padx=3, pady=3)
btn9.grid(row=1, column=2, sticky="nsew", padx=3, pady=3)
btn_multiply.grid(row=1, column=3, sticky="nsew", padx=3, pady=3)
btn_square.grid(row=1, column=4, sticky="nsew", padx=3, pady=3)

btn4 = Button(btnframe, text="4", command=lambda: btn_click(4), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn5 = Button(btnframe, text="5", command=lambda: btn_click(5), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn6 = Button(btnframe, text="6", command=lambda: btn_click(6), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn_minus = Button(btnframe, text="-", command=lambda: btn_click("-"), bg="#89b4fa", fg="#1e1e2e", activebackground="#b4befe", **btn_style)
btn_lparen = Button(btnframe, text="(", command=lambda: btn_click("("), bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)

btn4.grid(row=2, column=0, sticky="nsew", padx=3, pady=3)
btn5.grid(row=2, column=1, sticky="nsew", padx=3, pady=3)
btn6.grid(row=2, column=2, sticky="nsew", padx=3, pady=3)
btn_minus.grid(row=2, column=3, sticky="nsew", padx=3, pady=3)
btn_lparen.grid(row=2, column=4, sticky="nsew", padx=3, pady=3)

btn1 = Button(btnframe, text="1", command=lambda: btn_click(1), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn2 = Button(btnframe, text="2", command=lambda: btn_click(2), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn3 = Button(btnframe, text="3", command=lambda: btn_click(3), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn_plus = Button(btnframe, text="+", command=lambda: btn_click("+"), bg="#89b4fa", fg="#1e1e2e", activebackground="#b4befe", **btn_style)
btn_rparen = Button(btnframe, text=")", command=lambda: btn_click(")"), bg="#45475a", fg="#cdd6f4", activebackground="#585b70", **btn_style)

btn1.grid(row=3, column=0, sticky="nsew", padx=3, pady=3)
btn2.grid(row=3, column=1, sticky="nsew", padx=3, pady=3)
btn3.grid(row=3, column=2, sticky="nsew", padx=3, pady=3)
btn_plus.grid(row=3, column=3, sticky="nsew", padx=3, pady=3)
btn_rparen.grid(row=3, column=4, sticky="nsew", padx=3, pady=3)

btn0 = Button(btnframe, text="0", command=lambda: btn_click(0), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn_decimal = Button(btnframe, text=".", command=lambda: btn_click("."), bg="#313244", fg="#cdd6f4", activebackground="#45475a", **btn_style)
btn_equal = Button(btnframe, text="=", command=calculate, bg="#a6e3a1", fg="#1e1e2e", activebackground="#94e2d5", **btn_style)

btn0.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)
btn_decimal.grid(row=4, column=2, sticky="nsew", padx=3, pady=3)
btn_equal.grid(row=4, column=3, columnspan=2, sticky="nsew", padx=3, pady=3)

root.bind("<Key>", key_press)

root.mainloop()
