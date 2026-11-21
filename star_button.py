import tkinter as tk
from tkinter import Tk


class StarButton():
    def __init__(self, root,):
        self.root = root
        self.canvas = tk.Canvas(self.root)
        self.item = ""
        self.poly = None


    def make_star(self,command,tag,main_color,enter_color=None,leave_color=None):
        if enter_color is None:
            enter_color = main_color
        if leave_color is None:
            leave_color = main_color
        tag = str(tag)
        self.poly = self.canvas.create_polygon(59, 100,
                              75, 50,
                              100, 100,
                              152, 100,
                              110, 135,
                              120, 190,
                              80, 155,
                              40, 192,
                              47, 135,
                              8, 101,
                              59, 100, fill=main_color, tags=tag)
        self.canvas.tag_bind(tag, '<Enter>', lambda event: self.canvas.itemconfigure(self.item,
                                                                                     fill = enter_color))
        self.canvas.tag_bind(tag, '<Leave>', lambda event: self.canvas.itemconfigure(self.item,
                                                                                     fill=leave_color))
        self.canvas.tag_bind(tag, "<Button-1>", lambda event: command())
        self.item = self.canvas.find_withtag(tag)

    def resize_star(self,item_id, scale_x, scale_y):
        x1, y1, x2, y2 = self.canvas.bbox(item_id)
        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2
        self.canvas.scale(item_id, center_x, center_y, scale_x, scale_y)
        x1, y1, x2, y2 = self.canvas.bbox(item_id)
        current_width = x2 - x1
        current_height = y2 - y1
        self.canvas.configure(height=current_height,width=current_width)
        bbox = self.canvas.bbox(item_id)
        if bbox:
            cur_cx = (bbox[0] + bbox[2]) / 2
            cur_cy = (bbox[1] + bbox[3]) / 2
            self.canvas.move(item_id, (current_width / 2) - cur_cx, (current_height / 2) - cur_cy)


if __name__ == "__main__":
    window = Tk()

    star_button = StarButton(window)
    def star():
        star_button.canvas.itemconfig(star_button.item,fill="red")
        print(f"Item star is clicked!")

    def star2():
        star_button2.canvas.itemconfig(star_button2.item,fill="green")
        print(f"Item star2 is clicked!")
    star_button.make_star(star,"star1","black","yellow")
    star_button2 = StarButton(window)
    star_button2.make_star(star2,"star2","purple","yellow")

    star_button.resize_star(star_button.poly,0.2,0.2)
    star_button.canvas.pack(side="left")
    star_button2.canvas.pack(side="left")


    window.mainloop()

