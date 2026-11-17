import tkinter as tk
from tkinter import Tk


class Star_button():
    def __init__(self, root,):
        self.root = root
        self.canvas = tk.Canvas(self.root)
        self.item = ""


    def make_star(self,command,tag):
        tag = str(tag)
        self.canvas.create_polygon(59, 100,
                              75, 50,
                              100, 100,
                              152, 100,
                              110, 135,
                              120, 190,
                              80, 155,
                              40, 192,
                              47, 135,
                              8, 101,
                              59, 100, fill="yellow", tags=tag)
        self.canvas.tag_bind(tag, "<Button-1>", lambda event: command())
        self.item = self.canvas.find_withtag(tag)


if __name__ == "__main__":
    window = Tk()





    star_button = Star_button(window)
    def star():
        star_button.canvas.itemconfig(star_button.item,fill="red")
        print(f"Item star is clicked!")

    def star2():
        star_button2.canvas.itemconfig(star_button2.item,fill="green")
        print(f"Item star2 is clicked!")
    star_button.make_star(star,"star1")
    star_button2 = Star_button(window)
    star_button2.make_star(star2,"star2")

    star_button.canvas.pack(side="left")
    star_button2.canvas.pack(side="left")


    window.mainloop()

