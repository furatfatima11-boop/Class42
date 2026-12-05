from tkinter import *
from tkinter import messagebox
root = Tk()
root.geometry("200x200")
def msgbox():
    messagebox.showwarning("Alert","Stop! Threat Found.")
button = Button(root, text="Scan for virus", command =msgbox)
button.place(x=40,y=80)
root.mainloop()