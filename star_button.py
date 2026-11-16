import tkinter as tk
from tkinter import Tk


class Star_button():
    def __init__(self, root, command):
        self.command = command
        self.root = root
        self.canvas = tk.Canvas(self.root)

    def make_star(self):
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
                              59, 100, fill="yellow", tags='clickable')

        self.canvas.tag_bind('clickable', "<Button-1>", self.command)
        self.canvas.pack()

if __name__ == "__main__":
    window = Tk()



    def star(event):
        item = star_button.canvas.find_closest(event.x,event.y)[0]
        star_button.canvas.itemconfig(item,fill="red")
        print(f"Item star is clicked!")

    star_button = Star_button(window,star)
    star_button.make_star()
    star_button.canvas.pack()



    window.mainloop()

