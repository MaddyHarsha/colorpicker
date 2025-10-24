import tkinter as tk
from tkinter import colorchooser

# Create main window
root = tk.Tk()
root.title("🎨 Color Picker")
root.geometry("400x250")
root.config(bg="#f8f9fa")

# Function to pick color
def pick_color():
    color_code = colorchooser.askcolor(title="Choose a color")
    if color_code[1]:  # If a color was selected
        color_label.config(text=f"HEX: {color_code[1]}")
        rgb_label.config(text=f"RGB: {color_code[0]}")
        color_display.config(bg=color_code[1])

# Title label
title_label = tk.Label(root, text="🎨 Color Picker", font=("Arial", 18, "bold"), bg="#f8f9fa", fg="#333")
title_label.pack(pady=10)

# Button to pick color
pick_button = tk.Button(root, text="Pick a Color", command=pick_color, font=("Arial", 12), bg="#4CAF50", fg="white", padx=10, pady=5)
pick_button.pack(pady=10)

# Labels to show color codes
color_label = tk.Label(root, text="HEX: None", font=("Arial", 12), bg="#f8f9fa")
color_label.pack(pady=5)

rgb_label = tk.Label(root, text="RGB: None", font=("Arial", 12), bg="#f8f9fa")
rgb_label.pack(pady=5)

# Box to show selected color
color_display = tk.Label(root, bg="#ddd", width=20, height=5, relief="ridge")
color_display.pack(pady=10)

# Run the app
root.mainloop()
