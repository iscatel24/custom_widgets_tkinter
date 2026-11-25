import tkinter
from tkinter import Tk


def fit_star(canvas, item_id, scale, padding=4):
    if canvas.bbox(item_id):
        x1,y1,x2,y2 = canvas.bbox(item_id)
        centerx = (x1 + x2)/2
        centery = (y1 + y2) / 2

        print(canvas.bbox(item_id))

        canvas.scale(item_id,centerx,centery,scale,scale)

        x1, y1, x2, y2 = canvas.bbox(item_id)
        print(canvas.bbox(item_id))
        canvas.move(item_id, padding - x1, padding - y1)
        print(canvas.bbox(item_id))
        x1, y1, x2, y2 = canvas.bbox(item_id)
        width = x2 - x1
        height = y2 - y1
        canvas.configure(height=padding + height + padding,width=padding +width + padding,bg ="black")



        # x1, y1, x2, y2 = canvas.bbox(item_id)
        # if canvas.bbox(item_id):
        #     centerx = ((x1 + x2)/2)
        #     centery = ((y1 + y2) / 2)
        #
        #     canvas.move(item_id,(width/2)-centerx,(height/2)-centery)




window = Tk()
canvas = tkinter.Canvas(window)
knob = canvas.create_oval(20, 100, 100, 20, fill="grey", outline="grey")
canvas.pack()

finnish = canvas.create_line(20, 100, 20, 20,fill="red")
canvas.move(finnish,110,0)

fit_star(canvas,knob,0.5)
button = tkinter.Button(window,text="test",command=lambda : fit_star(canvas,knob,0.6))

button.pack()
window.mainloop()

