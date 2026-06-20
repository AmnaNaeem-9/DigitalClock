# For Graphical User Interface
import tkinter as tk

# Provides Time related Functions
from time import strftime

root = tk.Tk()

# Title of window
root.title("Digital Clock")

def update_time():
    string = strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000, update_time)

# Label Object
label = tk.Label(
    root,
    font=('calibri', 50, 'bold'),
    background='blue',
    foreground='black'
)

label.pack(anchor='center')

update_time()

root.mainloop()