import tkinter
from tkinter import Tk


class ToggleSwitch:
    def __init__(self, canvas, knob):
        self.canvas = canvas
        self.knob = knob
        self.left_x = 10
        self.right_x = 90
        self.is_on = False
        self.target_x = None
        self.animating = False

    def toggle(self):
        if self.animating is False:
            target_x = self.left_x if self.is_on else self.right_x
            self.target_x = target_x
            self.animating = True
            self._step()
            print(self.is_on, self.animating)


    def _step(self):
        if self.canvas.coords(self.knob)[0] == self.target_x:
            self.is_on = not self.is_on
            self.animating = False
            print(self.canvas.coords(self.knob),self.is_on,self.animating)
            return self.is_on

        current_x = self.canvas.coords(self.knob)[0]
        distance = self.target_x - current_x
        dx = max(-6, min(6, distance))
        self.canvas.move(self.knob, dx, 0)

        self.canvas.after(100,self._step)

window = Tk()
canvas = tkinter.Canvas(window)
knob = canvas.create_oval(20, 100, 100, 20, fill="grey", outline="grey")
canvas.pack()

finnish = canvas.create_line(20, 100, 20, 20,fill="red")
canvas.move(finnish,110,0)

ts = ToggleSwitch(canvas,knob)

button = tkinter.Button(window,text="test",command=ts.toggle)

button.pack()
window.mainloop()