import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os

class SecureStorageApp:
    def __init__(self, root, data):
        self.root = root
        self.data = data
        self.root.title("Secure Storage")
        self.root.geometry("800x600")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.create_wallets_tab()
        self.create_photos_tab()
        self.create_passwords_tab()
        self.create_other_tab()

    def create_wallets_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Wallets")

        listbox = tk.Listbox(tab)
        listbox.pack(fill=tk.BOTH, expand=True)

        for wallet in self.data.get('wallets', []):
            listbox.insert(tk.END, wallet['name'])

        btn_frame = tk.Frame(tab)
        btn_frame.pack()

        btn_add = tk.Button(btn_frame, text="Add", command=lambda: self.add_wallet(listbox))
        btn_add.pack(side=tk.LEFT)

        btn_delete = tk.Button(btn_frame, text="Delete", command=lambda: self.delete_item(listbox, 'wallets'))
        btn_delete.pack(side=tk.LEFT)

        btn_view = tk.Button(btn_frame, text="View", command=lambda: self.view_file(listbox, 'wallets'))
        btn_view.pack(side=tk.LEFT)

        btn_export = tk.Button(btn_frame, text="Export", command=lambda: self.export_file(listbox, 'wallets'))
        btn_export.pack(side=tk.LEFT)

    def create_photos_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Photos")

        listbox = tk.Listbox(tab)
        listbox.pack(fill=tk.BOTH, expand=True)

        for photo in self.data.get('photos', []):
            listbox.insert(tk.END, photo['name'])

        btn_frame = tk.Frame(tab)
        btn_frame.pack()

        btn_add = tk.Button(btn_frame, text="Add", command=lambda: self.add_photo(listbox))
        btn_add.pack(side=tk.LEFT)

        btn_delete = tk.Button(btn_frame, text="Delete", command=lambda: self.delete_item(listbox, 'photos'))
        btn_delete.pack(side=tk.LEFT)

        btn_view = tk.Button(btn_frame, text="View", command=lambda: self.view_file(listbox, 'photos'))
        btn_view.pack(side=tk.LEFT)

        btn_export = tk.Button(btn_frame, text="Export", command=lambda: self.export_file(listbox, 'photos'))
        btn_export.pack(side=tk.LEFT)

    def create_passwords_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Passwords")

        tree = ttk.Treeview(tab, columns=("Login", "Password"), show="headings")
        tree.heading("Login", text="Login")
        tree.heading("Password", text="Password")
        tree.pack(fill=tk.BOTH, expand=True)

        for pwd in self.data.get('passwords', []):
            tree.insert("", tk.END, values=(pwd['login'], pwd['password']))

        btn_frame = tk.Frame(tab)
        btn_frame.pack()

        btn_add = tk.Button(btn_frame, text="Add", command=lambda: self.add_password(tree))
        btn_add.pack(side=tk.LEFT)

        btn_delete = tk.Button(btn_frame, text="Delete", command=lambda: self.delete_password(tree))
        btn_delete.pack(side=tk.LEFT)

        btn_view = tk.Button(btn_frame, text="View", command=lambda: self.view_password(tree))
        btn_view.pack(side=tk.LEFT)

        btn_export = tk.Button(btn_frame, text="Export", command=lambda: self.export_passwords())
        btn_export.pack(side=tk.LEFT)

    def create_other_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Other")

        listbox = tk.Listbox(tab)
        listbox.pack(fill=tk.BOTH, expand=True)

        for item in self.data.get('other', []):
            listbox.insert(tk.END, item['name'])

        btn_frame = tk.Frame(tab)
        btn_frame.pack()

        btn_add = tk.Button(btn_frame, text="Add", command=lambda: self.add_file(listbox))
        btn_add.pack(side=tk.LEFT)

        btn_delete = tk.Button(btn_frame, text="Delete", command=lambda: self.delete_item(listbox, 'other'))
        btn_delete.pack(side=tk.LEFT)

        btn_view = tk.Button(btn_frame, text="View", command=lambda: self.view_file(listbox, 'other'))
        btn_view.pack(side=tk.LEFT)

        btn_export = tk.Button(btn_frame, text="Export", command=lambda: self.export_file(listbox, 'other'))
        btn_export.pack(side=tk.LEFT)

    def add_wallet(self, listbox):
        file_path = filedialog.askopenfilename()
        if file_path:
            name = os.path.basename(file_path)
            self.data['wallets'].append({'name': name, 'path': file_path})
            listbox.insert(tk.END, name)

    def add_photo(self, listbox):
        file_path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.png")])
        if file_path:
            name = os.path.basename(file_path)
            self.data['photos'].append({'name': name, 'path': file_path})
            listbox.insert(tk.END, name)

    def add_password(self, tree):
        login = tk.simpledialog.askstring("Login", "Enter login:")
        password = tk.simpledialog.askstring("Password", "Enter password:", show="*")
        if login and password:
            self.data['passwords'].append({'login': login, 'password': password})
            tree.insert("", tk.END, values=(login, password))

    def add_file(self, listbox):
        file_path = filedialog.askopenfilename()
        if file_path:
            name = os.path.basename(file_path)
            self.data['other'].append({'name': name, 'path': file_path})
            listbox.insert(tk.END, name)

    def delete_item(self, listbox, category):
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            del self.data[category][index]
            listbox.delete(index)

    def view_file(self, listbox, category):
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            path = self.data[category][index]['path']
            os.startfile(path)

    def export_file(self, listbox, category):
        selection = listbox.curselection()
        if selection:
            index = selection[0]
            path = self.data[category][index]['path']
            dest = filedialog.askdirectory()
            if dest:
                import shutil
                shutil.copy(path, dest)

    def delete_password(self, tree):
        selected = tree.selection()
        if selected:
            item = selected[0]
            values = tree.item(item, 'values')
            for i, pwd in enumerate(self.data['passwords']):
                if pwd['login'] == values[0] and pwd['password'] == values[1]:
                    del self.data['passwords'][i]
                    break
            tree.delete(item)

    def view_password(self, tree):
        selected = tree.selection()
        if selected:
            item = selected[0]
            values = tree.item(item, 'values')
            messagebox.showinfo("Password", f"Login: {values[0]}\nPassword: {values[1]}")

    def export_passwords(self):
        dest = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if dest:
            with open(dest, 'w') as f:
                f.write("Login,Password\n")
                for pwd in self.data['passwords']:
                    f.write(f"{pwd['login']},{pwd['password']}\n")

def run_gui(data):
    root = tk.Tk()
    app = SecureStorageApp(root, data)
    root.mainloop()
    return data