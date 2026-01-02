import tkinter as tk
from tkinter import messagebox
import hashlib
import csv
import os
import plasticscan_app

USERS_FILE = "users.csv"

if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["username", "password"])

def hash_pwd(p):
    return hashlib.sha256(p.encode()).hexdigest()

def register():
    u = user.get()
    p = pwd.get()
    if not u or not p:
        messagebox.showerror("Error", "All fields required")
        return

    with open(USERS_FILE, "r") as f:
        if u in f.read():
            messagebox.showerror("Error", "User exists")
            return

    with open(USERS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([u, hash_pwd(p)])
    messagebox.showinfo("Success", "Registered successfully")

def login():
    u = user.get()
    p = hash_pwd(pwd.get())

    with open(USERS_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["username"] == u and row["password"] == p:
                root.destroy()
                plasticscan_app.start_app(u)
                return
    messagebox.showerror("Error", "Invalid login")

root = tk.Tk()
root.title("PlasticScan Login")
root.geometry("300x250")

tk.Label(root, text="PlasticScan Login", font=("Arial", 16)).pack(pady=10)
user = tk.Entry(root)
user.pack(pady=5)
user.insert(0, "Username")

pwd = tk.Entry(root, show="*")
pwd.pack(pady=5)
pwd.insert(0, "Password")

tk.Button(root, text="Login", command=login).pack(pady=5)
tk.Button(root, text="Register", command=register).pack(pady=5)

root.mainloop()
