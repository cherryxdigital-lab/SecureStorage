# Secure Storage Pro

Secure Storage Pro is a local encrypted storage app for Windows. It lets you keep files and passwords inside one protected workspace with a desktop interface, folder tree, search, export, and optional drag-and-drop support.

The project is written in Python with `tkinter` for the UI and `cryptography` for AES-based encryption.

## Features

- Master password authentication
- Encrypted local storage in `data.enc`
- Folder tree for organizing files and credentials
- Password cards with login, URL, notes, and export
- File import, open, move, and export
- Optional external drag-and-drop with `tkinterdnd2`
- Build to a standalone Windows `.exe` with PyInstaller

## Quick Start

### 1. Clone or open the project

```powershell
git clone https://github.com/cherryxdigital-lab/SecureStorage.git
cd SecureStorage
```

If you already have the project locally, just open the project folder in terminal.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt:

```bat
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Run the app

```powershell
python main.py
```

Or просто:

```bat
run.bat
```

## First Launch

- If `config.json` is missing, the app automatically falls back to `config.example.json`.
- The example config uses the default password: `test`
- `data.enc` is created locally when you start saving your own data.
- After the first launch, it is strongly recommended to change the master password.

Important: the real local `config.json` and `data.enc` are ignored by Git, so your personal encrypted data does not accidentally go to GitHub.

## Dependencies

### Runtime

- `cryptography`
- `tkinterdnd2` for external drag-and-drop support

### Build

- `pyinstaller`
- `Pillow`

Install build dependencies with:

```powershell
pip install -r requirements-build.txt
```

## Build `.exe`

### Recommended way

```powershell
build_exe.bat
```

What it does:

1. installs build dependencies
2. runs PyInstaller
3. creates `dist\Secure Storage Pro.exe`

### Alternative way

```powershell
python build_portable.py
```

This also prepares the `USB_Distribution` folder for copying to a flash drive.

## Project Structure

```text
SecureStorage/
|-- main.py
|-- gui.py
|-- crypto.py
|-- run.bat
|-- build_exe.bat
|-- build_portable.py
|-- requirements.txt
|-- requirements-build.txt
|-- config.example.json
|-- README.md
|-- cherryx.png
|-- cherryx.ico
`-- Secure Storage Pro.spec
```

## GitHub Upload

Run these commands inside the project folder:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/cherryxdigital-lab/SecureStorage.git
git push -u origin main
```

### What each command means

- `git init` creates a local Git repository in the current folder
- `git add .` stages project files for the first commit
- `git commit -m "Initial commit"` saves the staged files into Git history
- `git branch -M main` renames the default branch to `main`
- `git remote add origin ...` links your local repository to GitHub
- `git push -u origin main` uploads the code to GitHub and sets `origin/main` as the default upstream branch

After that, future updates are usually just:

```powershell
git add .
git commit -m "Describe your changes"
git push
```

## What Will Not Be Uploaded

The repository is configured to ignore:

- `.venv/`
- `__pycache__/`
- `dist/`
- `build/`
- `USB_Distribution/`
- local `config.json`
- local `data.enc`
- logs and temporary files

That means GitHub gets the source code and docs, but not your private encrypted storage files.

## Troubleshooting

### `tkinterdnd2` is missing

The application still runs, but external drag-and-drop may be unavailable.

Install it with:

```powershell
pip install tkinterdnd2
```

### `python` is not recognized

Install Python 3.11+ and make sure it is available in `PATH`.

### Build errors

Make sure you installed the build requirements first:

```powershell
pip install -r requirements-build.txt
```

## Security Note

This project stores data locally and encrypts the storage file. Even so, do not publish your real `config.json`, `data.enc`, or personal exported text files.
