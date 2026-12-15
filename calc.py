
import tkinter as tk

# تنظیمات پنجره اصلی
root = tk.Tk()
root.title("ماشین حساب")
root.geometry("340x460")
root.resizable(False, False)
root.configure(bg="#202124")

expression = tk.StringVar()

# صفحه نمایش
display = tk.Entry(
    root,
    textvariable=expression,
    font=("Arial", 24),
    justify="right",
    bg="#303134",
    fg="white",
    insertbackground="white",
    bd=0
)
display.pack(fill="x", padx=15, pady=20, ipady=15)


# افزودن مقدار به صفحه نمایش
def click(value):
    if value == "^":
        expression.set(expression.get() + "**")
    else:
        expression.set(expression.get() + str(value))


# پاک کردن عبارت
def clear():
    expression.set("")


# حذف آخرین کاراکتر
def backspace():
    expression.set(expression.get()[:-1])


# محاسبه نتیجه
def calculate():
    try:
        result = eval(expression.get())
        expression.set(str(result))
    except:
        expression.set("خطا")


# دکمه های ماشین حساب
buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "^", "="],
    ["⌫", "", "", ""]
]


# ساخت دکمه ها
for row in buttons:

    frame = tk.Frame(root, bg="#202124")
    frame.pack(expand=True, fill="both")

    for item in row:

        if item == "":
            continue

        if item == "C":
            command = clear

        elif item == "⌫":
            command = backspace

        elif item == "=":
            command = calculate

        else:
            command = lambda x=item: click(x)

        btn = tk.Button(
            frame,
            text=item,
            font=("Arial", 18, "bold"),
            bg="#3c4043",
            fg="white",
            activebackground="#5f6368",
            activeforeground="white",
            bd=0,
            command=command
        )

        btn.pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )


# اجرای برنامه
root.mainloop()
