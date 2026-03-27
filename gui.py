import math
import os
import random
import shutil
import string
import sys
import tempfile
import tkinter as tk
import tkinter.font as tkfont
from datetime import datetime
from tkinter import filedialog, messagebox, ttk
from uuid import uuid4

try:
    from tkinterdnd2 import COPY, DND_FILES, TkinterDnD
    DND_ROOT_AVAILABLE = True
except ImportError:
    COPY = None
    DND_FILES = None
    TkinterDnD = None
    DND_ROOT_AVAILABLE = False


THEME = {
    "bg": "#f4f7fb",
    "surface": "#ffffff",
    "surface_2": "#f8fbff",
    "surface_3": "#eef4fb",
    "border": "#d9e3ef",
    "border_strong": "#c7d5e6",
    "text": "#172334",
    "muted": "#68778c",
    "muted_2": "#8b9ab0",
    "accent": "#5b8cff",
    "accent_hover": "#4a79ea",
    "accent_soft": "#e9f0ff",
    "pink": "#ff4f9a",
    "pink_hover": "#ec3f8b",
    "pink_soft": "#ffe6f2",
    "success": "#1faa72",
    "success_soft": "#e8faf2",
    "danger": "#e25563",
    "danger_hover": "#d14351",
    "danger_soft": "#ffecef",
    "shadow": "#dde6f1",
    "select": "#edf3ff",
}

FONTS = {
    "hero": ("Arial", 18, "bold"),
    "title": ("Arial", 14, "bold"),
    "subtitle": ("Arial", 12, "bold"),
    "body": ("Arial", 10),
    "body_bold": ("Arial", 10, "bold"),
    "small": ("Arial", 9),
    "small_bold": ("Arial", 9, "bold"),
}

BUTTONS = {
    "primary": {
        "bg": THEME["pink"],
        "hover": THEME["pink_hover"],
        "fg": "#ffffff",
        "border": THEME["pink"],
    },
    "accent": {
        "bg": THEME["accent"],
        "hover": THEME["accent_hover"],
        "fg": "#ffffff",
        "border": THEME["accent"],
    },
    "soft": {
        "bg": "#f2f6fc",
        "hover": "#eaf1fa",
        "fg": THEME["text"],
        "border": "#f2f6fc",
    },
    "ghost": {
        "bg": "#f7faff",
        "hover": "#eef4fb",
        "fg": THEME["text"],
        "border": "#f7faff",
    },
    "danger": {
        "bg": THEME["danger_soft"],
        "hover": "#ffe0e5",
        "fg": THEME["danger"],
        "border": THEME["danger_soft"],
    },
}

FILE_KIND_LABELS = {
    "image": "PHOTO",
    "pdf": "PDF",
    "word": "WORD",
    "excel": "EXCEL",
    "powerpoint": "SLIDE",
    "archive": "ZIP",
    "audio": "AUDIO",
    "video": "VIDEO",
    "text": "NOTE",
    "code": "CODE",
    "file": "FILE",
    "password": "KEY",
}

FILE_KIND_ICONS = {
    "image": "🖼",
    "pdf": "📕",
    "word": "📝",
    "excel": "📊",
    "powerpoint": "📽",
    "archive": "🗜",
    "audio": "🎵",
    "video": "🎬",
    "text": "📓",
    "code": "💻",
    "file": "📄",
    "password": "🔐",
}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"}
WORD_EXTENSIONS = {".doc", ".docx", ".rtf", ".odt"}
EXCEL_EXTENSIONS = {".xls", ".xlsx", ".csv", ".ods"}
POWERPOINT_EXTENSIONS = {".ppt", ".pptx", ".odp"}
ARCHIVE_EXTENSIONS = {".zip", ".rar", ".7z", ".tar", ".gz"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".flac", ".ogg", ".m4a"}
VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
TEXT_EXTENSIONS = {".txt", ".md", ".log", ".ini", ".json", ".yaml", ".yml"}
CODE_EXTENSIONS = {".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".sql", ".java", ".cs", ".cpp", ".c"}


def ensure_item_id(item):
    if "id" not in item:
        item["id"] = uuid4().hex
    return item


def normalize_folder(folder):
    folder.setdefault("files", [])
    folder.setdefault("passwords", [])

    for item in folder["files"]:
        ensure_item_id(item)
        item.setdefault("name", os.path.basename(item.get("path", "")) or "Unnamed file")
        item.setdefault("path", "")

    for item in folder["passwords"]:
        ensure_item_id(item)
        item.setdefault("title", "")
        item.setdefault("login", "")
        item.setdefault("password", "")
        item.setdefault("url", "")
        item.setdefault("notes", "")

    for key, value in folder.items():
        if key not in {"files", "passwords"} and isinstance(value, dict):
            normalize_folder(value)


def infer_file_kind(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in IMAGE_EXTENSIONS:
        return "image"
    if ext == ".pdf":
        return "pdf"
    if ext in WORD_EXTENSIONS:
        return "word"
    if ext in EXCEL_EXTENSIONS:
        return "excel"
    if ext in POWERPOINT_EXTENSIONS:
        return "powerpoint"
    if ext in ARCHIVE_EXTENSIONS:
        return "archive"
    if ext in AUDIO_EXTENSIONS:
        return "audio"
    if ext in VIDEO_EXTENSIONS:
        return "video"
    if ext in TEXT_EXTENSIONS:
        return "text"
    if ext in CODE_EXTENSIONS:
        return "code"
    return "file"


def create_app_root():
    if DND_ROOT_AVAILABLE:
        try:
            root = TkinterDnD.Tk()
            root._supports_external_dnd = True
            return root
        except Exception:
            pass
    root = tk.Tk()
    root._supports_external_dnd = False
    return root


def get_resource_path(relative_path):
    # При сборке PyInstaller onefile ресурсы попадают во временную папку
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)


def get_logo_path():
    return get_resource_path("cherryx.png")


def load_logo_image(max_width=54):
    logo_path = get_logo_path()
    if not os.path.exists(logo_path):
        return None
    try:
        image = tk.PhotoImage(file=logo_path)
    except Exception:
        return None
    if image.width() > max_width:
        scale = max(1, math.ceil(image.width() / max_width))
        image = image.subsample(scale, scale)
    return image


class PillButton(tk.Canvas):
    def __init__(self, parent, text, command, variant="soft", font=None, width=None, padx=16, pady=10, radius=14):
        self.palette = BUTTONS[variant]
        self.text = text
        self.command = command
        self.font = font or FONTS["small_bold"]
        self.font_obj = tkfont.Font(font=self.font)
        self.radius = radius
        self.padx = padx
        self.pady = pady
        self.parent_bg = parent.cget("bg")
        self.pressed = False

        measured = self.font_obj.measure(text)
        if width:
            measured = max(measured, self.font_obj.measure("M" * width))
        canvas_width = measured + (padx * 2)
        canvas_height = self.font_obj.metrics("linespace") + (pady * 2)

        super().__init__(
            parent,
            width=canvas_width,
            height=canvas_height,
            bg=self.parent_bg,
            bd=0,
            highlightthickness=0,
            cursor="hand2",
        )
        self.draw(self.palette["bg"])
        for target in (self,):
            target.bind("<Enter>", self.on_enter)
            target.bind("<Leave>", self.on_leave)
            target.bind("<ButtonPress-1>", self.on_press)
            target.bind("<ButtonRelease-1>", self.on_release)

    def rounded_rect(self, x1, y1, x2, y2, r, fill, outline):
        self.create_arc(x1, y1, x1 + r * 2, y1 + r * 2, start=90, extent=90, fill=fill, outline=outline)
        self.create_arc(x2 - r * 2, y1, x2, y1 + r * 2, start=0, extent=90, fill=fill, outline=outline)
        self.create_arc(x1, y2 - r * 2, x1 + r * 2, y2, start=180, extent=90, fill=fill, outline=outline)
        self.create_arc(x2 - r * 2, y2 - r * 2, x2, y2, start=270, extent=90, fill=fill, outline=outline)
        self.create_rectangle(x1 + r, y1, x2 - r, y2, fill=fill, outline=outline)
        self.create_rectangle(x1, y1 + r, x2, y2 - r, fill=fill, outline=outline)

    def draw(self, fill):
        self.delete("all")
        w = max(2, self.winfo_reqwidth() - 1)
        h = max(2, self.winfo_reqheight() - 1)
        r = min(self.radius, h // 2, w // 2)
        self.rounded_rect(1, 1, w, h, r, fill, fill)
        self.create_text(w / 2, h / 2, text=self.text, fill=self.palette["fg"], font=self.font)

    def on_enter(self, _event=None):
        if not self.pressed:
            self.draw(self.palette["hover"])

    def on_leave(self, _event=None):
        self.pressed = False
        self.draw(self.palette["bg"])

    def on_press(self, _event=None):
        self.pressed = True
        self.draw(self.palette["hover"])

    def on_release(self, _event=None):
        if self.pressed:
            self.pressed = False
            self.draw(self.palette["bg"])
            if callable(self.command):
                self.command()


def make_button(parent, text, command, variant="soft", font=None, **kwargs):
    palette = BUTTONS[variant]
    options = {
        "text": text,
        "command": command,
        "bg": palette["bg"],
        "fg": palette["fg"],
        "activebackground": palette["hover"],
        "activeforeground": palette["fg"],
        "relief": tk.FLAT,
        "bd": 0,
        "highlightthickness": 0,
        "cursor": "hand2",
        "font": font or FONTS["small_bold"],
    }
    options.update(kwargs)
    return tk.Button(parent, **options)


class Card(tk.Frame):
    def __init__(self, parent, bg=None, border=None, **kwargs):
        super().__init__(
            parent,
            bg=bg or THEME["surface"],
            highlightbackground=border or THEME["border"],
            highlightthickness=1,
            bd=0,
            **kwargs,
        )


class BaseDialog(tk.Toplevel):
    def __init__(self, parent, title, subtitle="", size="760x620"):
        super().__init__(parent)
        self.configure(bg=THEME["bg"])
        self.title(title)
        self.geometry(size)
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.logo_img = load_logo_image(48)
        if self.logo_img:
            try:
                self.iconphoto(True, self.logo_img)
            except Exception:
                pass

        w, h = [int(part) for part in size.split("x")]
        x = max(0, (self.winfo_screenwidth() // 2) - (w // 2))
        y = max(0, (self.winfo_screenheight() // 2) - (h // 2))
        self.geometry(f"{w}x{h}+{x}+{y}")

        self.shell = Card(self, bg=THEME["surface"], border=THEME["border_strong"])
        self.shell.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)

        header = tk.Frame(self.shell, bg=THEME["surface"])
        header.pack(fill=tk.X, padx=22, pady=(20, 12))
        if self.logo_img:
            tk.Label(header, image=self.logo_img, bg=THEME["surface"]).pack(side=tk.LEFT, padx=(0, 12))
        title_wrap = tk.Frame(header, bg=THEME["surface"])
        title_wrap.pack(side=tk.LEFT)
        tk.Label(title_wrap, text=title, font=FONTS["title"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W)
        if subtitle:
            tk.Label(title_wrap, text=subtitle, font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(3, 0))

        line = tk.Frame(self.shell, bg=THEME["surface"])
        line.pack(fill=tk.X, padx=22, pady=(0, 14))
        tk.Frame(line, bg=THEME["accent"], height=3).pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Frame(line, bg=THEME["pink"], height=3, width=96).pack(side=tk.LEFT, padx=(8, 0))

    def fit_to_content(self, min_width=None, min_height=None):
        self.update_idletasks()
        current_width = self.winfo_width()
        current_height = self.winfo_height()
        width = max(min_width or current_width, self.winfo_reqwidth() + 12)
        height = max(min_height or current_height, self.winfo_reqheight() + 12)
        width = min(width, max(360, self.winfo_screenwidth() - 80))
        height = min(height, max(280, self.winfo_screenheight() - 80))
        x = max(0, (self.winfo_screenwidth() // 2) - (width // 2))
        y = max(0, (self.winfo_screenheight() // 2) - (height // 2))
        self.geometry(f"{width}x{height}+{x}+{y}")


class AuthenticationWindow(tk.Tk):
    def __init__(self, title="Secure Storage Pro", subtitle="Enter your master password"):
        super().__init__()
        self.result = None
        self.logo_img = load_logo_image(56)
        self.title(title)
        self.geometry("540x340")
        self.resizable(False, False)
        self.configure(bg=THEME["bg"])
        if self.logo_img:
            try:
                self.iconphoto(True, self.logo_img)
            except Exception:
                pass

        x = max(0, (self.winfo_screenwidth() // 2) - 270)
        y = max(0, (self.winfo_screenheight() // 2) - 170)
        self.geometry(f"540x340+{x}+{y}")
        self.attributes("-topmost", True)
        self.after(250, lambda: self.attributes("-topmost", False))

        shell = Card(self, bg=THEME["surface"], border=THEME["border_strong"])
        shell.pack(fill=tk.BOTH, expand=True, padx=18, pady=18)

        header = tk.Frame(shell, bg=THEME["surface"])
        header.pack(fill=tk.X, padx=24, pady=(24, 12))
        if self.logo_img:
            tk.Label(header, image=self.logo_img, bg=THEME["surface"]).pack(side=tk.LEFT, padx=(0, 12))
        text_wrap = tk.Frame(header, bg=THEME["surface"])
        text_wrap.pack(side=tk.LEFT)
        tk.Label(text_wrap, text=title, font=FONTS["hero"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W)
        tk.Label(text_wrap, text=subtitle, font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(3, 0))

        line = tk.Frame(shell, bg=THEME["surface"])
        line.pack(fill=tk.X, padx=24, pady=(0, 18))
        tk.Frame(line, bg=THEME["accent"], height=3).pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Frame(line, bg=THEME["pink"], height=3, width=88).pack(side=tk.LEFT, padx=(8, 0))

        body = tk.Frame(shell, bg=THEME["surface"])
        body.pack(fill=tk.BOTH, expand=True, padx=24)
        tk.Label(body, text="Master Password", font=FONTS["body_bold"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W, pady=(0, 8))

        entry_wrap = Card(body, bg=THEME["surface_2"], border=THEME["border"])
        entry_wrap.pack(fill=tk.X)
        self.password_entry = tk.Entry(entry_wrap, show="*", font=("Arial", 12), bd=0, relief=tk.FLAT, bg=THEME["surface_2"], fg=THEME["text"], insertbackground=THEME["pink"])
        self.password_entry.pack(fill=tk.X, padx=14, pady=14)

        tk.Label(body, text="Access is checked locally on this computer.", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(10, 0))

        footer = tk.Frame(shell, bg=THEME["surface"])
        footer.pack(fill=tk.X, padx=24, pady=(18, 22))
        make_button(footer, "Unlock", self.save, variant="primary", font=FONTS["body_bold"], padx=22, pady=10).pack(side=tk.LEFT)
        make_button(footer, "Cancel", self.cancel, variant="soft", font=FONTS["body_bold"], padx=22, pady=10).pack(side=tk.LEFT, padx=8)

        self.bind("<Return>", lambda _e: self.save())
        self.bind("<Escape>", lambda _e: self.cancel())
        self.protocol("WM_DELETE_WINDOW", self.cancel)
        self.password_entry.focus_set()

    def save(self):
        self.result = self.password_entry.get()
        self.destroy()

    def cancel(self):
        self.result = None
        self.destroy()


class TextPromptDialog(BaseDialog):
    def __init__(self, parent, title, subtitle, button_text="Save"):
        super().__init__(parent, title, subtitle, "500x360")
        self.result = None

        body_wrap = tk.Frame(self.shell, bg=THEME["surface"])
        body_wrap.pack(fill=tk.BOTH, expand=True, padx=22)
        canvas = tk.Canvas(body_wrap, bg=THEME["surface"], bd=0, highlightthickness=0)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll = ttk.Scrollbar(body_wrap, command=canvas.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.configure(yscrollcommand=scroll.set)

        body = tk.Frame(canvas, bg=THEME["surface"])
        window_id = canvas.create_window((0, 0), window=body, anchor=tk.NW)

        def on_body_config(_event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def on_canvas_config(event):
            canvas.itemconfigure(window_id, width=event.width)

        body.bind("<Configure>", on_body_config)
        canvas.bind("<Configure>", on_canvas_config)

        tk.Label(body, text="Name", font=FONTS["body_bold"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W, pady=(0, 8))
        field = Card(body, bg=THEME["surface_2"], border=THEME["border"])
        field.pack(fill=tk.X, pady=(0, 10))
        self.var = tk.StringVar()
        entry = tk.Entry(field, textvariable=self.var, font=("Arial", 11), bd=0, relief=tk.FLAT, bg=THEME["surface_2"], fg=THEME["text"], insertbackground=THEME["pink"])
        entry.pack(fill=tk.X, padx=12, pady=12)
        tk.Label(body, text="The footer stays fixed below, so Save and Cancel are always visible.", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(4, 0))

        footer = tk.Frame(self.shell, bg=THEME["surface"])
        footer.pack(fill=tk.X, padx=22, pady=(14, 20))
        make_button(footer, button_text, self.confirm, variant="primary", padx=18, pady=10).pack(side=tk.LEFT)
        make_button(footer, "Cancel", self.destroy, variant="soft", padx=18, pady=10).pack(side=tk.LEFT, padx=8)

        self.bind("<Return>", lambda _e: self.confirm())
        self.bind("<Escape>", lambda _e: self.destroy())
        self.fit_to_content(500, 360)
        entry.focus_set()
        self.wait_window()

    def confirm(self):
        self.result = self.var.get().strip()
        self.destroy()


class PasswordEditDialog(BaseDialog):
    def __init__(self, parent, title, password_data=None, callback=None):
        super().__init__(parent, title, "Edit credentials, notes, and recovery details.", "840x740")
        self.callback = callback
        self.show_password = False
        if password_data is None:
            password_data = {"title": "", "login": "", "password": "", "url": "", "notes": ""}

        self.title_var = tk.StringVar(value=password_data.get("title", ""))
        self.login_var = tk.StringVar(value=password_data.get("login", ""))
        self.password_var = tk.StringVar(value=password_data.get("password", ""))
        self.url_var = tk.StringVar(value=password_data.get("url", ""))

        canvas_wrap = tk.Frame(self.shell, bg=THEME["surface"])
        canvas_wrap.pack(fill=tk.BOTH, expand=True, padx=22)
        canvas = tk.Canvas(canvas_wrap, bg=THEME["surface"], bd=0, highlightthickness=0)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll = ttk.Scrollbar(canvas_wrap, command=canvas.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.configure(yscrollcommand=scroll.set)

        form = tk.Frame(canvas, bg=THEME["surface"])
        window_id = canvas.create_window((0, 0), window=form, anchor=tk.NW)

        def on_form_config(_event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def on_canvas_config(event):
            canvas.itemconfigure(window_id, width=event.width)

        form.bind("<Configure>", on_form_config)
        canvas.bind("<Configure>", on_canvas_config)

        top = Card(form, bg=THEME["surface_2"], border=THEME["border"])
        top.pack(fill=tk.X, pady=(0, 14))
        self._section_title(top, "Identity", "Name the key clearly, so it is easy to spot later.")
        identity_body = tk.Frame(top, bg=THEME["surface_2"])
        identity_body.pack(fill=tk.X, padx=16, pady=(0, 10))
        self._entry_field(identity_body, "Title / Name", self.title_var, bg=THEME["surface_2"])
        self._entry_field(identity_body, "Login / Username", self.login_var, bg=THEME["surface_2"])
        self._entry_field(identity_body, "Website / URL", self.url_var, bg=THEME["surface_2"])

        security = Card(form, bg=THEME["surface_2"], border=THEME["border"])
        security.pack(fill=tk.X, pady=(0, 14))
        self._section_title(security, "Security", "Generate, reveal, or copy the password when needed.")
        security_body = tk.Frame(security, bg=THEME["surface_2"])
        security_body.pack(fill=tk.X, padx=16, pady=(0, 16))
        tk.Label(security_body, text="Password", font=FONTS["body_bold"], bg=THEME["surface_2"], fg=THEME["text"]).pack(anchor=tk.W, pady=(0, 8))
        row = tk.Frame(security_body, bg=THEME["surface_2"])
        row.pack(fill=tk.X)
        entry_wrap = Card(row, bg=THEME["surface"], border=THEME["border"])
        entry_wrap.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.password_entry = tk.Entry(entry_wrap, textvariable=self.password_var, show="*", font=("Arial", 11), bd=0, relief=tk.FLAT, bg=THEME["surface"], fg=THEME["text"], insertbackground=THEME["accent"])
        self.password_entry.pack(fill=tk.X, padx=12, pady=12)
        make_button(row, "👁 Show", self.toggle_password, variant="soft", width=8, padx=10, pady=10).pack(side=tk.LEFT, padx=2)
        make_button(row, "📋 Copy", self.copy_password, variant="soft", width=8, padx=10, pady=10).pack(side=tk.LEFT, padx=2)
        make_button(row, "⚡ Generate", self.generate_password, variant="primary", width=10, padx=10, pady=10).pack(side=tk.LEFT, padx=2)

        notes = Card(form, bg=THEME["surface_2"], border=THEME["border"])
        notes.pack(fill=tk.BOTH, expand=True)
        self._section_title(notes, "Description", "Keep hints, recovery details, or support notes here.")
        notes_wrap = Card(notes, bg=THEME["surface"], border=THEME["border"])
        notes_wrap.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 16))
        self.notes_text = tk.Text(notes_wrap, font=("Arial", 10), height=10, bd=0, relief=tk.FLAT, bg=THEME["surface"], fg=THEME["text"], insertbackground=THEME["accent"], wrap="word")
        self.notes_text.pack(fill=tk.BOTH, expand=True, padx=12, pady=12)
        self.notes_text.insert(tk.END, password_data.get("notes", ""))

        footer = tk.Frame(self.shell, bg=THEME["surface"])
        footer.pack(fill=tk.X, padx=22, pady=(14, 20))
        tk.Label(footer, text="Ctrl+S or Enter also saves this key.", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(side=tk.RIGHT)
        make_button(footer, "💾 Save Key", self.save, variant="primary", font=FONTS["body_bold"], padx=20, pady=10).pack(side=tk.LEFT)
        make_button(footer, "Cancel", self.destroy, variant="soft", font=FONTS["body_bold"], padx=20, pady=10).pack(side=tk.LEFT, padx=8)

        self.bind("<Control-s>", lambda _e: self.save())
        self.bind("<Return>", lambda _e: self.save())
        self.protocol("WM_DELETE_WINDOW", self.destroy)
        self.fit_to_content(840, 740)

    def _section_title(self, parent, title, subtitle):
        tk.Label(parent, text=title, font=FONTS["subtitle"], bg=parent.cget("bg"), fg=THEME["text"]).pack(anchor=tk.W, padx=16, pady=(16, 4))
        tk.Label(parent, text=subtitle, font=FONTS["small"], bg=parent.cget("bg"), fg=THEME["muted"]).pack(anchor=tk.W, padx=16, pady=(0, 12))

    def _entry_field(self, parent, label, variable, bg):
        tk.Label(parent, text=label, font=FONTS["body_bold"], bg=bg, fg=THEME["text"]).pack(anchor=tk.W, pady=(0, 8))
        wrap = Card(parent, bg=THEME["surface"], border=THEME["border"])
        wrap.pack(fill=tk.X, pady=(0, 16))
        entry = tk.Entry(wrap, textvariable=variable, font=("Arial", 11), bd=0, relief=tk.FLAT, bg=THEME["surface"], fg=THEME["text"], insertbackground=THEME["accent"])
        entry.pack(fill=tk.X, padx=12, pady=12)
        return entry

    def toggle_password(self):
        self.show_password = not self.show_password
        self.password_entry.config(show="" if self.show_password else "*")

    def copy_password(self):
        self.clipboard_clear()
        self.clipboard_append(self.password_var.get())
        self.update()
        messagebox.showinfo("Copied", "Password copied to clipboard.", parent=self)

    def generate_password(self):
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        self.password_var.set("".join(random.choice(chars) for _ in range(16)))

    def save(self):
        result = {
            "title": self.title_var.get().strip(),
            "login": self.login_var.get().strip(),
            "password": self.password_var.get().strip(),
            "url": self.url_var.get().strip(),
            "notes": self.notes_text.get("1.0", tk.END).strip(),
        }
        if self.callback:
            ok = self.callback(result)
            if ok is False:
                return
        self.destroy()


class ChangeMasterPasswordDialog(BaseDialog):
    def __init__(self, parent):
        super().__init__(parent, "Change Master Password", "Update the vault password and re-encrypt storage.", "540x430")
        self.result = None

        body = tk.Frame(self.shell, bg=THEME["surface"])
        body.pack(fill=tk.BOTH, expand=True, padx=22)

        self.current_var = tk.StringVar()
        self.new_var = tk.StringVar()
        self.confirm_var = tk.StringVar()

        self.current_entry = self._password_field(body, "Current Password", self.current_var)
        self._password_field(body, "New Password", self.new_var)
        self._password_field(body, "Confirm New Password", self.confirm_var)
        tk.Label(
            body,
            text="The vault will keep working in this session with the new password.",
            font=FONTS["small"],
            bg=THEME["surface"],
            fg=THEME["muted"],
        ).pack(anchor=tk.W, pady=(4, 0))

        footer = tk.Frame(self.shell, bg=THEME["surface"])
        footer.pack(fill=tk.X, padx=22, pady=(18, 20))
        make_button(footer, "Save Password", self.confirm, variant="primary", padx=18, pady=10).pack(side=tk.LEFT)
        make_button(footer, "Cancel", self.destroy, variant="soft", padx=18, pady=10).pack(side=tk.LEFT, padx=8)

        self.bind("<Return>", lambda _e: self.confirm())
        self.bind("<Escape>", lambda _e: self.destroy())
        self.fit_to_content(540, 430)
        self.current_entry.focus_set()
        self.wait_window()

    def _password_field(self, parent, label, variable):
        tk.Label(parent, text=label, font=FONTS["body_bold"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W, pady=(0, 8))
        wrap = Card(parent, bg=THEME["surface_2"], border=THEME["border"])
        wrap.pack(fill=tk.X, pady=(0, 12))
        entry = tk.Entry(
            wrap,
            textvariable=variable,
            show="*",
            font=("Arial", 11),
            bd=0,
            relief=tk.FLAT,
            bg=THEME["surface_2"],
            fg=THEME["text"],
            insertbackground=THEME["pink"],
        )
        entry.pack(fill=tk.X, padx=12, pady=12)
        return entry

    def confirm(self):
        current_password = self.current_var.get().strip()
        new_password = self.new_var.get().strip()
        confirm_password = self.confirm_var.get().strip()

        if not current_password or not new_password or not confirm_password:
            messagebox.showwarning("Warning", "Fill in all password fields.", parent=self)
            return
        if new_password != confirm_password:
            messagebox.showwarning("Warning", "New password confirmation does not match.", parent=self)
            return
        if len(new_password) < 4:
            messagebox.showwarning("Warning", "New password must be at least 4 characters.", parent=self)
            return

        self.result = {
            "current_password": current_password,
            "new_password": new_password,
        }
        self.destroy()


class SecureStorageApp:
    def __init__(self, root, data, save_callback=None, change_password_callback=None):
        self.root = root
        self.data = data
        self.save_callback = save_callback
        self.change_password_callback = change_password_callback
        self.current_path = ["folders", "root"]
        self.search_term = ""
        self.status_reset_job = None
        self.visible_items = []
        self.dragged_item = None
        self.drag_start_index = None
        self.drag_source_path = None
        self.tree_menu_target = None
        self.dnd_enabled = bool(getattr(root, "_supports_external_dnd", False))
        self.logo_img = load_logo_image(52)

        normalize_folder(self.data["folders"]["root"])
        self._setup_window()
        self._setup_styles()
        self._build_ui()
        self._bind_shortcuts()
        self.populate_tree()
        self.select_path(self.current_path)

    def _setup_window(self):
        self.root.title("Secure Storage Pro")
        self.root.configure(bg=THEME["bg"])
        if self.logo_img:
            try:
                self.root.iconphoto(True, self.logo_img)
            except Exception:
                pass
        width, height = 1460, 880
        x = max(0, (self.root.winfo_screenwidth() // 2) - (width // 2))
        y = max(0, (self.root.winfo_screenheight() // 2) - (height // 2))
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.minsize(1220, 760)
        self.root.protocol("WM_DELETE_WINDOW", self._close)
        self.root.after(60, self.root.focus_force)

    def _setup_styles(self):
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure(
            "Treeview",
            background=THEME["surface_2"],
            fieldbackground=THEME["surface_2"],
            foreground=THEME["text"],
            rowheight=30,
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=THEME["surface_3"],
            foreground=THEME["text"],
            relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", THEME["select"])],
            foreground=[("selected", THEME["text"])],
        )
        style.configure(
            "Vertical.TScrollbar",
            background=THEME["surface_2"],
            troughcolor=THEME["surface"],
            bordercolor=THEME["surface"],
            arrowcolor=THEME["muted"],
            relief="flat",
        )

    def _build_ui(self):
        shell = tk.Frame(self.root, bg=THEME["bg"])
        shell.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)

        self.toolbar = Card(shell, bg=THEME["surface"], border=THEME["border_strong"])
        self.toolbar.pack(fill=tk.X)

        brand = tk.Frame(self.toolbar, bg=THEME["surface"])
        brand.pack(side=tk.LEFT, padx=20, pady=18)
        row = tk.Frame(brand, bg=THEME["surface"])
        row.pack(anchor=tk.W)
        if self.logo_img:
            tk.Label(row, image=self.logo_img, bg=THEME["surface"]).pack(side=tk.LEFT, padx=(0, 12))
        text = tk.Frame(row, bg=THEME["surface"])
        text.pack(side=tk.LEFT)
        tk.Label(text, text="Secure Storage Pro", font=FONTS["hero"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W)
        subtitle = "Beautiful secure workspace" if not self.dnd_enabled else "Beautiful secure workspace • drag and drop ready"
        tk.Label(text, text=subtitle, font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(3, 0))
        chip = tk.Label(brand, text="Encrypted local vault", bg=THEME["pink_soft"], fg=THEME["pink"], font=FONTS["small_bold"], padx=12, pady=5)
        chip.pack(anchor=tk.W, pady=(10, 0))

        actions = tk.Frame(self.toolbar, bg=THEME["surface"])
        actions.pack(side=tk.LEFT, padx=10, pady=18)
        btns = [
            ("📁 New Folder", self.create_folder, "soft"),
            ("📄 Add File", self.add_file, "soft"),
            ("🔐 Add Key", self.add_password, "primary"),
            ("🔑 Change Password", self.change_master_password, "soft"),
            ("🗑 Delete Folder", self.delete_current_folder, "danger"),
            ("💾 Save", self.save, "accent"),
        ]
        for label, callback, variant in btns:
            make_button(actions, label, callback, variant=variant, padx=15, pady=10).pack(side=tk.LEFT, padx=4)

        search = Card(self.toolbar, bg=THEME["surface_2"], border=THEME["border"])
        search.pack(side=tk.RIGHT, padx=20, pady=18)
        tk.Label(search, text="🔎", bg=THEME["surface_2"], fg=THEME["muted"], font=FONTS["body"]).pack(side=tk.LEFT, padx=(12, 6))
        self.search_entry = tk.Entry(search, font=("Arial", 10), width=28, bd=0, relief=tk.FLAT, bg=THEME["surface_2"], fg=THEME["text"], insertbackground=THEME["accent"])
        self.search_entry.pack(side=tk.LEFT, padx=(0, 8), ipady=10)
        self.search_entry.bind("<KeyRelease>", lambda _e: self.search_items())
        make_button(search, "Clear", self.clear_search, variant="soft", padx=12, pady=8).pack(side=tk.LEFT, padx=(0, 10))

        nav = Card(shell, bg=THEME["surface_3"], border=THEME["border"])
        nav.pack(fill=tk.X, pady=(12, 0))
        nav_top = tk.Frame(nav, bg=THEME["surface_3"])
        nav_top.pack(fill=tk.X, padx=18, pady=(14, 10))
        left = tk.Frame(nav_top, bg=THEME["surface_3"])
        left.pack(side=tk.LEFT)
        tk.Label(left, text="Navigation", font=FONTS["subtitle"], bg=THEME["surface_3"], fg=THEME["text"]).pack(anchor=tk.W)
        tk.Label(left, text="Browse folders, filter items, and keep the vault organized.", font=FONTS["small"], bg=THEME["surface_3"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(3, 0))
        right = tk.Frame(nav_top, bg=THEME["surface_3"])
        right.pack(side=tk.RIGHT)
        make_button(right, "⌂ Root", self.go_root, variant="ghost", padx=14, pady=8).pack(side=tk.LEFT, padx=3)
        make_button(right, "↑ Up", self.go_up, variant="ghost", padx=14, pady=8).pack(side=tk.LEFT, padx=3)
        make_button(right, "⟳ Refresh", self.refresh, variant="ghost", padx=14, pady=8).pack(side=tk.LEFT, padx=3)

        self.breadcrumb_label = tk.Label(nav, text="Home", bg=THEME["surface_3"], fg=THEME["muted"], font=FONTS["body"])
        self.breadcrumb_label.pack(fill=tk.X, padx=18)
        nav_meta = tk.Frame(nav, bg=THEME["surface_3"])
        nav_meta.pack(fill=tk.X, padx=18, pady=(6, 14))
        self.path_label = tk.Label(nav_meta, text="/ root", bg=THEME["surface_3"], fg=THEME["text"], font=("Arial", 13, "bold"))
        self.path_label.pack(side=tk.LEFT)
        self.filter_badge = tk.Label(nav_meta, text="All items", bg=THEME["surface"], fg=THEME["muted"], font=FONTS["small_bold"], padx=10, pady=4)
        self.filter_badge.pack(side=tk.RIGHT)

        body = tk.Frame(shell, bg=THEME["bg"])
        body.pack(fill=tk.BOTH, expand=True, pady=(12, 0))
        paned = tk.PanedWindow(body, orient=tk.HORIZONTAL, bg=THEME["bg"], sashwidth=8, showhandle=False)
        paned.pack(fill=tk.BOTH, expand=True)

        self.left_card = Card(paned, bg=THEME["surface"], border=THEME["border_strong"])
        paned.add(self.left_card, width=355)
        self.right_card = Card(paned, bg=THEME["surface"], border=THEME["border_strong"])
        paned.add(self.right_card, width=1060)

        left_head = tk.Frame(self.left_card, bg=THEME["surface"])
        left_head.pack(fill=tk.X, padx=16, pady=(16, 10))
        tk.Label(left_head, text="Folders", font=FONTS["subtitle"], bg=THEME["surface"], fg=THEME["text"]).pack(anchor=tk.W)
        tk.Label(left_head, text="Create spaces and move files between them.", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"]).pack(anchor=tk.W, pady=(3, 0))

        self.tree_wrap = Card(self.left_card, bg=THEME["surface_2"], border=THEME["border"])
        self.tree_wrap.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
        tree_scroll = ttk.Scrollbar(self.tree_wrap)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree = ttk.Treeview(self.tree_wrap, yscrollcommand=tree_scroll.set, selectmode="browse")
        tree_scroll.config(command=self.tree.yview)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        self.tree.heading("#0", text="Folder Tree")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        self.tree.bind("<Button-3>", self.show_tree_menu)
        self.tree.bind("<Motion>", self.on_tree_drag_motion)
        self.tree.bind("<ButtonRelease-1>", self.on_tree_drop)

        self.tree_menu = tk.Menu(self.root, tearoff=0, bg=THEME["surface_2"], fg=THEME["text"])
        self.tree_menu.add_command(label="New Folder", command=self.create_folder)
        self.tree_menu.add_command(label="Delete Folder", command=self.delete_folder_from_menu)

        content_head = tk.Frame(self.right_card, bg=THEME["surface"])
        content_head.pack(fill=tk.X, padx=18, pady=(16, 10))
        title_wrap = tk.Frame(content_head, bg=THEME["surface"])
        title_wrap.pack(side=tk.LEFT)
        self.folder_title_label = tk.Label(title_wrap, text="Current Folder", font=FONTS["subtitle"], bg=THEME["surface"], fg=THEME["text"])
        self.folder_title_label.pack(anchor=tk.W)
        self.info_label = tk.Label(title_wrap, text="", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted"])
        self.info_label.pack(anchor=tk.W, pady=(4, 0))
        self.metrics_label = tk.Label(content_head, text="", font=FONTS["small"], bg=THEME["surface"], fg=THEME["muted_2"])
        self.metrics_label.pack(side=tk.RIGHT, pady=(4, 0))

        quick = tk.Frame(self.right_card, bg=THEME["surface"])
        quick.pack(fill=tk.X, padx=18, pady=(0, 10))
        quick_buttons = [
            ("Open / Edit", self.view_item, "soft"),
            ("Move", self.move_item, "soft"),
            ("Export", self.export_item, "soft"),
            ("Copy Info", self.copy_selected_path, "ghost"),
            ("Delete", self.delete_item, "danger"),
        ]
        for label, callback, variant in quick_buttons:
            make_button(quick, label, callback, variant=variant, padx=14, pady=9).pack(side=tk.LEFT, padx=4)

        self.list_shell = Card(self.right_card, bg=THEME["surface_2"], border=THEME["border"])
        self.list_shell.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 14))
        list_scroll = ttk.Scrollbar(self.list_shell)
        list_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox = tk.Listbox(
            self.list_shell,
            bg=THEME["surface_2"],
            fg=THEME["text"],
            font=("Arial", 11),
            yscrollcommand=list_scroll.set,
            selectmode=tk.SINGLE,
            relief=tk.FLAT,
            bd=0,
            activestyle="none",
            highlightthickness=0,
            selectbackground=THEME["select"],
            selectforeground=THEME["text"],
        )
        list_scroll.config(command=self.listbox.yview)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.listbox.bind("<Double-1>", lambda _e: self.view_item())
        self.listbox.bind("<Delete>", lambda _e: self.delete_item())
        self.listbox.bind("<Return>", lambda _e: self.view_item())
        self.listbox.bind("<ButtonPress-1>", self.begin_internal_drag)
        self.listbox.bind("<B1-Motion>", self.track_internal_drag)
        self.listbox.bind("<ButtonRelease-1>", self.end_internal_drag)
        self.listbox.bind("<Button-3>", self.show_context_menu)

        self.context_menu = tk.Menu(self.root, tearoff=0, bg=THEME["surface_2"], fg=THEME["text"])
        self.context_menu.add_command(label="Open / Edit", command=self.view_item)
        self.context_menu.add_command(label="Move to Folder...", command=self.move_item)
        self.context_menu.add_command(label="Export", command=self.export_item)
        self.context_menu.add_command(label="Copy Path / Info", command=self.copy_selected_path)
        self.context_menu.add_command(label="Copy for Telegram", command=self.export_to_telegram)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Delete", command=self.delete_item)

        self.status = Card(shell, bg=THEME["surface"], border=THEME["border"])
        self.status.pack(fill=tk.X, pady=(12, 0))
        self.status_label = tk.Label(self.status, text="Ready", bg=THEME["surface"], fg=THEME["muted"], font=FONTS["small"], anchor=tk.W)
        self.status_label.pack(fill=tk.X, padx=18, pady=11)

        if self.dnd_enabled:
            self._setup_external_dnd()

    def _bind_shortcuts(self):
        self.root.bind("<Control-s>", self.save)
        self.root.bind("<Control-f>", self.focus_search)
        self.root.bind("<Escape>", self.clear_search)
        self.root.bind("<Alt-Up>", self.go_up)
        self.root.bind("<Control-Home>", self.go_root)
        self.root.bind("<F5>", self.refresh)

    def _close(self):
        self.root.quit()
        self.root.destroy()

    def _setup_external_dnd(self):
        try:
            self.listbox.drop_target_register(DND_FILES)
            self.listbox.dnd_bind("<<Drop>>", self.drop_files)
            self.tree.drop_target_register(DND_FILES)
            self.tree.dnd_bind("<<Drop>>", self.drop_files)
            self.listbox.drag_source_register(1, DND_FILES)
            self.listbox.dnd_bind("<<DragInitCmd>>", self.drag_init)
            self.listbox.dnd_bind("<<DragEndCmd>>", self.drag_end)
            self.set_status("External drag and drop enabled")
        except Exception as error:
            self.dnd_enabled = False
            self.set_status(f"External drag and drop disabled: {error}")

    def set_status(self, message):
        tone = THEME["muted"]
        text = message.lower()
        if any(word in text for word in ["error", "failed", "warning", "cannot", "missing"]):
            tone = THEME["danger"]
        elif any(word in text for word in ["saved", "added", "created", "updated", "copied", "moved", "refreshed", "opening", "deleted", "enabled"]):
            tone = THEME["success"]
        self.status_label.config(text=message, fg=tone)
        if self.status_reset_job:
            self.root.after_cancel(self.status_reset_job)
        self.status_reset_job = self.root.after(3200, lambda: self.status_label.config(text="Ready", fg=THEME["muted"]))

    def save(self, event=None):
        if self.save_callback:
            self.save_callback(self.data)
        self.set_status("Changes saved")
        return "break" if event is not None else None

    def change_master_password(self):
        if not self.change_password_callback:
            messagebox.showinfo("Not available", "Master password change is not configured in this build.", parent=self.root)
            return
        dialog = ChangeMasterPasswordDialog(self.root)
        if not dialog.result:
            return
        success, message = self.change_password_callback(
            dialog.result["current_password"],
            dialog.result["new_password"],
            self.data,
        )
        if success:
            self.set_status("Master password updated")
            messagebox.showinfo("Password updated", "Master password changed successfully.", parent=self.root)
        else:
            messagebox.showerror("Password change failed", message or "Could not change the master password.", parent=self.root)

    def file_exists_in_folder(self, folder, file_path):
        normalized = os.path.normcase(os.path.abspath(file_path))
        for item in folder.get("files", []):
            existing = item.get("path", "")
            if existing and os.path.normcase(os.path.abspath(existing)) == normalized:
                return True
        return False

    def path_exists(self, path):
        current = self.data
        try:
            for part in path:
                current = current[part]
            return True
        except Exception:
            return False

    def get_folder(self, path):
        current = self.data
        for part in path:
            current = current[part]
        return current

    def get_parent_folder(self, path):
        if len(path) <= 2:
            return None, None
        return self.get_folder(path[:-1]), path[-1]

    def get_tree_path(self, item):
        parts = []
        while item:
            parts.insert(0, self.tree.item(item, "text"))
            item = self.tree.parent(item)
        return ["folders"] + parts

    def get_display_path(self, path=None):
        path = path or self.current_path
        return "/".join(path[2:]) if len(path) > 2 else "root"

    def folder_totals(self, folder):
        folders = 0
        files = len(folder.get("files", []))
        passwords = len(folder.get("passwords", []))
        for key, value in folder.items():
            if key not in {"files", "passwords"} and isinstance(value, dict):
                folders += 1
                nested_folders, nested_files, nested_passwords = self.folder_totals(value)
                folders += nested_folders
                files += nested_files
                passwords += nested_passwords
        return folders, files, passwords

    def select_path(self, path):
        self.current_path = path
        self._select_tree_item_for_path(path)
        self.update_content()

    def focus_search(self, event=None):
        self.search_entry.focus_set()
        self.search_entry.select_range(0, tk.END)
        return "break" if event is not None else None

    def clear_search(self, event=None):
        if self.search_entry.get():
            self.search_entry.delete(0, tk.END)
            self.search_items()
            self.set_status("Search cleared")
        return "break" if event is not None else None

    def go_up(self, event=None):
        if len(self.current_path) > 2:
            self.select_path(self.current_path[:-1])
            self.set_status("Moved up one folder")
        else:
            self.set_status("Already at root")
        return "break" if event is not None else None

    def go_root(self, event=None):
        self.select_path(["folders", "root"])
        self.set_status("Root opened")
        return "break" if event is not None else None

    def populate_tree(self):
        self.tree.delete(*self.tree.get_children())

        def add_folder(parent, path, title):
            node = self.tree.insert(parent, "end", text=title, open=True)
            folder = self.get_folder(path)
            for key, value in folder.items():
                if key not in {"files", "passwords"} and isinstance(value, dict):
                    add_folder(node, path + [key], key)

        add_folder("", ["folders", "root"], "root")

    def _select_tree_item_for_path(self, path):
        current_parent = ""
        target = None
        for part in path[1:]:
            found = None
            for child in self.tree.get_children(current_parent):
                if self.tree.item(child, "text") == part:
                    found = child
                    break
            if found is None:
                return
            target = found
            current_parent = found
        if target:
            self.tree.selection_set(target)
            self.tree.focus(target)
            self.tree.see(target)

    def update_navigation_ui(self):
        folder = self.get_folder(self.current_path)
        display = self.get_display_path()
        folder_name = self.current_path[-1] if self.current_path else "root"
        filtered = len(self.visible_items)
        total = len(folder.get("files", [])) + len(folder.get("passwords", []))
        subfolders = sum(1 for key, value in folder.items() if key not in {"files", "passwords"} and isinstance(value, dict))

        self.path_label.config(text=f"/ {display}")
        self.breadcrumb_label.config(text="Home" if len(self.current_path) <= 2 else "Home  ›  " + "  ›  ".join(self.current_path[2:]))
        self.folder_title_label.config(text=f"{folder_name} Workspace")
        self.metrics_label.config(text=f"{filtered} visible  •  {total} items")
        self.info_label.config(text=f"{subfolders} subfolders  •  {len(folder.get('files', []))} files  •  {len(folder.get('passwords', []))} keys")
        if self.search_term:
            self.filter_badge.config(text=f"Filter: {self.search_term}", bg=THEME["pink_soft"], fg=THEME["pink"])
        else:
            self.filter_badge.config(text="All items", bg=THEME["surface"], fg=THEME["muted"])

    def persist_changes(self, message=None):
        normalize_folder(self.data["folders"]["root"])
        safe_path = self.current_path if self.path_exists(self.current_path) else ["folders", "root"]
        self.populate_tree()
        self.select_path(safe_path)
        if self.save_callback:
            self.save_callback(self.data)
        if message:
            self.set_status(message)

    def format_file_display(self, item):
        kind = infer_file_kind(item.get("path", ""))
        label = FILE_KIND_LABELS[kind]
        return f"{FILE_KIND_ICONS.get(kind, '📄')}  [{label:<6}]  {item.get('name', 'Unnamed file')}"

    def format_password_display(self, item):
        name = item.get("title") or item.get("login") or "Unnamed key"
        return f"{FILE_KIND_ICONS['password']}  [{FILE_KIND_LABELS['password']:<6}]  {name}"

    def update_content(self):
        self.listbox.delete(0, tk.END)
        self.visible_items = []
        folder = self.get_folder(self.current_path)

        for item in folder.get("files", []):
            display = self.format_file_display(item)
            searchable = f"{display} {item.get('path', '')}".lower()
            if not self.search_term or self.search_term in searchable:
                self.visible_items.append(("file", item, display))
                self.listbox.insert(tk.END, display)

        for item in folder.get("passwords", []):
            display = self.format_password_display(item)
            searchable = f"{display} {item.get('login', '')} {item.get('url', '')} {item.get('notes', '')}".lower()
            if not self.search_term or self.search_term in searchable:
                self.visible_items.append(("password", item, display))
                self.listbox.insert(tk.END, display)

        self.update_navigation_ui()

    def search_items(self):
        self.search_term = self.search_entry.get().lower().strip()
        self.update_content()

    def get_selected_item(self):
        selection = self.listbox.curselection()
        if not selection:
            return None
        index = selection[0]
        if index >= len(self.visible_items):
            return None
        return self.visible_items[index]

    def on_tree_select(self, _event=None):
        if self.drag_source_path is not None:
            return
        selection = self.tree.selection()
        if selection:
            path = self.get_tree_path(selection[0])
            if path != self.current_path:
                self.select_path(path)

    def show_tree_menu(self, event):
        target = self.tree.identify_row(event.y)
        if not target:
            return
        self.tree.selection_set(target)
        self.tree_menu_target = self.get_tree_path(target)
        self.tree_menu.post(event.x_root, event.y_root)

    def delete_folder_from_menu(self):
        if self.tree_menu_target:
            self.delete_folder(self.tree_menu_target)

    def show_context_menu(self, event):
        try:
            index = self.listbox.nearest(event.y)
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(index)
            self.context_menu.post(event.x_root, event.y_root)
        except Exception:
            pass

    def copy_selected_path(self):
        selected = self.get_selected_item()
        if not selected:
            return
        item_type, item_data, _ = selected
        if item_type == "file":
            text = item_data.get("path", "")
        else:
            text = (
                f"Title: {item_data.get('title', '')}\n"
                f"Login: {item_data.get('login', '')}\n"
                f"Password: {item_data.get('password', '')}\n"
                f"URL: {item_data.get('url', '')}\n"
                f"Notes: {item_data.get('notes', '')}"
            )
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.set_status("Copied to clipboard")

    def create_folder(self):
        dialog = TextPromptDialog(self.root, "New Folder", "Create a new space in your secure vault.", "Create Folder")
        name = dialog.result
        if not name:
            return
        folder = self.get_folder(self.current_path)
        if name in folder:
            messagebox.showerror("Error", "Folder already exists.", parent=self.root)
            return
        folder[name] = {"files": [], "passwords": []}
        self.persist_changes(f"Folder '{name}' created")

    def add_file(self):
        file_path = filedialog.askopenfilename(parent=self.root)
        if not file_path:
            return
        folder = self.get_folder(self.current_path)
        if self.file_exists_in_folder(folder, file_path):
            self.set_status("This file already exists in the current folder")
            return
        folder["files"].append(ensure_item_id({"name": os.path.basename(file_path), "path": file_path}))
        self.persist_changes(f"File '{os.path.basename(file_path)}' added")

    def add_password(self):
        PasswordEditDialog(self.root, "Add New Key", callback=self.save_new_password)

    def save_new_password(self, password_data):
        if not password_data["title"] and not password_data["login"]:
            messagebox.showwarning("Warning", "Title or login is required.", parent=self.root)
            return False
        folder = self.get_folder(self.current_path)
        folder["passwords"].append(ensure_item_id(password_data))
        self.persist_changes(f"Key '{password_data['title'] or password_data['login']}' saved")
        return True

    def save_password(self, item_id, password_data, folder):
        for index, existing in enumerate(folder["passwords"]):
            if existing.get("id") == item_id:
                updated = dict(existing)
                updated.update(password_data)
                updated["id"] = item_id
                folder["passwords"][index] = updated
                self.persist_changes("Key updated")
                return True
        messagebox.showerror("Error", "Could not save the key. Item not found.", parent=self.root)
        return False

    def delete_item(self):
        selected = self.get_selected_item()
        if not selected:
            messagebox.showwarning("Warning", "Select an item first.", parent=self.root)
            return
        item_type, item_data, display = selected
        if not messagebox.askyesno("Delete item", f"Delete '{display}'?", parent=self.root):
            return
        folder = self.get_folder(self.current_path)
        if item_type == "file":
            folder["files"] = [item for item in folder["files"] if item.get("id") != item_data.get("id")]
        else:
            folder["passwords"] = [item for item in folder["passwords"] if item.get("id") != item_data.get("id")]
        self.persist_changes("Deleted")

    def delete_folder(self, path):
        if len(path) <= 2:
            messagebox.showwarning("Warning", "Root folder cannot be deleted.", parent=self.root)
            return
        folder = self.get_folder(path)
        subfolders, files, passwords = self.folder_totals(folder)
        name = path[-1]
        ok = messagebox.askyesno(
            "Delete folder",
            f"Delete folder '{name}' with all contents?\n\n{subfolders} subfolders\n{files} files\n{passwords} keys",
            parent=self.root,
        )
        if not ok:
            return
        parent, folder_name = self.get_parent_folder(path)
        if parent and folder_name in parent:
            del parent[folder_name]
            self.current_path = ["folders", "root"]
            self.persist_changes(f"Folder '{folder_name}' deleted")

    def delete_current_folder(self):
        self.delete_folder(self.current_path)

    def view_item(self):
        selected = self.get_selected_item()
        if not selected:
            return
        item_type, item_data, _ = selected
        if item_type == "file":
            try:
                os.startfile(item_data["path"])
                self.set_status(f"Opening '{item_data['name']}'...")
            except Exception as error:
                messagebox.showerror("Error", f"Cannot open: {error}", parent=self.root)
            return
        folder = self.get_folder(self.current_path)
        name = item_data.get("title") or item_data.get("login") or "Unnamed key"
        PasswordEditDialog(self.root, f"View / Edit: {name}", dict(item_data), lambda new_data: self.save_password(item_data["id"], new_data, folder))

    def export_item(self):
        selected = self.get_selected_item()
        if not selected:
            messagebox.showwarning("Warning", "Select an item first.", parent=self.root)
            return
        item_type, item_data, _ = selected
        if item_type == "file":
            destination = filedialog.askdirectory(title="Export to...", parent=self.root)
            if not destination:
                return
            try:
                shutil.copy(item_data["path"], destination)
                self.set_status("File exported")
            except Exception as error:
                messagebox.showerror("Error", f"Export failed: {error}", parent=self.root)
            return

        destination = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt"), ("All", "*.*")],
            parent=self.root,
        )
        if not destination:
            return
        try:
            with open(destination, "w", encoding="utf-8") as file:
                file.write(f"Title: {item_data.get('title', '')}\n")
                file.write(f"Login: {item_data.get('login', '')}\n")
                file.write(f"Password: {item_data.get('password', '')}\n")
                file.write(f"URL: {item_data.get('url', '')}\n")
                file.write(f"Notes: {item_data.get('notes', '')}\n")
                file.write(f"Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            self.set_status("Key exported")
        except Exception as error:
            messagebox.showerror("Error", f"Export failed: {error}", parent=self.root)

    def export_to_telegram(self):
        selected = self.get_selected_item()
        if not selected:
            messagebox.showwarning("Warning", "Select an item first.", parent=self.root)
            return
        self.copy_selected_path()
        self.set_status("Copied for Telegram")

    def select_folder_dialog(self, title):
        dialog = BaseDialog(self.root, title, "Choose where the item should be moved.", "390x500")
        selected_path = None

        frame = Card(dialog.shell, bg=THEME["surface_2"], border=THEME["border"])
        frame.pack(fill=tk.BOTH, expand=True, padx=16)
        scroll = ttk.Scrollbar(frame)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        tree = ttk.Treeview(frame, yscrollcommand=scroll.set, height=16)
        scroll.config(command=tree.yview)
        tree.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        tree.heading("#0", text="Folders")

        def populate(parent, path):
            folder = self.get_folder(path)
            for key, value in folder.items():
                if key not in {"files", "passwords"} and isinstance(value, dict):
                    node = tree.insert(parent, tk.END, text=key)
                    populate(node, path + [key])

        root_node = tree.insert("", tk.END, text="root", open=True)
        populate(root_node, ["folders", "root"])

        def confirm():
            nonlocal selected_path
            selection = tree.selection()
            if selection:
                node = selection[0]
                parts = []
                while node:
                    parts.insert(0, tree.item(node, "text"))
                    node = tree.parent(node)
                selected_path = ["folders"] + parts
            dialog.destroy()

        footer = tk.Frame(dialog.shell, bg=THEME["surface"])
        footer.pack(fill=tk.X, padx=16, pady=(14, 18))
        make_button(footer, "Move Here", confirm, variant="primary", padx=18, pady=10).pack(side=tk.LEFT)
        make_button(footer, "Cancel", dialog.destroy, variant="soft", padx=18, pady=10).pack(side=tk.LEFT, padx=8)
        dialog.wait_window()
        return selected_path

    def move_item_between_folders(self, item_type, item_data, source_path, destination_path):
        if source_path == destination_path:
            return False, "Item is already in this folder"
        source_folder = self.get_folder(source_path)
        destination_folder = self.get_folder(destination_path)
        key = "files" if item_type == "file" else "passwords"

        if item_type == "file" and self.file_exists_in_folder(destination_folder, item_data["path"]):
            return False, "This file already exists in the destination folder"
        if item_type == "password" and any(existing.get("id") == item_data.get("id") for existing in destination_folder["passwords"]):
            return False, "This key already exists in the destination folder"

        source_folder[key] = [item for item in source_folder[key] if item.get("id") != item_data.get("id")]
        destination_folder[key].append(item_data)
        return True, None

    def move_item(self):
        selected = self.get_selected_item()
        if not selected:
            messagebox.showwarning("Warning", "Select an item to move.", parent=self.root)
            return
        item_type, item_data, _ = selected
        destination_path = self.select_folder_dialog("Select destination folder")
        if not destination_path:
            return
        moved, reason = self.move_item_between_folders(item_type, item_data, self.current_path, destination_path)
        if moved:
            self.persist_changes(f"Item moved to {destination_path[-1]}")
        elif reason:
            self.set_status(reason)

    def begin_internal_drag(self, event):
        index = self.listbox.nearest(event.y)
        if index < 0 or index >= self.listbox.size():
            return
        self.listbox.selection_clear(0, tk.END)
        self.listbox.selection_set(index)
        self.drag_start_index = index
        self.dragged_item = self.get_selected_item()
        self.drag_source_path = list(self.current_path)

    def track_internal_drag(self, _event):
        if self.drag_start_index is None:
            return
        if self.dragged_item:
            self.tree.configure(cursor="hand2")
            self.set_status("Drop the item on a folder in the left tree")

    def end_internal_drag(self, _event):
        self.drag_start_index = None
        self.drag_source_path = None
        self.dragged_item = None
        self.tree.configure(cursor="")

    def on_tree_drag_motion(self, event):
        if self.dragged_item is None:
            return
        target = self.tree.identify_row(event.y)
        if target:
            self.tree.selection_set(target)

    def on_tree_drop(self, event):
        if self.dragged_item is None:
            return
        target = self._tree_row_from_event(event)
        self.tree.configure(cursor="")
        self.drag_start_index = None
        source_path = list(self.drag_source_path or self.current_path)
        if not target:
            self.dragged_item = None
            self.drag_source_path = None
            return
        item_type, item_data, _ = self.dragged_item
        destination_path = self.get_tree_path(target)
        self.dragged_item = None
        self.drag_source_path = None
        moved, reason = self.move_item_between_folders(item_type, item_data, source_path, destination_path)
        if moved:
            path_text = "/".join(destination_path[2:]) if len(destination_path) > 2 else "root"
            self.persist_changes(f"Moved to /{path_text}")
        elif reason:
            self.set_status(reason)

    def drag_init(self, _event):
        selected = self.get_selected_item()
        if not selected:
            return None
        item_type, item_data, _ = selected
        if item_type == "file":
            path = item_data.get("path")
            if not path or not os.path.isfile(path):
                return None
            return (COPY if COPY is not None else "copy", DND_FILES, "{" + path + "}")

        display_name = item_data.get("title") or item_data.get("login") or "key"
        safe_name = "".join(char if char.isalnum() or char in {" ", "_", "-"} else "_" for char in display_name).strip() or "key"
        temp_path = os.path.join(tempfile.gettempdir(), f"{safe_name}.txt")
        with open(temp_path, "w", encoding="utf-8") as file:
            file.write(f"Title: {item_data.get('title', '')}\n")
            file.write(f"Login: {item_data.get('login', '')}\n")
            file.write(f"Password: {item_data.get('password', '')}\n")
            file.write(f"URL: {item_data.get('url', '')}\n")
            file.write(f"Notes: {item_data.get('notes', '')}\n")
        return (COPY if COPY is not None else "copy", DND_FILES, "{" + temp_path + "}")

    def drag_end(self, _event):
        self.set_status("Drag completed")
        return None

    def _tree_row_from_event(self, event):
        y = getattr(event, "y", None)
        if y is None:
            try:
                y = self.tree.winfo_pointery() - self.tree.winfo_rooty()
            except Exception:
                y = None
        if y is None:
            selection = self.tree.selection()
            return selection[0] if selection else None
        return self.tree.identify_row(y)

    def _event_points_to_tree(self, event):
        try:
            widget_name = str(event.widget)
        except Exception:
            return False
        return str(self.tree) in widget_name

    def drop_files(self, event):
        target_path = self.current_path
        if self._event_points_to_tree(event):
            target = self._tree_row_from_event(event)
            if target:
                target_path = self.get_tree_path(target)
        folder = self.get_folder(target_path)
        added_count = 0
        skipped_count = 0
        for file_path in self.root.tk.splitlist(event.data):
            file_path = file_path.replace("{", "").replace("}", "")
            if os.path.isfile(file_path):
                if self.file_exists_in_folder(folder, file_path):
                    skipped_count += 1
                    continue
                folder["files"].append(ensure_item_id({"name": os.path.basename(file_path), "path": file_path}))
                added_count += 1
        if added_count:
            message = f"{added_count} file(s) added"
            if skipped_count:
                message += f", {skipped_count} duplicate(s) skipped"
            self.persist_changes(message)
        elif skipped_count:
            self.set_status("All dropped files already exist in this folder")
        return COPY if COPY is not None else None

    def refresh(self, event=None):
        self.populate_tree()
        self.select_path(self.current_path if self.path_exists(self.current_path) else ["folders", "root"])
        self.set_status("Refreshed")
        return "break" if event is not None else None

    def get_data(self):
        return self.data


def run_gui(data, save_callback=None, change_password_callback=None):
    root = create_app_root()
    app = SecureStorageApp(root, data, save_callback=save_callback, change_password_callback=change_password_callback)
    root.mainloop()
    return app.get_data()
