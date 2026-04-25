import tkinter as tk
from tkinter import messagebox

# Skills list
skills_required = [
    "python", "java", "sql", "communication",
    "teamwork", "problem solving", "projects", "internship"
]

# Function to analyze resume
def analyze():
    resume = text_input.get("1.0", tk.END).lower()

    if not resume.strip():
        messagebox.showwarning("Warning", "Please enter resume text")
        return

    found = []
    missing = []

    for skill in skills_required:
        if skill in resume:
            found.append(skill)
        else:
            missing.append(skill)

    score = int((len(found) / len(skills_required)) * 100)

    result_text.set(
        f"Score: {score}/100\n\n"
        f"Found: {', '.join(found)}\n\n"
        f"Missing: {', '.join(missing)}"
    )

# Create window
root = tk.Tk()
root.title("Resume Analyzer")
root.geometry("500x500")
root.configure(bg="#1e1e2f")

# Title
title = tk.Label(root, text="Resume Analyzer", font=("Arial", 18, "bold"), fg="white", bg="#1e1e2f")
title.pack(pady=10)

# Text input
text_input = tk.Text(root, height=10, width=50, bg="#2e2e3e", fg="white", insertbackground="white")
text_input.pack(pady=10)

# Button
analyze_btn = tk.Button(root, text="Analyze Resume", command=analyze, bg="#4CAF50", fg="white", font=("Arial", 12))
analyze_btn.pack(pady=10)

# Result display
result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, bg="#1e1e2f", fg="lightgreen", font=("Arial", 11), justify="left")
result_label.pack(pady=10)

# Run app
root.mainloop()