import customtkinter as ctk
from tkinter import messagebox
import string
import secrets

# Check password strength
def strength(password):
    score = 0

    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if len(password) < 8 or score <= 2:
        return score, "Weak", "red"
    elif score <= 4:
        return score, "Medium", "orange"
    else:
        return score, "Strong", "green"


def check():
    password = entry.get()
    score, status, color = strength(password)

    result.configure(text=f"{status} Password ({score}/5)",
                     text_color=color)
    bar.configure(progress_color=color)
    bar.set(score / 5)

    print("\n--- Password Strength Checker ---")
    print("Password length:", len(password))
    print("Strength:", status)
    print(f"Score: {score}/5")


# Generate password
def generate():
    length = int(slider.get())
    groups = []

    if upper.get():
        groups.append(string.ascii_uppercase)
    if lower.get():
        groups.append(string.ascii_lowercase)
    if numbers.get():
        groups.append(string.digits)
    if symbols.get():
        groups.append(string.punctuation)

    if not groups:
        messagebox.showwarning("Warning", "Select character types")
        return

    if avoid.get():
        for i in range(len(groups)):
            for c in "0O1lI":
                groups[i] = groups[i].replace(c, "")

    chars = "".join(groups)
    password = []

    for g in groups:
        password.append(secrets.choice(g))

    while len(password) < length:
        password.append(secrets.choice(chars))

    secrets.SystemRandom().shuffle(password)
    password = "".join(password)

    output.configure(state="normal")
    output.delete(0, "end")
    output.insert(0, password)
    output.configure(state="disabled")

    score, status, color = strength(password)
    rating.configure(text=f"{status} Password ({score}/5)",
                     text_color=color)
    print("\n--- Password Generator ---")
    print("Password generated successfully!")
    print("Length:", len(password))
    print("Uppercase:", bool(upper.get()))
    print("Lowercase:", bool(lower.get()))
    print("Numbers:", bool(numbers.get()))
    print("Symbols:", bool(symbols.get()))
    print("Avoid confusing characters:", bool(avoid.get()))
    print("Strength:", status)
    print(f"Score: {score}/5")   


def show():
    if show_box.get():
        entry.configure(show="")
    else:
        entry.configure(show="*")


def copy():
    if output.get():
        root.clipboard_clear()
        root.clipboard_append(output.get())
        print("\nPassword copied to clipboard!")
        messagebox.showinfo("Copied", "Password copied")


# Create window
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("SecurePass")
root.geometry("800x550")
root.resizable(False, False)
root.configure(fg_color="#EAF0FF")

ctk.CTkLabel(root, text="SecurePass", font=("Arial", 30),
             fg_color="#2563EB", text_color="white",
             height=60).pack(fill="x")

left = ctk.CTkFrame(root, fg_color="white")
left.pack(side="left", expand=True, padx=10, pady=15)

right = ctk.CTkFrame(root, fg_color="white")
right.pack(side="right", expand=True, padx=10, pady=15)

# Checker section
ctk.CTkLabel(left, text="Check Password", font=("Arial", 22)).pack(pady=20)

entry = ctk.CTkEntry(left, width=250, show="*")
entry.pack(pady=10)

show_box = ctk.CTkCheckBox(left, text="Show Password", command=show)
show_box.pack()

ctk.CTkButton(left, text="Check Strength", command=check).pack(pady=15)

result = ctk.CTkLabel(left, text="Strength: --")
result.pack()

bar = ctk.CTkProgressBar(left)
bar.pack(pady=10)
bar.set(0)

ctk.CTkLabel(left, text="Use at least 16 characters").pack(pady=10)

# Generator section
ctk.CTkLabel(right, text="Generate Password", font=("Arial", 22)).pack(pady=20)

size = ctk.CTkLabel(right, text="Length: 16")
size.pack()

slider = ctk.CTkSlider(right, from_=4, to=40, number_of_steps=36,
    command=lambda n: size.configure(text=f"Length: {int(n)}"))
slider.pack(pady=10)
slider.set(16)

upper = ctk.CTkCheckBox(right, text="Uppercase")
lower = ctk.CTkCheckBox(right, text="Lowercase")
numbers = ctk.CTkCheckBox(right, text="Numbers")
symbols = ctk.CTkCheckBox(right, text="Symbols")
avoid = ctk.CTkCheckBox(right, text="Avoid confusing characters")

for box in [upper, lower, numbers, symbols, avoid]:
    box.pack(anchor="w", padx=50, pady=5)
    box.select()

ctk.CTkButton(right, text="Generate Password", command=generate).pack(pady=10)

output = ctk.CTkEntry(right, width=250, state="disabled")
output.pack()

rating = ctk.CTkLabel(right, text="")
rating.pack()

ctk.CTkButton(right, text="Copy Password", command=copy).pack(pady=5)

root.mainloop()