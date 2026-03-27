#!/usr/bin/env python3
"""Test password verification"""
import json
from pathlib import Path

from crypto import derive_key

# Load config
config_path = Path("config.example.json")
if not config_path.exists():
    config_path = Path("config.json")

with config_path.open("r", encoding="utf-8") as file:
    config = json.load(file)

print(f"Salt: {config['salt']}")
print(f"Expected hash: {config['password_hash']}")

# Test password
test_password = "test"
key = derive_key(test_password, bytes.fromhex(config['salt']))
generated_hash = key.hex()

print(f"Generated hash: {generated_hash}")
print(f"Match: {generated_hash == config['password_hash']}")
