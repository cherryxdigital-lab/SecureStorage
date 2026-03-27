import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import json
import os
from datetime import datetime

# Color scheme - Modern professional blue and green theme
COLORS = {
    'primary': '#1e3a8a',      # Dark blue
    'secondary': '#3b82f6',    # Blue
    'accent': '#10b981',       # Green
    'accent_dark': '#059669',  # Dark green
    'bg_light': '#f8fafc',     # Almost white
    'bg_medium': '#e2e8f0',    # Light gray
    'text_dark': '#1e293b',    # Very dark blue
    'text_light': '#ffffff',   # White
    'hover': '#dbeafe',        # Light blue hover
    'danger': '#ef4444',       # Red
    'warning': '#f59e0b'       # Amber
}

class AuthenticationWindow(tk.Tk):
    """Main authentication window"""
    def __init__(self, title="🔐 Secure Storage Pro", subtitle=""):
        super().__init__()
        
        self.title(title)
        self.geometry("500x300")
        self.resizable(False, False)
        self.configure(bg=COLORS['bg_light'])
        
        # Center window on screen
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
        
        # Make it always on top
        self.attributes('-topmost', True)
        
        # Header
        header = tk.Frame(self, bg=COLORS['primary'], height=80)
        header.pack(fill=tk.X)
        
        tk.Label(header, text=title, font=("Segoe UI", 18, "bold"), 
                bg=COLORS['primary'], fg=COLORS['text_light']).pack(pady=15)
        
        if subtitle:
            tk.Label(header, text=subtitle, font=("Segoe UI", 11), 
                    bg=COLORS['primary'], fg=COLORS['hover']).pack(pady=(0, 10))
        
        # Content frame
        content = tk.Frame(self, bg=COLORS['bg_light'])
        content.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
        
        tk.Label(content, text="Master Password:", bg=COLORS['bg_light'], 
                font=("Segoe UI", 12, "bold"), fg=COLORS['text_dark']).pack(anchor=tk.W, pady=(0, 10))
        
        self.entry = tk.Entry(content, show="●", font=("Segoe UI", 13), 
                             width=35, bg="#ffffff", fg=COLORS['text_dark'],
                             relief=tk.FLAT, bd=0)
        self.entry.pack(pady=10, ipady=10)
        
        # Add underline effect
        underline = tk.Frame(content, bg=COLORS['secondary'], height=2)
        underline.pack(fill=tk.X)
        
        self.entry.focus()
        
        # Buttons
        btn_frame = tk.Frame(content, bg=COLORS['bg_light'])
        btn_frame.pack(pady=30)
        
        tk.Button(btn_frame, text="🔓 Unlock", command=self.ok, 
                 bg=COLORS['accent'], fg=COLORS['text_light'],
                 font=("Segoe UI", 12, "bold"),
                 padx=30, pady=10, relief=tk.FLAT, cursor="hand2",
                 activebackground=COLORS['accent_dark']).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="❌ Exit", command=self.cancel,
                 bg=COLORS['danger'], fg=COLORS['text_light'],
                 font=("Segoe UI", 12, "bold"),
                 padx=30, pady=10, relief=tk.FLAT, cursor="hand2",
                 activebackground='#dc2626').pack(side=tk.LEFT, padx=5)
        
        self.result = None
        self.protocol("WM_DELETE_WINDOW", self.cancel)
        self.entry.bind('<Return>', lambda e: self.ok())
        self.entry.bind('<Escape>', lambda e: self.cancel())

    def ok(self):
        self.result = self.entry.get()
        self.destroy()

    def cancel(self):
        self.result = None
        self.destroy()

class PasswordDialog(tk.Toplevel):
    def __init__(self, parent, title="Enter Password", subtitle=""):
        super().__init__(parent)
        self.title(title)
        self.geometry("400x220")
        self.resizable(False, False)
        self.configure(bg=COLORS['bg_light'])
        
        # Center on parent
        self.transient(parent)
        self.grab_set()
        
        # Header
        header = tk.Frame(self, bg=COLORS['primary'], height=60)
        header.pack(fill=tk.X)
        
        tk.Label(header, text=title, font=("Segoe UI", 14, "bold"), 
                bg=COLORS['primary'], fg=COLORS['text_light']).pack(pady=10)
        
        if subtitle:
            tk.Label(header, text=subtitle, font=("Segoe UI", 10), 
                    bg=COLORS['primary'], fg=COLORS['hover']).pack()
        
        # Content frame
        content = tk.Frame(self, bg=COLORS['bg_light'])
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        tk.Label(content, text="Password:", bg=COLORS['bg_light'], 
                font=("Segoe UI", 11, "bold"), fg=COLORS['text_dark']).pack(anchor=tk.W)
        
        self.entry = tk.Entry(content, show="●", font=("Segoe UI", 12), 
                             width=30, bg="#ffffff", fg=COLORS['text_dark'],
                             relief=tk.FLAT, bd=0)
        self.entry.pack(pady=10, ipady=8)
        
        # Add underline effect
        underline = tk.Frame(content, bg=COLORS['secondary'], height=2)
        underline.pack(fill=tk.X)
        
        self.entry.focus()
        
        # Buttons
        btn_frame = tk.Frame(content, bg=COLORS['bg_light'])
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="OK", command=self.ok, 
                 bg=COLORS['accent'], fg=COLORS['text_light'],
                 font=("Segoe UI", 11, "bold"),
                 padx=25, pady=8, relief=tk.FLAT, cursor="hand2",
                 activebackground=COLORS['accent_dark']).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="Cancel", command=self.cancel,
                 bg=COLORS['danger'], fg=COLORS['text_light'],
                 font=("Segoe UI", 11, "bold"),
                 padx=25, pady=8, relief=tk.FLAT, cursor="hand2",
                 activebackground='#dc2626').pack(side=tk.LEFT, padx=5)
        
        self.result = None
        self.protocol("WM_DELETE_WINDOW", self.cancel)
        self.entry.bind('<Return>', lambda e: self.ok())
        self.entry.bind('<Escape>', lambda e: self.cancel())
        
        self.wait_window(self)

    def ok(self):
        self.result = self.entry.get()
        self.destroy()

    def cancel(self):
        self.result = None
        self.destroy()

class ItemDialog(tk.Toplevel):
    """Dialog for viewing/editing password details"""
    def __init__(self, parent, title, login="", password=""):
        super().__init__(parent)
        self.title(title)
        self.geometry("500x300")
        self.resizable(False, False)
        self.configure(bg=COLORS['bg_light'])
        
        self.transient(parent)
        self.grab_set()
        
        # Header
        header = tk.Frame(self, bg=COLORS['secondary'], height=50)
        header.pack(fill=tk.X)
        tk.Label(header, text=title, font=("Segoe UI", 14, "bold"), 
                bg=COLORS['secondary'], fg=COLORS['text_light']).pack(pady=10)
        
        # Content
        content = tk.Frame(self, bg=COLORS['bg_light'])
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Login
        tk.Label(content, text="Login:", font=("Segoe UI", 10, "bold"), 
                bg=COLORS['bg_light'], fg=COLORS['text_dark']).pack(anchor=tk.W, pady=(0, 5))
        
        login_var = tk.StringVar(value=login)
        tk.Entry(content, textvariable=login_var, font=("Segoe UI", 11),
                state='readonly', relief=tk.FLAT, bg='#e0e7ff', fg=COLORS['text_dark']).pack(fill=tk.X, pady=(0, 15))
        
        # Password
        tk.Label(content, text="Password:", font=("Segoe UI", 10, "bold"),
                bg=COLORS['bg_light'], fg=COLORS['text_dark']).pack(anchor=tk.W, pady=(0, 5))
        
        password_frame = tk.Frame(content, bg=COLORS['bg_light'])
        password_frame.pack(fill=tk.X, pady=(0, 15))
        
        password_var = tk.StringVar(value=password)
        self.password_entry = tk.Entry(password_frame, textvariable=password_var, 
                                      font=("Segoe UI", 11), show="●",
                                      relief=tk.FLAT, bg='#ffffff', fg=COLORS['text_dark'])
        self.password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        tk.Button(password_frame, text="👁", command=self.toggle_password,
                 bg=COLORS['bg_medium'], relief=tk.FLAT, width=3).pack(side=tk.LEFT, padx=5)
        
        tk.Button(password_frame, text="📋", command=lambda: self.copy_to_clipboard(password),
                 bg=COLORS['bg_medium'], relief=tk.FLAT, width=3).pack(side=tk.LEFT, padx=2)
        
        # Buttons
        btn_frame = tk.Frame(content, bg=COLORS['bg_light'])
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="Close", command=self.destroy,
                 bg=COLORS['secondary'], fg=COLORS['text_light'],
                 font=("Segoe UI", 10, "bold"), padx=20, pady=8,
                 relief=tk.FLAT, cursor="hand2").pack()
        
        self.show_password = False

    def toggle_password(self):
        self.show_password = not self.show_password
        self.password_entry.config(show="" if self.show_password else "●")

    def copy_to_clipboard(self, text):
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()
        messagebox.showinfo("Success", "Password copied to clipboard!")

class SecureStorageApp:
    def __init__(self, root, data):
        self.root = root
        self.data = data
        self.current_path = ['folders', 'root']
        self.search_term = ""
        
        # Configure root window
        self.root.title("🔐 Secure Storage Pro")
        self.root.geometry("1200x750")
        self.root.configure(bg=COLORS['bg_light'])
        
        # Set window icon (if exist)
        try:
            # self.root.iconbitmap('lock.ico')
            pass
        except:
            pass
        
        self._create_menu()
        self._create_toolbar()
        self._create_main_content()
        self._create_status_bar()
        self.populate_tree()

    def _create_menu(self):
        menubar = tk.Menu(self.root, bg=COLORS['bg_medium'], fg=COLORS['text_dark'])
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0, bg=COLORS['bg_light'], fg=COLORS['text_dark'])
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Folder", command=self.create_folder)
        file_menu.add_command(label="Add File", command=self.add_file)
        file_menu.add_command(label="Add Password", command=self.add_password)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0, bg=COLORS['bg_light'], fg=COLORS['text_dark'])
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Delete Selected", command=self.delete_item)
        edit_menu.add_command(label="Rename", command=self.rename_item)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0, bg=COLORS['bg_light'], fg=COLORS['text_dark'])
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Refresh", command=self.refresh)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0, bg=COLORS['bg_light'], fg=COLORS['text_dark'])
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)

    def _create_toolbar(self):
        toolbar = tk.Frame(self.root, bg=COLORS['primary'], height=60)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        # Left side buttons
        left_frame = tk.Frame(toolbar, bg=COLORS['primary'])
        left_frame.pack(side=tk.LEFT, padx=10, pady=10)
        
        buttons = [
            ("📁 New Folder", self.create_folder, COLORS['secondary']),
            ("📄 Add File", self.add_file, COLORS['secondary']),
            ("🔑 Password", self.add_password, COLORS['secondary']),
            ("🗑 Delete", self.delete_item, COLORS['danger']),
            ("👁 View", self.view_item, COLORS['accent']),
            ("💾 Export", self.export_item, COLORS['warning']),
        ]
        
        for text, cmd, color in buttons:
            btn = tk.Button(left_frame, text=text, command=cmd, 
                           bg=color, fg=COLORS['text_light'],
                           font=("Segoe UI", 9, "bold"), padx=10, pady=8,
                           relief=tk.FLAT, cursor="hand2",
                           activebackground=color)
            btn.pack(side=tk.LEFT, padx=5)
        
        # Right side - search
        right_frame = tk.Frame(toolbar, bg=COLORS['primary'])
        right_frame.pack(side=tk.RIGHT, padx=10, pady=10)
        
        tk.Label(right_frame, text="🔍 Search:", bg=COLORS['primary'], 
                fg=COLORS['text_light'], font=("Segoe UI", 10)).pack(side=tk.LEFT, padx=5)
        
        self.search_entry = tk.Entry(right_frame, font=("Segoe UI", 10),
                                     width=20, relief=tk.FLAT, bg=COLORS['text_light'])
        self.search_entry.pack(side=tk.LEFT, padx=5, ipady=5)
        self.search_entry.bind('<KeyRelease>', lambda e: self.search_items())

    def _create_main_content(self):
        main_frame = tk.Frame(self.root, bg=COLORS['bg_light'])
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Paned window
        paned = tk.PanedWindow(main_frame, orient=tk.HORIZONTAL, 
                              bg=COLORS['bg_medium'], sashwidth=5)
        paned.pack(fill=tk.BOTH, expand=True)
        
        # Left pane - Folder tree
        left_pane = tk.Frame(main_frame, bg=COLORS['bg_light'])
        paned.add(left_pane, width=350)
        
        tk.Label(left_pane, text="📂 Folders", font=("Segoe UI", 11, "bold"),
                bg=COLORS['primary'], fg=COLORS['text_light']).pack(fill=tk.X, pady=10)
        
        # Tree with scrollbar
        tree_frame = tk.Frame(left_pane, bg=COLORS['bg_light'])
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tree = ttk.Treeview(tree_frame, yscrollcommand=scrollbar.set, height=20)
        scrollbar.config(command=self.tree.yview)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        self.tree.heading("#0", text="Folders")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        
        # Right pane - Content
        right_pane = tk.Frame(main_frame, bg=COLORS['bg_light'])
        paned.add(right_pane, width=850)
        
        # Path label
        path_frame = tk.Frame(right_pane, bg=COLORS['secondary'])
        path_frame.pack(fill=tk.X, padx=0, pady=0)
        
        self.path_label = tk.Label(path_frame, text="📍 Path: /", 
                                  bg=COLORS['secondary'], fg=COLORS['text_light'],
                                  font=("Segoe UI", 11, "bold"), anchor=tk.W)
        self.path_label.pack(fill=tk.X, padx=15, pady=10)
        
        # Separator
        sep = tk.Frame(right_pane, bg=COLORS['bg_medium'], height=1)
        sep.pack(fill=tk.X)
        
        # Info frame
        info_frame = tk.Frame(right_pane, bg=COLORS['bg_light'])
        info_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.info_label = tk.Label(info_frame, text="", font=("Segoe UI", 9),
                                   bg=COLORS['bg_light'], fg='#64748b')
        self.info_label.pack(anchor=tk.W)
        
        # Listbox with scrollbar
        list_frame = tk.Frame(right_pane, bg=COLORS['bg_light'])
        list_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        scrollbar2 = ttk.Scrollbar(list_frame)
        scrollbar2.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.listbox = tk.Listbox(list_frame, bg=COLORS['text_light'],
                                 font=("Segoe UI", 10), fg=COLORS['text_dark'],
                                 yscrollcommand=scrollbar2.set, relief=tk.FLAT,
                                 selectmode=tk.SINGLE, activestyle='none')
        scrollbar2.config(command=self.listbox.yview)
        self.listbox.pack(fill=tk.BOTH, expand=True)
        
        self.listbox.bind("<Double-1>", lambda e: self.view_item())
        self.listbox.bind("<Delete>", lambda e: self.delete_item())

    def _create_status_bar(self):
        self.status = tk.Label(self.root, text="✓ Ready", bd=1, 
                              relief=tk.SUNKEN, anchor=tk.W,
                              bg=COLORS['bg_medium'], fg=COLORS['text_dark'],
                              font=("Segoe UI", 9))
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    def set_status(self, message):
        self.status.config(text=f"✓ {message}")
        self.root.after(3000, lambda: self.status.config(text="✓ Ready"))

    def populate_tree(self):
        self.tree.delete(*self.tree.get_children())
        def add_folders(parent, path, name):
            item = self.tree.insert(parent, 'end', text=name, open=True)
            folder = self.get_folder(path)
            count = 0
            for key in folder:
                if key not in ['files', 'passwords'] and isinstance(folder[key], dict):
                    add_folders(item, path + [key], key)
                    count += 1
            # Show folder count
            if count > 0 or len(folder.get('files', [])) > 0 or len(folder.get('passwords', [])) > 0:
                files = len(folder.get('files', []))
                passes = len(folder.get('passwords', []))
                suffix = f" ({files}f, {passes}p)" if files + passes > 0 else ""
                self.tree.item(item, text=name + suffix)
        add_folders('', ['folders', 'root'], 'root')

    def get_folder(self, path):
        current = self.data
        for p in path:
            current = current[p]
        return current

    def on_tree_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = selected[0]
            path = self.get_tree_path(item)
            self.current_path = path
            path_display = "/".join(path[2:]) if len(path) > 2 else "root"
            self.path_label.config(text=f"📍 Path: /{path_display}")
            self.update_content()

    def get_tree_path(self, item):
        path = []
        while item:
            text = self.tree.item(item, 'text')
            # Remove count suffix if exists
            text = text.split(' (')[0]
            path.insert(0, text)
            item = self.tree.parent(item)
        full_path = ['folders'] + path
        return full_path

    def update_content(self):
        self.listbox.delete(0, tk.END)
        folder = self.get_folder(self.current_path)
        
        items = []
        for f in folder.get('files', []):
            items.append(('file', f"📄 {f['name']}", f))
        for p in folder.get('passwords', []):
            items.append(('pass', f"🔑 {p['login']}", p))
        
        for item_type, display, data in items:
            self.listbox.insert(tk.END, display)
        
        # Update info
        file_count = len(folder.get('files', []))
        pass_count = len(folder.get('passwords', []))
        folder_count = sum(1 for k in folder if k not in ['files', 'passwords'] and isinstance(folder[k], dict))
        self.info_label.config(text=f"📁 {folder_count} folders  •  📄 {file_count} files  •  🔑 {pass_count} passwords")

    def search_items(self):
        self.search_term = self.search_entry.get().lower()
        self.update_content()

    def create_folder(self):
        name = simpledialog.askstring("New Folder", "Enter folder name:")
        if name and name.strip():
            name = name.strip()
            folder = self.get_folder(self.current_path)
            if name in folder:
                messagebox.showerror("Error", "Folder already exists!")
            else:
                folder[name] = {'files': [], 'passwords': []}
                self.populate_tree()
                self.set_status(f"Folder '{name}' created")

    def add_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            name = os.path.basename(file_path)
            folder = self.get_folder(self.current_path)
            folder['files'].append({'name': name, 'path': file_path})
            self.update_content()
            self.set_status(f"File '{name}' added")

    def add_password(self):
        login = simpledialog.askstring("New Password", "Enter login/username:")
        if login and login.strip():
            password = simpledialog.askstring("New Password", "Enter password:", show="*")
            if password and password.strip():
                folder = self.get_folder(self.current_path)
                folder['passwords'].append({'login': login.strip(), 'password': password})
                self.update_content()
                self.set_status(f"Password for '{login}' added")

    def delete_item(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item")
            return
        
        index = selection[0]
        item_text = self.listbox.get(index)
        folder = self.get_folder(self.current_path)
        
        if messagebox.askyesno("Confirm Delete", f"Delete: {item_text}?"):
            if "🔑" in item_text:
                login = item_text.replace("🔑 ", "")
                folder['passwords'] = [p for p in folder['passwords'] if p['login'] != login]
                self.set_status(f"Password deleted")
            elif "📄" in item_text:
                name = item_text.replace("📄 ", "")
                folder['files'] = [f for f in folder['files'] if f['name'] != name]
                self.set_status(f"File deleted")
            self.update_content()

    def view_item(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item")
            return
        
        index = selection[0]
        item_text = self.listbox.get(index)
        folder = self.get_folder(self.current_path)
        
        if "📄" in item_text:
            name = item_text.replace("📄 ", "")
            for f in folder['files']:
                if f['name'] == name:
                    try:
                        os.startfile(f['path'])
                        self.set_status(f"Opening '{name}'...")
                    except Exception as e:
                        messagebox.showerror("Error", f"Cannot open file: {e}")
                    break
        elif "🔑" in item_text:
            login = item_text.replace("🔑 ", "")
            for p in folder['passwords']:
                if p['login'] == login:
                    ItemDialog(self.root, f"🔐 Password: {login}", login, p['password'])
                    break

    def export_item(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item")
            return
        
        index = selection[0]
        item_text = self.listbox.get(index)
        folder = self.get_folder(self.current_path)
        
        if "📄" in item_text:
            name = item_text.replace("📄 ", "")
            for f in folder['files']:
                if f['name'] == name:
                    dest = filedialog.askdirectory(title="Select destination folder")
                    if dest:
                        try:
                            import shutil
                            shutil.copy(f['path'], dest)
                            self.set_status(f"File exported successfully")
                        except Exception as e:
                            messagebox.showerror("Error", f"Export failed: {e}")
                    break
        elif "🔑" in item_text:
            login = item_text.replace("🔑 ", "")
            dest = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
            if dest:
                try:
                    for p in folder['passwords']:
                        if p['login'] == login:
                            with open(dest, 'w', encoding='utf-8') as file:
                                file.write(f"Login: {p['login']}\n")
                                file.write(f"Password: {p['password']}\n")
                                file.write(f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                            self.set_status(f"Password exported successfully")
                            break
                except Exception as e:
                    messagebox.showerror("Error", f"Export failed: {e}")

    def rename_item(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item")
            return
        
        index = selection[0]
        item_text = self.listbox.get(index).strip('🔑 📄 ')
        new_name = simpledialog.askstring("Rename", f"New name:", initialvalue=item_text)
        if new_name and new_name.strip():
            self.update_content()

    def refresh(self):
        self.populate_tree()
        self.set_status("Refreshed")

    def show_about(self):
        messagebox.showinfo("About", 
            "🔐 Secure Storage Pro\n\n"
            "Version 2.0\n\n"
            "A professional secure storage application\n"
            "for managing files and passwords.\n\n"
            "© 2024")

def run_gui(data):
    root = tk.Tk()
    app = SecureStorageApp(root, data)
    root.mainloop()
    return data