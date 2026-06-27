import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = ''.join(random.choice(characters)
                           for _ in range(length))

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")

tk.Label(root, text="Password Length",
         font=("Arial", 14)).pack(pady=10)

length_entry = tk.Entry(root, font=("Arial", 14))
length_entry.pack()

tk.Button(root,
          text="Generate Password",
          font=("Arial", 12),
          command=generate_password).pack(pady=15)

result_entry = tk.Entry(root,
                        font=("Arial", 14),
                        width=30)

result_entry.pack(pady=10)

root.mainloop()