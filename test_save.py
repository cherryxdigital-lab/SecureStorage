#!/usr/bin/env python3
"""Test data saving functionality"""
import json
import os
from crypto import derive_key, encrypt_data, decrypt_data

def test_data_save():
    # Test data
    test_data = {
        "folders": {
            "root": {
                "files": [
                    {"name": "test.txt", "path": "/path/to/test.txt"}
                ],
                "passwords": [
                    {
                        "title": "Google Account",
                        "login": "user@gmail.com",
                        "password": "password123",
                        "url": "https://google.com",
                        "notes": "My main account"
                    }
                ]
            }
        }
    }

    # Test encryption/decryption
    password = "test"
    key = derive_key(password, bytes.fromhex("40920e008ea777221fe39f4c2fe75fdf"))

    # Encrypt
    data_str = json.dumps(test_data)
    encrypted = encrypt_data(data_str.encode('utf-8'), key)
    print(f"Encrypted data length: {len(encrypted)}")

    # Decrypt
    decrypted_bytes = decrypt_data(encrypted, key)
    decrypted_str = decrypted_bytes.decode('utf-8')
    restored_data = json.loads(decrypted_str)

    print("Original data:", test_data)
    print("Restored data:", restored_data)
    print("Data matches:", test_data == restored_data)

if __name__ == "__main__":
    test_data_save()