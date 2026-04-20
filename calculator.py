import tkinter as tk

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="],
]

RIGHT_SYMBOLS = ["÷", "×", "-", "+", "="]
TOP_SYMBOLS = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_orange = "#FF9500"
color_dark_gray = "#505050"
color_white = "white"

window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tk.Frame(window, bg=color_black)
frame.pack(fill="both", expand=True)

display_value = tk.StringVar(value="0")
label = tk.Label(
    frame,
    textvariable=display_value,
    font=("Arial", 45),
    bg=color_black,
    fg=color_white,
    anchor="e",
    padx=10,
)
label.grid(row=0, column=0, columnspan=column_count, sticky="we", pady=(10, 20))

current_input = "0"
first_operand = None
operation = None
reset_next_input = False


def update_display(value):
    display_value.set(value)


def clear_all():
    global current_input, first_operand, operation, reset_next_input
    current_input = "0"
    first_operand = None
    operation = None
    reset_next_input = False
    update_display(current_input)


def remove_zero_decimal(num):
    if num == int(num):
        return str(int(num))
    return str(num)


def calculate_result(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "×":
        return a * b
    if op == "÷":
        return a / b
    return b


def button_clicked(value):
    global current_input, first_operand, operation, reset_next_input

    if value in RIGHT_SYMBOLS:
        if value == "=":
            if operation is not None and first_operand is not None:
                second_operand = float(current_input)
                result = calculate_result(first_operand, second_operand, operation)
                current_input = remove_zero_decimal(result)
                update_display(current_input)
                first_operand = None
                operation = None
                reset_next_input = True
        elif value == "√":
            try:
                result = float(current_input)
                if result < 0:
                    current_input = "Error"
                else:
                    current_input = remove_zero_decimal(result ** 0.5)
            except ValueError:
                current_input = "Error"
            update_display(current_input)
            reset_next_input = True
        else:
            if operation is not None and not reset_next_input:
                second_operand = float(current_input)
                first_operand = calculate_result(first_operand, second_operand, operation)
                update_display(remove_zero_decimal(first_operand))
            else:
                first_operand = float(current_input)
            operation = value
            reset_next_input = True

    elif value in TOP_SYMBOLS:
        if value == "AC":
            clear_all()
        elif value == "+/-":
            try:
                result = float(current_input) * -1
                current_input = remove_zero_decimal(result)
            except ValueError:
                current_input = "0"
            update_display(current_input)
        elif value == "%":
            try:
                result = float(current_input) / 100
                current_input = remove_zero_decimal(result)
            except ValueError:
                current_input = "0"
            update_display(current_input)
            reset_next_input = True

    else:
        if reset_next_input or current_input == "Error":
            current_input = "0"
            reset_next_input = False

        if value == ".":
            if "." not in current_input:
                current_input += "."
        else:
            if current_input == "0":
                current_input = value
            else:
                current_input += value
        update_display(current_input)


for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tk.Button(
            frame,
            
            text=value,
            font=("Arial", 30),
            width=4,
            height=2,
            command=lambda value=value: button_clicked(value),
        )

        if value in TOP_SYMBOLS:
            button.config(bg=color_light_gray, fg=color_black)
        elif value in RIGHT_SYMBOLS:
            button.config(bg=color_orange, fg=color_white)
        else:
            button.config(bg=color_dark_gray, fg=color_white)

        button.grid(row=row + 1, column=column, sticky="nsew", padx=5, pady=5)

for column in range(column_count):
    frame.grid_columnconfigure(column, weight=1)

for row in range(row_count + 1):
    frame.grid_rowconfigure(row, weight=1)

window.geometry("360x560")
window.mainloop()
