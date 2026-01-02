import tkinter as tk
import csv
from PIL import Image, ImageTk

def open_history():
    root = tk.Tk()
    root.title("Scan History")

    listbox = tk.Listbox(root, width=80)
    listbox.pack()

    with open("scans/history.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            listbox.insert(tk.END, row)

    root.mainloop()
