import tkinter as tk


class Window:
    def __init__(self, title, w, h, bg="#000"):
        self.width = w
        self.height = h
        self.root = tk.Tk()
        self.root.geometry(f"{w}x{h}")
        self.root.title(title)
        self.root.resizable(False, False)
        self.cnv = tk.Canvas(self.root, width=w, height=h, bd=0, bg=bg)
        self.cnv.pack()
        self.prevMouseX, self.prevMouseY, self.mouseX, self.mouseY = 0, 0, 0, 0
        self.root.bind("<Motion>", self.update_mouse)

    def update_mouse(self, event):
        self.prevMouseX, self.prevMouseY = self.mouseX, self.mouseY
        self.mouseX, self.mouseY = event.x, event.y
