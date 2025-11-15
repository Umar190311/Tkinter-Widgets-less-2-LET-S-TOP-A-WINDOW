#import neccessary libraries
from tkinter import *

#SEtting up main window
root = Tk()
root.geometry("400x300")
root.title("main")

#Function to open New (Top level) Window
def topwin():
    #SEtting up Top Window
    top = Toplevel()
    top.geometry("180x100")
    top.title("toplevel")
    #Adding a label widget to Top window
    l2 = Label(top, text="Thi is Top level Window")
    l2.pack()

    top.mainloop()

#ADding a label and button widget to Root (Main) Window
l = Label(root, text="This root window")
btn = Button(root, text="Click here to open another window", command=topwin)

#Arranging widgets
l.pack()
btn.pack()
root.mainloop()