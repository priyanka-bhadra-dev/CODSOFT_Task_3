import tkinter as tk
from tkinter import messagebox
import random
import string

def conjure_password(length, use_lower, use_upper, use_digits, use_symbols):
    """
    Generates a password based on specified length and character types.
    """
    
    char_pool = ""
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_upper:
        char_pool += string.ascii_uppercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += string.punctuation

    
    if not char_pool:
        return None

    
    password_ingredients = []
    if use_lower:
        password_ingredients.append(random.choice(string.ascii_lowercase))
    if use_upper:
        password_ingredients.append(random.choice(string.ascii_uppercase))
    if use_digits:
        password_ingredients.append(random.choice(string.digits))
    if use_symbols:
        password_ingredients.append(random.choice(string.punctuation))

    
    remaining_length = length - len(password_ingredients)
    for _ in range(remaining_length):
        password_ingredients.append(random.choice(char_pool))

    
    random.shuffle(password_ingredients)

    return "".join(password_ingredients)

def generate_and_show_password():
    """
    Handles the GUI logic for generating and displaying the password.
    """
    try:
        desired_len = length_scale.get()
        use_lower = lower_var.get()
        use_upper = upper_var.get()
        use_digits = digits_var.get()
        use_symbols = symbols_var.get()

        new_secret = conjure_password(desired_len, use_lower, use_upper, use_digits, use_symbols)

        if new_secret:
            password_display.config(text=new_secret)
        else:
            messagebox.showerror("Selection Error", "Please select at least one character type.")

    except Exception as e:
        messagebox.showerror("An Error Occurred", f"Something went wrong: {e}")

def copy_password():
    """
    Copies the displayed password to the clipboard.
    """
    password_text = password_display.cget("text")
    if password_text and password_text != "Your new password will appear here.":
        window.clipboard_clear()
        window.clipboard_append(password_text)
        messagebox.showinfo("Copied!", "Password copied to clipboard.")
    else:
        messagebox.showinfo("Nothing to Copy", "Generate a password first!")


window = tk.Tk()
window.title("Advanced Password Forge")
window.geometry("400x350")
window.resizable(False, False)
window.configure(bg="#e0e0e0")


length_frame = tk.Frame(window, bg="#e0e0e0")
length_frame.pack(pady=10)

tk.Label(length_frame, text="Password Length:", font=("Arial", 12), bg="#e0e0e0").pack()
length_scale = tk.Scale(length_frame, from_=8, to=32, orient=tk.HORIZONTAL, length=250, bg="#e0e0e0")
length_scale.set(12)
length_scale.pack()


options_frame = tk.LabelFrame(window, text="Include Character Types", padx=10, pady=5, bg="#e0e0e0")
options_frame.pack(pady=10)

lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(options_frame, text="Lowercase Letters (a-z)", variable=lower_var, bg="#e0e0e0").grid(row=0, column=0, sticky="w")
tk.Checkbutton(options_frame, text="Uppercase Letters (A-Z)", variable=upper_var, bg="#e0e0e0").grid(row=0, column=1, sticky="w")
tk.Checkbutton(options_frame, text="Numbers (0-9)", variable=digits_var, bg="#e0e0e0").grid(row=1, column=0, sticky="w")
tk.Checkbutton(options_frame, text="Symbols (!@#$%)", variable=symbols_var, bg="#e0e0e0").grid(row=1, column=1, sticky="w")

# Frame for buttons and display
action_frame = tk.Frame(window, bg="#e0e0e0")
action_frame.pack(pady=10)

generate_btn = tk.Button(action_frame, text="Forge Password!", command=generate_and_show_password,
                         font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                         relief="raised", bd=3)
generate_btn.pack(side=tk.LEFT, padx=5)

copy_btn = tk.Button(action_frame, text="Copy", command=copy_password,
                     font=("Arial", 12), bg="#2196F3", fg="white",
                     relief="raised", bd=3)
copy_btn.pack(side=tk.RIGHT, padx=5)

password_display = tk.Label(window, text="Your new password will appear here.",
                             font=("Courier New", 14, "bold"), bg="#f0f0f0", fg="#333333",
                             padx=10, pady=5, relief="solid", bd=1)
password_display.pack(pady=10)


window.mainloop()