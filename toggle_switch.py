import tkinter as tk
from tkinter import Tk

window = Tk()

class Toggle_Switch():
    def __init__(self,root):
        self.canvas = tk.Canvas(window)

    def make_switch(self):
        switch1 = canvas.create_oval(20, 130, 130, 20, fill="gray", outline="gray", tags="ts")
        switch2 = canvas.create_oval(20, 130, 130, 20, fill="gray", outline="gray", tags="ts")
        canvas.move(switch2, 130, 0)
        switch3 = canvas.create_rectangle(70, 20, 210, 130, fill="gray", outline="gray", tags="ts")
        point1 = canvas.create_oval(20, 100, 100, 20, fill="grey", tags="ts", outline="grey")
        point2 = canvas.create_oval(20, 100, 100, 20, fill="grey", tags="ts", outline="grey")
        canvas.move(point2, 140, 15)
        canvas.move(point1, 20, 15)
        ins = canvas.create_oval(20, 100, 100, 20, fill="white", width=2)
        canvas.move(ins, 20, 15)
        text = canvas.create_text(138, 150, text="OFF", font=("Comic sans", 14, "bold"))


canvas = tk.Canvas(window)

switch1 = canvas.create_oval(20,130, 130, 20,fill="gray",outline="gray",tags="ts")
i  = canvas.create_oval(20,130, 130, 20,fill="gray",outline="gray",tags="ts")
canvas.move(i,130,0)
switch3 = canvas.create_rectangle(70, 20, 210, 130,fill="gray",outline="gray",tags="ts")
point1 = canvas.create_oval(20,100, 100, 20,fill="grey",tags="ts",outline="grey")
point2 = canvas.create_oval(20,100, 100, 20,fill="grey",tags="ts",outline="grey")
canvas.move(point2,140,15)
canvas.move(point1,20,15)
ins = canvas.create_oval(20,100, 100, 20,fill="white",width=2)
canvas.move(ins,20,15)
text = canvas.create_text(138,150,text="OFF",font=("Comic sans", 14, "bold"))

def move_on():
    if canvas.bbox(ins) == canvas.bbox(point2):
        canvas.itemconfigure(tagOrId="ts",fill="green",outline="green")
        canvas.itemconfigure(text,text="ON")
        return True
    canvas.move(ins, 10,0)
    canvas.after(20, move_on)




def move_off():
    if canvas.bbox(ins) == canvas.bbox(point1):
        canvas.itemconfigure(tagOrId="ts",fill="grey",outline="grey")
        canvas.itemconfigure(text,text="OFF")
        return False
    canvas.move(ins, -10,0)
    canvas.after(20, move_off)

#canvas.tag_bind("ts", "<Button-1>", lambda event: move_on())

def motion():
    if canvas.bbox(ins) == canvas.bbox(point1):
        canvas.tag_bind(ins, "<Button-1>", lambda event: move_on())
    elif canvas.bbox(ins) == canvas.bbox(point2):
        canvas.tag_bind(ins, "<Button-1>", lambda event: move_off())

canvas.tag_bind("ts", "<Enter>", lambda event: motion())









canvas.pack()

window.mainloop()