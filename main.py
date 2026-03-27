import json
import os
import sys
from tkinter import messagebox

from crypto import (
    decrypt_data,
    derive_key,
    encrypt_data,
    get_app_dir,
    get_readable_path,
    get_storage_path,
    load_config,
    save_config,
)
from gui import AuthenticationWindow, run_gui


def check_drive():
    current_path = os.getcwd()
    print(f"Running from: {current_path}")
    print(f"App directory: {get_app_dir()}")


def authenticate():
    print("Authenticating...")
    config = load_config()

    attempts = 0
    while attempts < config["max_attempts"]:
        print("Opening custom password window...")
        auth_window = AuthenticationWindow("Secure Storage Pro", "Enter your master password")
        auth_window.mainloop()
        password = auth_window.result
        print("Custom password window closed, checking result...")

        if password is None:
            print("Authentication cancelled")
            sys.exit(0)

        if not password:
            print("Empty password, retrying...")
            continue

        print(f"Password entered: {len(password)} chars")
        key = derive_key(password, bytes.fromhex(config["salt"]))
        if key.hex() == config["password_hash"]:
            print("Auth successful")
            return key

        attempts += 1
        remaining = config["max_attempts"] - attempts
        print(f"Wrong password. Attempts remaining: {remaining}")
        if remaining > 0:
            messagebox.showerror(
                "Authentication Failed",
                f"Wrong password!\n\nAttempts remaining: {remaining}",
            )
        else:
            messagebox.showerror("Authentication Failed", "Max attempts exceeded!")

    print("Max attempts exceeded")
    sys.exit(1)


def load_data(key):
    data_file = get_readable_path("data.enc")
    if data_file.exists():
        with data_file.open("rb") as file:
            encrypted = file.read()
        decrypted = decrypt_data(encrypted, key)
        data = json.loads(decrypted.decode())
        if "folders" not in data:
            data = {"folders": {"root": {"files": data.get("files", []), "passwords": data.get("passwords", [])}}}
        return data
    return {"folders": {"root": {"files": [], "passwords": []}}}


def save_data(data, key):
    encrypted = encrypt_data(json.dumps(data).encode(), key)
    with get_storage_path("data.enc").open("wb") as file:
        file.write(encrypted)


def change_master_password(current_password, new_password, data, session):
    config = load_config()
    current_key = derive_key(current_password, bytes.fromhex(config["salt"]))
    if current_key.hex() != config["password_hash"]:
        return False, "Current master password is incorrect."
    if current_password == new_password:
        return False, "New password must be different from the current one."

    new_salt = os.urandom(16)
    new_key = derive_key(new_password, new_salt)
    encrypted = encrypt_data(json.dumps(data).encode(), new_key)

    data_path = get_storage_path("data.enc")
    readable_data_path = get_readable_path("data.enc")
    old_data = None
    if readable_data_path.exists():
        with readable_data_path.open("rb") as file:
            old_data = file.read()
    old_config = dict(config)

    try:
        with data_path.open("wb") as file:
            file.write(encrypted)
        config["salt"] = new_salt.hex()
        config["password_hash"] = new_key.hex()
        save_config(config)
        session["key"] = new_key
        return True, None
    except Exception as error:
        if old_data is not None:
            with data_path.open("wb") as file:
                file.write(old_data)
        save_config(old_config)
        return False, f"Could not update the master password: {error}"


def console_interface(data, key):
    current_path = ["folders", "root"]
    while True:
        print(f"\nCurrent path: {'/'.join(current_path[2:])}")
        folder = get_folder(data, current_path)
        print("Subfolders:")
        for folder_key in folder:
            if folder_key not in ["files", "passwords"] and isinstance(folder[folder_key], dict):
                print(f"  - {folder_key}")
        print("Files:")
        for file_item in folder.get("files", []):
            print(f"  - {file_item['name']}")
        print("Passwords:")
        for password_item in folder.get("passwords", []):
            print(f"  - {password_item.get('login', '')}")

        cmd = input("\nCommand (cd <folder>, addf <file>, addp <login> <pass>, del <item>, view <item>, export <item>, save, exit): ").strip()
        if cmd == "exit":
            save_data(data, key)
            break
        if cmd == "save":
            save_data(data, key)
            print("Saved")
            continue

        if cmd.startswith("cd "):
            sub = cmd[3:]
            if sub == "..":
                if len(current_path) > 2:
                    current_path.pop()
            elif sub in folder and isinstance(folder[sub], dict):
                current_path.append(sub)
            else:
                print("Folder not found")
            continue

        if cmd.startswith("addf "):
            path = cmd[5:]
            if os.path.exists(path):
                folder["files"].append({"name": os.path.basename(path), "path": path})
                print("File added")
            else:
                print("File not found")
            continue

        if cmd.startswith("addp "):
            parts = cmd[5:].split(" ", 1)
            if len(parts) == 2:
                login, password = parts
                folder["passwords"].append({"login": login, "password": password})
                print("Password added")
            else:
                print("Usage: addp <login> <password>")
            continue

        if cmd.startswith("del "):
            item = cmd[4:]
            if item.startswith("File: "):
                name = item[6:]
                folder["files"] = [file_item for file_item in folder["files"] if file_item["name"] != name]
            elif item.startswith("Password: "):
                login = item[10:]
                folder["passwords"] = [password_item for password_item in folder["passwords"] if password_item.get("login") != login]
            print("Deleted")
            continue

        if cmd.startswith("view "):
            item = cmd[5:]
            if item.startswith("File: "):
                name = item[6:]
                for file_item in folder["files"]:
                    if file_item["name"] == name:
                        os.startfile(file_item["path"])
                        break
            elif item.startswith("Password: "):
                login = item[10:]
                for password_item in folder["passwords"]:
                    if password_item.get("login") == login:
                        print(f"Password: {password_item.get('password', '')}")
                        break
            continue

        if cmd.startswith("export "):
            item = cmd[7:]
            dest = input("Destination path: ")
            if item.startswith("File: "):
                name = item[6:]
                for file_item in folder["files"]:
                    if file_item["name"] == name:
                        import shutil
                        shutil.copy(file_item["path"], dest)
                        print("Exported")
                        break
            elif item.startswith("Password: "):
                login = item[10:]
                for password_item in folder["passwords"]:
                    if password_item.get("login") == login:
                        with open(dest, "w", encoding="utf-8") as file:
                            file.write(f"Login: {password_item.get('login', '')}\nPassword: {password_item.get('password', '')}")
                        print("Exported")
                        break
            continue

        print("Unknown command")


def get_folder(data, path):
    current = data
    try:
        for part in path:
            current = current[part]
        return current
    except KeyError:
        return data["folders"]["root"]


def main():
    print("Starting Secure Storage...")
    check_drive()
    print("Drive check passed")
    key = authenticate()
    print("Authentication passed")
    data = load_data(key)
    print("Data loaded")
    session = {"key": key}

    if "--console" in sys.argv:
        print("Using console interface")
        console_interface(data, key)
        return

    print("Trying GUI interface...")
    try:
        updated_data = run_gui(
            data,
            save_callback=lambda current_data: save_data(current_data, session["key"]),
            change_password_callback=lambda current_password, new_password, current_data: change_master_password(
                current_password,
                new_password,
                current_data,
                session,
            ),
        )
        print("GUI interface closed, saving data...")
        save_data(updated_data, session["key"])
        print("Data saved")
    except Exception as error:
        print(f"GUI interface failed: {error}, switching to console")
        console_interface(data, key)


if __name__ == "__main__":
    main()
