from tkinter import *
window = Tk()
window.geometry("100x100")
def handelkeypress(event):
    """Print the character associated with the key press"""
    print(event.char)
window.bind("<Key>",handelkeypress)
def handelclick(event):
    print("\nThe button was clicked")
button = Button(text="Click me")
button.pack()
button.bind("<Button-1>",handelclick)
window.mainloop()