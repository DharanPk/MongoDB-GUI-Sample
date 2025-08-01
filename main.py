import tkinter as tk
from pymongo import MongoClient
from tkinter import messagebox

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["myapp"]
collection = db["users"]

# GUI Window
root = tk.Tk()
root.title("User Registration")
root.geometry("1000x1000")

# Labels and Entry Fields
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root)
email_entry.pack()

# Function to Save to MongoDB
def save_user():
    name = name_entry.get()
    email = email_entry.get()
    if name and email:
        collection.insert_one({"name": name, "email": email})
        messagebox.showinfo("Success", "User saved!")
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input error", "Please fill all fields")

# Function to Show All Users
def show_users():
    users = list(collection.find({}, {"_id": 0}))
    user_list = "\n".join([f"{user['name']} - {user['email']}" for user in users])
    messagebox.showinfo("Users", user_list if user_list else "No users found.")

# Buttons
tk.Button(root, text="Save User", command=save_user).pack(pady=10)
tk.Button(root, text="Show All Users", command=show_users).pack()

root.mainloop()
