import json
import os
import sys
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

DEFAULT_CONFIG = {
    "salt": "40920e008ea777221fe39f4c2fe75fdf",
    "password_hash": "f1785425728f9eecfcd0f3d1c9f9078ac063213ec536caf6f90be2d587bd3504",
    "max_attempts": 3,
}


def get_app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def get_bundled_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return get_app_dir()


def get_storage_path(filename: str) -> Path:
    return get_app_dir() / filename


def get_readable_path(filename: str) -> Path:
    storage_path = get_storage_path(filename)
    if storage_path.exists():
        return storage_path

    bundled_path = get_bundled_dir() / filename
    if bundled_path.exists():
        return bundled_path

    return storage_path


def get_readable_config_path() -> Path | None:
    for filename in ("config.json", "config.example.json"):
        storage_path = get_storage_path(filename)
        if storage_path.exists():
            return storage_path

        bundled_path = get_bundled_dir() / filename
        if bundled_path.exists():
            return bundled_path

    return None


def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

def encrypt_data(data: bytes, key: bytes) -> bytes:
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    padded_data = data + b'\0' * (16 - len(data) % 16)  # Simple padding
    encrypted = encryptor.update(padded_data) + encryptor.finalize()
    return iv + encrypted

def decrypt_data(encrypted_data: bytes, key: bytes) -> bytes:
    iv = encrypted_data[:16]
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    decrypted = decryptor.update(encrypted_data[16:]) + decryptor.finalize()
    return decrypted.rstrip(b'\0')

def load_config():
    config_path = get_readable_config_path()
    if config_path is None:
        return dict(DEFAULT_CONFIG)
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_config(config):
    with get_storage_path("config.json").open("w", encoding="utf-8") as f:
        json.dump(config, f)
