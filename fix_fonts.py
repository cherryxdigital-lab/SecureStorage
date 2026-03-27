#!/usr/bin/env python3
"""Replace all Segoe UI with Arial"""
import os

file_path = 'd:\\SecureStorage\\gui.py'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all Segoe UI with Arial
content = content.replace('("Segoe UI"', '("Arial"')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('✓ All fonts updated to Arial')
