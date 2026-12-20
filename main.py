
import tkinter as tk

root = tk.Tk()

root.title("My App")
root.geometry("550x900")
root.resizable(False, False)

# Original Tkinter Widgets

main_lbl = tk.Label(root, text="Number 1")
main_lbl.pack()

num1 = tk.Entry(root)
num1.pack()

main_lbl2 = tk.Label(root, text="Number 2")
main_lbl2.pack()

num2 = tk.Entry(root)
num2.pack()

login_btn = tk.Button(root, text="Add")
login_btn.pack()

res = tk.Label(root, text="Result")
res.pack()


# New Widget 1: LabelFrame

new_frame = tk.LabelFrame(root, text="New Tkinter Widgets")
new_frame.pack(padx=10, pady=10, fill="both")


# New Widget 2: Checkbutton

check_var = tk.IntVar()

check = tk.Checkbutton(
    new_frame,
    text="I like Python",
    variable=check_var
)
check.pack()


# New Widget 3 and 4: Radiobutton

gender = tk.StringVar(value="Male")

radio1 = tk.Radiobutton(
    new_frame,
    text="Male",
    variable=gender,
    value="Male"
)
radio1.pack()

radio2 = tk.Radiobutton(
    new_frame,
    text="Female",
    variable=gender,
    value="Female"
)
radio2.pack()


# New Widget 5: OptionMenu

department = tk.StringVar(value="Computer Science")

option = tk.OptionMenu(
    new_frame,
    department,
    "Computer Science",
    "Software Engineering",
    "IT"
)
option.pack()


# New Widget 6: Spinbox

age = tk.Spinbox(new_frame, from_=18, to=40)
age.pack()


# New Widget 7: Scale

scale = tk.Scale(
    new_frame,
    from_=0,
    to=100,
    orient=tk.HORIZONTAL,
    label="Select Marks"
)
scale.pack()


# New Widget 8: Listbox

listbox = tk.Listbox(new_frame, height=3)

listbox.insert(1, "Python")
listbox.insert(2, "Java")
listbox.insert(3, "C++")

listbox.pack()


# New Widget 9: Text

text_box = tk.Text(new_frame, height=3, width=40)
text_box.pack()

text_box.insert("1.0", "Write your comments here...")


# New Widget 10: Canvas

canvas = tk.Canvas(
    new_frame,
    width=250,
    height=50,
    bg="lightblue"
)
canvas.pack()

canvas.create_oval(
    20, 10, 60, 45,
    fill="blue"
)


# New Widget 11: Message

message = tk.Message(
    new_frame,
    text="Welcome to Tkinter Widget Demonstration!",
    width=400
)
message.pack()


root.mainloop()
