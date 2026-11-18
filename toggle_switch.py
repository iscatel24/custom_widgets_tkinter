import tkinter as tk
from tkinter import Tk

window = Tk()

canvas = tk.Canvas(window)

canvas.create_oval(20,110, 110, 20,fill="red")
canvas.create_oval(10,150, 150, 20,fill="red")





canvas.pack()

window.mainloop()