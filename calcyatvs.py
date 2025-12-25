import tkinter as tk
from math import *
from tkinter import messagebox

def buttonclick(n):
    global a
    a += n
    text.set(a)


def eq():
    global a
    if var.get() == 'degree':
        global a
        b = a.split("(")
        func = b[0]
        b = b[-1]
        b = b[:-1]
        if (('sin' in func) or ('cos' in func) or ('tan' in func)):
            print(b)
            text.set(eval("round("+func+"(radians("+b+"))"+",2)"))
        else:
            text.set(eval(a))
        a = " "
    elif var.get() == 'radian':
        text.set(eval(a))


def clear():
    global a
    a = " "
    text.set(a)


def sq():
    global a
    a = text.get()
    text.set(int(a) ** 2)
    a = ""


def cb():
    global a
    a = text.get()
    text.set(int(a) ** 3)
    a = ""


def cbrt():
    global a
    a = text.get()
    text.set(int(a) ** (1 / 3))
    a = ""


def back():
    global a
    a = text.get()
    a = a[:-1]
    text.set(a)


def standard():
    root.geometry("360x293")

def scientific():
    root.geometry("530x293")

def mode():
    print(var.get())





root = tk.Tk()
root.geometry("367x293")
root.resizable(width = False,height = False)
root.config(bg='grey')
root.pack_propagate(0)
a = ""
root.resizable(width=False, height=False)
root.config(bg='grey')
root.pack_propagate(0)

text = tk.StringVar()
e = tk.Entry(root, font="Arial 28", justify='right', width=17, textvariable=text)
e.grid(row=0, columnspan=4)

def rad_mode():
    bsin = tk.Button(root, text="sin(", font="Arial 14", padx=25, pady=2, command=lambda: buttonclick("sin("))
    bcos = tk.Button(root, text="cos(", font="Arial 14", padx=23, pady=2, command=lambda: buttonclick("cos("))
    btan = tk.Button(root, text="tan(", font="Arial 14", padx=26, pady=2, command=lambda: buttonclick("tan("))
    bsin.grid(row=1, column=4)
    bcos.grid(row=2, column=4)
    btan.grid(row=3, column=4)

def deg_mode():
    bsin = tk.Button(root, text="sin(", font="Arial 14", padx=25, pady=2, command=lambda: buttonclick("sin("))
    bcos = tk.Button(root, text="cos(", font="Arial 14", padx=23, pady=2, command=lambda: buttonclick("cos("))
    btan = tk.Button(root, text="tan(", font="Arial 14", padx=26, pady=2, command=lambda: buttonclick("tan("))
    bsin.grid(row=1, column=4)
    bcos.grid(row=2, column=4)
    btan.grid(row=3, column=4)


b7 = tk.Button(root, text="7", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("7"))
b8 = tk.Button(root, text="8", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("8"))
b9 = tk.Button(root, text="9", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("9"))
b4 = tk.Button(root, text="4", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("4"))
b5 = tk.Button(root, text="5", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("5"))
b6 = tk.Button(root, text="6", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("6"))
b1 = tk.Button(root, text="1", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("1"))
b2 = tk.Button(root, text="2", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("2"))
b3 = tk.Button(root, text="3", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("3"))
b0 = tk.Button(root, text="0", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("0"))
badd = tk.Button(root, text="+", font="Arial 14", padx=32, pady=2, command=lambda: buttonclick("+"))
bsub = tk.Button(root, text="-", font="Arial 14", padx=34.45, pady=2, command=lambda: buttonclick("-"))
bmul = tk.Button(root, text="*", font="Arial 14", padx=34, pady=2, command=lambda: buttonclick("*"))
bdiv = tk.Button(root, text="/", font="Arial 14", padx=35, pady=2, command=lambda: buttonclick("/"))
bsq = tk.Button(root, text="sq", font="Arial 14", padx=28, pady=2, command=sq)
bsqrt = tk.Button(root, text="rt", font="Arial 14", padx=33, pady=2, command=lambda: buttonclick("sqrt("))
bbo = tk.Button(root, text="(", font="Arial 14", padx=35, pady=2, command=lambda: buttonclick("("))
bbc = tk.Button(root, text=")", font="Arial 14", padx=35.4, pady=2, command=lambda: buttonclick(")"))
beq = tk.Button(root, text="=", font="Arial 14", padx=32, pady=2, command=eq)
bclr = tk.Button(root, text="clr", font="Arial 14", padx=28, pady=2, command=clear)
bcb = tk.Button(root, text="cb", font="Arial 14", padx=28.3, pady=2, command=cb)
bcbrt = tk.Button(root, text="crt", font="Arial 14", padx=27, pady=2, command=cbrt)
bback = tk.Button(root, text="\u2190", font="Arial 14", padx=29.3, pady=2, command=back)
bdot = tk.Button(root, text=".", font="Arial 14", padx=35.5, pady=2, command=lambda: buttonclick("."))
var = tk.StringVar()
degree_rb = tk.Radiobutton(root,text = 'degree',value = 'degree',variable = var,command = deg_mode)
radians_rb = tk.Radiobutton(root,text = 'radian',value = 'radian',variable = var,command = rad_mode)
bsin = tk.Button(root, text="sin(", font="Arial 14", padx=26, pady=2, command=lambda: buttonclick("sin("))
bcos = tk.Button(root, text="cos(", font="Arial 14", padx=23, pady=2, command=lambda: buttonclick("cos("))
btan = tk.Button(root, text="tan(", font="Arial 14", padx=26, pady=2, command=lambda: buttonclick("tan("))
blog = tk.Button(root, text="log(", font="Arial 14", padx=25, pady=2, command=lambda: buttonclick("log("))
bdot = tk.Button(root, text=".", font="Arial 14", padx=35, pady=2, command=lambda: buttonclick("."))
bexp = tk.Button(root, text="exp", font="Arial 14", padx=26, pady=2, command=lambda: buttonclick("exp("))
var.set('radian')

b7.grid(row=1, column=0)
b8.grid(row=1, column=1)
b9.grid(row=1, column=2)
b4.grid(row=2, column=0)
b5.grid(row=2, column=1)
b6.grid(row=2, column=2)
b1.grid(row=3, column=0)
b2.grid(row=3, column=1)
b3.grid(row=3, column=2)
b0.grid(row=4, column=0)
badd.grid(row=1, column=3)
bsub.grid(row=2, column=3)
bmul.grid(row=3, column=3)
bdiv.grid(row=4, column=3)
bsq.grid(row=4, column=1)
bsqrt.grid(row=4, column=2)
bbo.grid(row=5, column=0)
bbc.grid(row=5, column=1)
bcb.grid(row=5, column=2)
bcbrt.grid(row=5, column=3)
bdot.grid(row=6, column=0)
bback.grid(row=6, column=1)
bclr.grid(row=6, column=2)
beq.grid(row=6, column=3)
bsin.grid(row=1, column=4)
bcos.grid(row=2, column=4)
btan.grid(row=3, column=4)
blog.grid(row=4, column=4)
bdot.grid(row=6, column=0)
bexp.grid(row=5, column=4)
degree_rb.grid(row = 0,column = 4)
radians_rb.grid(row = 0,column = 5)

def about():
    messagebox.showinfo("About",
                        "Hello!Welcome to calculator for Python!This application has two calculators:a scientific one and a standard one.Click on the scientific option to enable the scientific calculator and the standard option to enable standard calculator.")



menubar = tk.Menu(root)
filemenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="View", menu=filemenu)
filemenu.add_command(label="Standard",command = standard)
filemenu.add_command(label="Scientific",command = scientific)
filemenu.add_separator()
filemenu.add_command(label="Exit")
helpmenu = tk.Menu(menubar,tearoff = 0)
menubar.add_cascade(label="Help", menu=helpmenu)
helpmenu.add_command(label="About",command = about)
root.config(menu=menubar)
root.mainloop()