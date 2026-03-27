# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path


ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
DATAS = []

for file_name in ("config.json", "config.example.json", "data.enc", "cherryx.png"):
    file_path = ROOT / file_name
    if file_path.exists():
        DATAS.append((str(file_path), "."))


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=DATAS,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Secure Storage Pro',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['cherryx.ico'],
)
