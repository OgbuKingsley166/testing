import tkinter as tk 
from tkinter import ttk 

def say_hello():
    name = name_entry.get() 
    output_label.config(text=f"Hello, {name}!")


root = tk.Tk()
root.title("Simple Tkinter Screen")
root.geometry("300x150")
root.resizable(False, False)


frame = ttk.Frame(root, padding='20')
frame.pack(fill='both', expand=True)

ttk.Label(frame, text='Enter your name:').pack(anchor="w")

name_entry = ttk.Entry(frame, width=30)
name_entry.pack(pady=5)
name_entry.focus() 

ttk.Button(frame, text='Same Hello', command=say_hello).pack(pady=5)


output_label = ttk.Label(frame, text='')

output_label.pack(pady=5)

root.mainloop()