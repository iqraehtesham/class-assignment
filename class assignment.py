import tkinter as tk
from tkinter import messagebox

def calculate_grade():
    try:
        score = float(score_entry.get())
        if score >= 90:
            grade = 'A'
        elif score >= 80:
            grade = 'B'
        elif score >= 70:
            grade = 'C'
        elif score >= 60:
            grade = 'D'
        else:
            grade = 'F'
        result_label.config(text=f"Grade: {grade}")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a numeric score.")

# Create the main window
root = tk.Tk()
root.title("Grading System")

# Create widgets
tk.Label(root, text="Enter Score:").pack()
score_entry = tk.Entry(root)
score_entry.pack()
calculate_button = tk.Button(root, text="Calculate Grade", command=calculate_grade)
calculate_button.pack()
result_label = tk.Label(root, text="Grade: ")
result_label.pack()

# Run the application
root.mainloop()
