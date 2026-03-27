#!/usr/bin/env python3
"""Test authentication window display - SIMPLIFIED"""
import sys
import tkinter as tk

# Inline simple authentication window
class TestAuthWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Test Auth Window")
        self.geometry("400x250")
        
        # Center on screen
        self.withdraw()
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - 200
        y = (self.winfo_screenheight() // 2) - 125
        self.geometry(f"400x250+{x}+{y}")
        self.deiconify()
        self.attributes('-topmost', True)
        self.lift()
        self.focus_force()
        
        # Simple frame
        frame = tk.Frame(self, bg="#ffffff")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(frame, text="Enter password:", bg="#ffffff", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 10))
        
        self.entry = tk.Entry(frame, show="●", font=("Arial", 11), width=30)
        self.entry.pack(fill=tk.X, pady=10)
        self.entry.focus()
        
        btn_frame = tk.Frame(frame, bg="#ffffff")
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="OK", command=self.ok, bg="#00e5ff", fg="#000000", 
                 font=("Arial", 10, "bold"), padx=20, pady=8).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=self.cancel, bg="#ff5252", fg="#ffffff",
                 font=("Arial", 10, "bold"), padx=20, pady=8).pack(side=tk.LEFT, padx=5)
        
        self.result = None
        self.entry.bind('<Return>', lambda e: self.ok())
        self.entry.bind('<Escape>', lambda e: self.cancel())
    
    def ok(self):
        self.result = self.entry.get()
        self.destroy()
    
    def cancel(self):
        self.result = None
        self.destroy()

print("Creating test window...")
window = TestAuthWindow()
print("Starting mainloop...")
window.mainloop()
print(f"Result: '{window.result}'")
print("Window closed")

