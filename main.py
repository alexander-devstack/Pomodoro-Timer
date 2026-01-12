from ctypes.wintypes import LANGID
from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text,  text="00:00")
    label.config(text="Timer")
    tick_mark.config(text="")
    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps+=1
    work_seconds = WORK_MIN * 60
    short_break_seconds = SHORT_BREAK_MIN * 60
    long_break_seconds =  LONG_BREAK_MIN * 60
    if reps % 8 == 0:
        count_down(long_break_seconds)
        label.config(text="Break", fg=GREEN)
    elif reps % 2 == 0:
        count_down(short_break_seconds)
        label.config(text="Break", fg=YELLOW)
    else:
        count_down(work_seconds)
        label.config(text="Work", fg=RED)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count / 60)
    count_seconds = count % 60
    if count_seconds==0:
        count_seconds="00"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_seconds}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        mark = ""
        work_sessions = math.floor(reps/2)
        for _ in range (work_sessions):
            mark+= "✔"
        tick_mark.config(text=mark)
# ---------------------------- UI SETUP ------------------------------- #
#window
window=Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=PINK)

#image
canvas = Canvas(width=200, height=224, bg=PINK, highlightthickness=0)
tomato_png=PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=tomato_png)
timer_text=canvas.create_text(100,130,text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=2,  row=2)

#labels
label=Label(text="Timer", fg=RED, bg=PINK, font=(FONT_NAME, 40 , "bold"))
label.grid(column=2, row=1)

tick_mark=Label(bg=PINK, font=(FONT_NAME, 14), fg=RED)
tick_mark.grid(column=2, row=4)

#buttons
start_button=Button(text="Start", command=start_timer)
start_button.grid(column=0, row=3)

reset_button=Button(text="Reset", command=reset)
reset_button.grid(column=3, row=3)



window.mainloop()