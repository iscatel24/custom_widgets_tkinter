import tkinter as tk
from tkinter import Tk


class ToggleSwitch():
    def __init__(self,root,tag,):
        self.canvas = tk.Canvas(root)
        self.switch1 = None
        self.switch2 = None
        self.switch3 = None
        self.point1 = None
        self.point2 = None
        self.ins = None
        self.text = None
        self.tag = tag
        self.current_font_size = 14
        self.state = False


    def make_switch(self):
        self.switch1 = self.canvas.create_oval(20, 130, 130, 20, fill="gray", outline="gray", tags=self.tag)
        self.switch2 = self.canvas.create_oval(20, 130, 130, 20, fill="gray", outline="gray", tags=self.tag)
        self.canvas.move(self.switch2, 130, 0)
        self.switch3 = self.canvas.create_rectangle(70, 20, 210, 130, fill="gray", outline="gray", tags=self.tag)
        self.point1 = self.canvas.create_oval(20, 100, 100, 20, fill="grey", tags=self.tag, outline="grey")
        self.point2 = self.canvas.create_oval(20, 100, 100, 20, fill="grey", tags=self.tag, outline="grey",)
        self.canvas.move(self.point2, 140, 15)
        self.canvas.move(self.point1, 20, 15)
        self.ins = self.canvas.create_oval(20, 100, 100, 20, fill="white", width=2)
        self.canvas.move(self.ins, 20, 15)
        self.text = self.canvas.create_text(138, 150, text="OFF", font=("Comic sans", self.current_font_size, "bold"))
        self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: self.move_on())
        self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: self.move_on())

    def move_on(self):
        if self.canvas.bbox(self.ins) == self.canvas.bbox(self.point2):
            self.canvas.itemconfigure(tagOrId=self.tag,fill="green",outline="green")
            self.canvas.itemconfigure(self.text,text="ON")
            self.motion()
            return True
        self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: None)
        self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: None)
        self.canvas.move(self.ins, 1,0)
        self.canvas.after(1, self.move_on)


    def move_off(self):
        if self.canvas.bbox(self.ins) == self.canvas.bbox(self.point1):
            self.canvas.itemconfigure(tagOrId=self.tag,fill="grey",outline="grey")
            self.canvas.itemconfigure(self.text,text="OFF")
            self.motion()
            return False
        self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: None)
        self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: None)
        self.canvas.move(self.ins, -1,0)
        self.canvas.after(1, self.move_off)

# for test make this self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: self.move_on(),print(self.status_()))
# in if and elif condition
    def motion(self):
        if self.canvas.bbox(self.ins) == self.canvas.bbox(self.point1):
            self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: self.move_on())
            self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: self.move_on())
        elif self.canvas.bbox(self.ins) == self.canvas.bbox(self.point2):
            self.canvas.tag_bind(self.ins, "<Button-1>", lambda event: self.move_off())
            self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: self.move_off())

    def status_(self):
        if self.canvas.bbox(self.ins) == self.canvas.bbox(self.point1):
            self.state = False
            return self.state

        if self.canvas.bbox(self.ins) == self.canvas.bbox(self.point2):
            self.state = True
            return self.state


    def resize(self,size,text_dist,del_text=None):
        if del_text == True:
            self.canvas.itemconfigure(self.text, state=tk.HIDDEN)
        self.canvas.scale(self.tag, 0, 0, size, size)
        self.canvas.scale(self.ins, 0, 0, size, size)
        self.canvas.itemconfigure(self.text,
                                  font= ("Comic sans",int(self.current_font_size*size),"bold"),
                                  anchor= "w")
        self.canvas.scale(self.text, 0, 0, size, size)
        x1, y1, x2, y2 = self.canvas.bbox("all")
        self.canvas.move("all", -x1, -y1)
        self.canvas.move(self.text, -x1, -y1 + text_dist)
        self.canvas.config(width=x2 - x1, height=y2 - y1)







if __name__ == "__main__":

    window = Tk()

    ts = ToggleSwitch(window,"main")
    ts2 = ToggleSwitch(window, "main2")
    ts.make_switch()
    ts.canvas.pack()
    print(ts.status_())
    ts.resize(0.5, 10)
    ts2.make_switch()
    ts2.canvas.pack()
    print(ts2.status_())
    ts2.resize(0.2,5,True)
    window.mainloop()



