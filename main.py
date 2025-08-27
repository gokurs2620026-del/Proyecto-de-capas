import tkinter as tk
from presentacion import LoginWindow

class App:
    def __init__(self):
        root = tk.Tk()
        root.title("Sistema Login/Registro")
        root.geometry("800x500")
        root.config(bg="#f0f0f0")
        LoginWindow(root, self)
        root.mainloop()

if __name__ == "__main__":
    App()
