import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("Menu & Menubutton Demo")
root.geometry("400x300")
def new_file():
    messagebox.showinfo("Menu", "New File Clicked")
def open_file():
    messagebox.showinfo("Menu", "Open File Clicked")
def show_about():
    messagebox.showinfo("About", "This is a GUI App")
def option1():
    messagebox.showinfo("Option", "Option 1 Selected")
def option2():
    messagebox.showinfo("Option", "Option 2 Selected")
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menu_bar)
mb = tk.Menubutton(root, text="Options", relief="raised")
mb.pack(pady=50)
mb.menu = tk.Menu(mb, tearoff=0)
mb["menu"] = mb.menu
mb.menu.add_command(label="Option 1", command=option1)
mb.menu.add_command(label="Option 2", command=option2)
root.mainloop()