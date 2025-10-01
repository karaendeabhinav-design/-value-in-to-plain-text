# InputForge - Test Input Generator
#
# LEGAL & ETHICAL WARNING:
# This tool is designed for authorized software testing and development ONLY.
# It generates test data and should not be used for any malicious purposes,
# network attacks, or targeting systems you do not own or have explicit,
# written permission to test. The user is solely responsible for a lawful
# and ethical use of this tool.

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import random
import string
import base64
import json
import os
import time

class InputForgeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("InputForge")
        self.geometry("800x650")
        self.configure(bg="#0B0B0B")

        self.style = ttk.Style(self)
        self.configure_styles()

        self.generated_values = []
        self.operator_name = tk.StringVar()

        self.create_widgets()

    def configure_styles(self):
        """Configure the 'hacker' theme for Tkinter widgets."""
        neon_green = "#39FF14"
        black = "#0B0B0B"
        dark_grey = "#1C1C1C"

        self.style.theme_use('clam')
        self.style.configure('.',
                             background=black,
                             foreground=neon_green,
                             fieldbackground=dark_grey,
                             borderwidth=1,
                             font=('Consolas', 10))

        self.style.configure('TFrame', background=black)
        self.style.configure('TLabel', background=black, foreground=neon_green)
        self.style.configure('TButton', background=dark_grey, foreground=neon_green, bordercolor=neon_green)
        self.style.map('TButton',
                       background=[('active', neon_green)],
                       foreground=[('active', black)])
        self.style.configure('TEntry', foreground=neon_green, insertcolor=neon_green)
        self.style.configure('TSpinbox', foreground=neon_green)
        self.style.configure('TCheckbutton', background=black, foreground=neon_green)
        self.style.map('TCheckbutton',
                       background=[('active', black)],
                       indicatorcolor=[('selected', neon_green)])
        self.style.configure('TCombobox', foreground=neon_green)
        self.style.configure('Vertical.TScrollbar', background=dark_grey, troughcolor=black)

    def create_widgets(self):
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Configuration Frame ---
        config_frame = ttk.LabelFrame(main_frame, text="[ Configuration ]", padding="10")
        config_frame.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
        main_frame.columnconfigure(0, weight=1)

        # Input Type
        ttk.Label(config_frame, text="Input Type:").grid(row=0, column=0, sticky="w", pady=2)
        self.input_type = ttk.Combobox(config_frame, state="readonly", values=[
            "Numeric", "Alphabetic (lower)", "Alphabetic (upper)", "Alphanumeric",
            "Hex", "Base64", "Special Chars", "Custom Charset",
            "Template: Incremental", "Template: SQL-like"
        ])
        self.input_type.grid(row=0, column=1, sticky="ew", pady=2)
        self.input_type.set("Alphanumeric")
        self.input_type.bind("<<ComboboxSelected>>", self.toggle_custom_charset)

        # Custom Charset
        self.custom_charset_label = ttk.Label(config_frame, text="Custom Charset:")
        self.custom_charset_entry = ttk.Entry(config_frame)
        self.custom_charset_label.grid(row=1, column=0, sticky="w", pady=2)
        self.custom_charset_entry.grid(row=1, column=1, sticky="ew", pady=2)
        self.toggle_custom_charset() # Initially hide it

        # Length
        ttk.Label(config_frame, text="Length (Min/Max):").grid(row=2, column=0, sticky="w", pady=2)
        self.len_min = tk.IntVar(value=8)
        self.len_max = tk.IntVar(value=16)
        len_frame = ttk.Frame(config_frame)
        ttk.Spinbox(len_frame, from_=1, to=4096, textvariable=self.len_min, width=6).pack(side=tk.LEFT, padx=2)
        ttk.Label(len_frame, text="-").pack(side=tk.LEFT, padx=5)
        ttk.Spinbox(len_frame, from_=1, to=4096, textvariable=self.len_max, width=6).pack(side=tk.LEFT, padx=2)
        len_frame.grid(row=2, column=1, sticky="w", pady=2)

        # Count
        ttk.Label(config_frame, text="Count (N):").grid(row=3, column=0, sticky="w", pady=2)
        self.count = tk.IntVar(value=100)
        ttk.Spinbox(config_frame, from_=1, to=1000000, textvariable=self.count).grid(row=3, column=1, sticky="ew", pady=2)

        # Seed
        self.use_seed = tk.BooleanVar()
        self.seed_value = tk.IntVar(value=42)
        seed_frame = ttk.Frame(config_frame)
        ttk.Checkbutton(seed_frame, text="Deterministic Seed:", variable=self.use_seed).pack(side=tk.LEFT)
        ttk.Entry(seed_frame, textvariable=self.seed_value, width=10).pack(side=tk.LEFT, padx=5)
        seed_frame.grid(row=4, column=0, columnspan=2, sticky="w", pady=5)

        # --- Generation & Authorization ---
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=1, column=0, sticky="ew", padx=5, pady=10)

        self.auth_check = tk.BooleanVar()
        ttk.Checkbutton(action_frame, text="I have written authorization to test the target system.", variable=self.auth_check).pack(side=tk.LEFT)

        ttk.Button(action_frame, text="Generate", command=self.generate_values).pack(side=tk.RIGHT, padx=5)

        # --- Preview Area ---
        preview_frame = ttk.LabelFrame(main_frame, text="[ Preview (first 100) ]", padding="10")
        preview_frame.grid(row=2, column=0, sticky="nsew", padx=5, pady=5)
        main_frame.rowconfigure(2, weight=1)
        self.preview_text = scrolledtext.ScrolledText(preview_frame, height=10, bg=dark_grey, fg=neon_green, relief="flat", insertbackground=neon_green)
        self.preview_text.pack(fill=tk.BOTH, expand=True)

        # --- Export & Logging ---
        export_frame = ttk.LabelFrame(main_frame, text="[ Export & Logging ]", padding="10")
        export_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
        export_frame.columnconfigure(1, weight=1)

        ttk.Label(export_frame, text="Operator Name:").grid(row=0, column=0, sticky="w", padx=5)
        ttk.Entry(export_frame, textvariable=self.operator_name).grid(row=0, column=1, sticky="ew")
        
        ttk.Button(export_frame, text="Copy All", command=self.copy_to_clipboard).grid(row=1, column=0, pady=5)
        ttk.Button(export_frame, text="Export to File...", command=self.export_to_file).grid(row=1, column=1, pady=5, sticky="w")

    def toggle_custom_charset(self, event=None):
        """Show or hide the custom charset entry based on selection."""
        if self.input_type.get() == "Custom Charset":
            self.custom_charset_label.grid()
            self.custom_charset_entry.grid()
        else:
            self.custom_charset_label.grid_remove()
            self.custom_charset_entry.grid_remove()

    def get_charset(self):
        """Returns the character set based on the user's selection."""
        selection = self.input_type.get()
        if selection == "Numeric": return string.digits
        if selection == "Alphabetic (lower)": return string.ascii_lowercase
        if selection == "Alphabetic (upper)": return string.ascii_uppercase
        if selection == "Alphanumeric": return string.ascii_letters + string.digits
        if selection == "Hex": return string.hexdigits.lower()
        if selection == "Base64": return string.ascii_letters + string.digits + "+/"
        if selection == "Special Chars": return "!@#$%^&*()_+-=[]{}|;:',.<>/?`~"
        if selection == "Custom Charset": return self.custom_charset_entry.get()
        return ""

    def generate_values(self):
        """Main function to generate the list of input values."""
        if not self.auth_check.get():
            messagebox.showerror("Authorization Required", "You must confirm you have authorization to test the target system by checking the box.")
            return

        count = self.count.get()
        min_len = self.len_min.get()
        max_len = self.len_max.get()
        selection = self.input_type.get()

        if min_len > max_len:
            messagebox.showerror("Invalid Length", "Minimum length cannot be greater than maximum length.")
            return

        if self.use_seed.get():
            random.seed(self.seed_value.get())
        else:
            random.seed() # Use system time

        self.generated_values = []
        charset = self.get_charset()

        for i in range(count):
            length = random.randint(min_len, max_len)
            if "Template:" in selection:
                if selection == "Template: Incremental":
                    val = str(i)
                elif selection == "Template: SQL-like":
                    payloads = ["' OR 1=1 --", "admin'--", "'; DROP TABLE users; --"]
                    val = random.choice(payloads)
                else:
                    val = ""
            else:
                if not charset:
                    messagebox.showerror("Invalid Charset", "The selected input type requires a custom charset that is not empty.")
                    return
                val = ''.join(random.choice(charset) for _ in range(length))
            self.generated_values.append(val)

        self.update_preview()
        self.log_operation()

    def update_preview(self):
        """Updates the preview text area with generated values."""
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete('1.0', tk.END)
        preview_data = "\n".join(self.generated_values[:100])
        self.preview_text.insert('1.0', preview_data)
        self.preview_text.config(state=tk.DISABLED)

    def copy_to_clipboard(self):
        """Copies all generated values to the clipboard."""
        if not self.generated_values:
            messagebox.showwarning("No Data", "Generate values before copying.")
            return
        self.clipboard_clear()
        self.clipboard_append("\n".join(self.generated_values))
        messagebox.showinfo("Copied", f"{len(self.generated_values)} values copied to clipboard.")

    def export_to_file(self):
        """Exports all generated values to a user-selected file."""
        if not self.auth_check.get():
            messagebox.showerror("Authorization Required", "Authorization checkbox must be checked to export.")
            return
        if not self.generated_values:
            messagebox.showwarning("No Data", "Generate values before exporting.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if not file_path:
            return

        try:
            with open(file_path, 'w') as f:
                f.write("\n".join(self.generated_values))
            messagebox.showinfo("Export Successful", f"Exported {len(self.generated_values)} values to {os.path.basename(file_path)}.")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to write to file: {e}")

    def log_operation(self):
        """Logs the generation event to a local file."""
        if not self.operator_name.get():
            return # Don't log if operator name is missing

        log_entry = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "operator": self.operator_name.get(),
            "config": {
                "type": self.input_type.get(),
                "count": self.count.get(),
                "length": f"{self.len_min.get()}-{self.len_max.get()}",
                "seeded": self.use_seed.get()
            }
        }
        try:
            with open("inputforge_log.txt", "a") as f:
                f.write(json.dumps(log_entry) + "\n")
        except Exception as e:
            print(f"Warning: Could not write to log file: {e}")


if __name__ == "__main__":
    app = InputForgeApp()
    app.mainloop()
