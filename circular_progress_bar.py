import tkinter as tk
from tkinter import Tk


class CircularProgressBar():
    def __init__(self,window,tag):
        self.canvas = tk.Canvas(window)
        self.arc = None

        self.percent = 359
        self.tag = tag
        self.arc1 = None
        self.oval = None
        self.current_font_size = 14
        self.text = None
        self.extent = -359
        self.percent = None
        self.speed = None
        self.step = None
        self.text_percent = 0
        self.oval1 = None

    def mk_circular_pb(self):

        self.oval1 = self.canvas.create_oval(100, 100, 250, 250, outline="green", fill="green")

        self.arc1 = self.canvas.create_arc(100, 100, 250, 250,
                                           outline="grey",
                                           fill="grey", start=0, extent=-359.4)

        bbox = self.canvas.bbox(self.arc1)
        center_x = (bbox[0] + bbox[2]) / 2
        center_y = (bbox[1] + bbox[3]) / 2


        self.oval = self.canvas.create_oval(center_x - 50, center_y - 50, center_x + 50, center_y + 50, outline="white",
                                            fill="white",tags=self.tag)
        self.current_font_size = 14
        self.text = self.canvas.create_text(center_x, center_y, text="0%",
                                            font=("Comic sans", self.current_font_size, "bold"))

    def animation(self,speed,percent):
        self.text_percent = 0
        self.canvas.itemconfigure(self.text, text=f"{self.text_percent}%")
        if percent > 100 or percent < 0:
            raise ValueError("Invalid percent")
        else:
            self.extent = -359.4
            self.canvas.itemconfigure(self.arc1, state=tk.NORMAL)
            self.percent = percent/100*359.4
            self.speed = speed
            if self.animation_after():
                return True



    def animation_after(self):
        target = -359 + int(self.percent)
        if int(self.extent) == target:
            if self.text_percent == 100:
                self.canvas.itemconfigure(self.arc1, state=tk.HIDDEN)
            return True
        dx =  min(3.59, target - self.extent)
        self.extent = self.extent + dx
        self.canvas.itemconfigure(self.arc1, extent=self.extent)
        self.text_percent += 1
        self.canvas.itemconfigure(self.text, text=f"{self.text_percent}%")
        self.canvas.after(self.speed, self.animation_after)

    def resize(self,size,del_text=None):
        if del_text == True:
            self.canvas.itemconfigure(self.text, state=tk.HIDDEN)
        self.canvas.scale(self.oval1, 0, 0, size, size)

        self.canvas.scale(self.tag, 0, 0, size, size)
        self.canvas.scale(self.arc1, 0, 0, size, size)
        self.canvas.itemconfigure(self.text,
                                  font= ("Comic sans",int(self.current_font_size*size),"bold"),
                                  anchor= "w")
        self.canvas.scale(self.text, 0, 0, size, size)
        x1, y1, x2, y2 = self.canvas.bbox(self.oval1)
        self.canvas.move("all", -x1, -y1)
        bbox = self.canvas.bbox(self.oval1)
        center_x = (bbox[0] + bbox[2]) / 2
        center_y = (bbox[1] + bbox[3]) / 2
        self.canvas.coords(self.text, center_x, center_y)
        self.canvas.config(width=x2 - x1, height=y2 - y1)



if __name__ == "__main__":

    window = Tk()



    pg = CircularProgressBar(window,"main")
    pg.mk_circular_pb()
    #pg.animation(9,50,36)
    print(30/100*-360)
    button = tk.Button(window,text="test",command=lambda :pg.animation(4,100))
    #pg.resize(0.5)




    button.pack()
    pg.canvas.pack()


    window.mainloop()