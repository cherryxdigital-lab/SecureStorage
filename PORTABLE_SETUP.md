# Secure Storage Pro - Portable USB Edition

## Overview

Your Secure Storage Pro application is now ready to be built as a **standalone executable** that works on **any Windows PC without Python installed**.

## Quick Setup (3 steps)

### Step 1: Install Python on Development PC (One-time only)

If Python is not already installed:
- Download from [python.org](https://www.python.org)
- Install Python 3.8 or newer
- ✅ Make sure "Add Python to PATH" is checked during installation

### Step 2: Run Build Script

Open PowerShell/CMD in the project folder and run:

```bash
python prepare_usb.bat
```

Or use the Python version:
```bash
python build_portable.py
```

**Build time:** 1-2 minutes (first time may be slower)

### Step 3: Copy to USB Drive

The `USB_Build/` folder will contain all files needed:
- ✅ `Secure Storage Pro.exe` (the application)
- ✅ `config.json` (settings)
- ✅ `data.enc` (encrypted data)
- ✅ `autorun.inf` (optional auto-launch)
- ✅ Other support files

## Methods to Use

### Method A: Auto-Launch from USB (Recommended for non-technical users)

1. Format USB drive with autorun enabled
2. Copy all files from `USB_Build/` to **USB root**
3. Insert USB drive into target PC
4. Program launches automatically

**Benefits:** Single click, no technical knowledge needed

### Method B: Manual Launch

1. Copy `Secure Storage Pro.exe` to USB drive
2. Insert USB drive into target PC
3. Double-click `Secure Storage Pro.exe`
4. Program runs immediately

**Benefits:** Works everywhere, very reliable

## File Structure for USB Drive

```
USB:/
├── Secure Storage Pro.exe       ← Main program
├── config.json                  ← Settings (copy from project)
├── data.enc                     ← Encrypted password data
├── autorun.inf                  ← Auto-launch config
├── start.bat                    ← Launcher script
└── README.md                    ← User documentation
```

## Advanced: Custom Build

### Using command line directly

```bash
# Install dependencies
python -m pip install pyinstaller cryptography tkinterdnd2

# Build single executable
pyinstaller --onefile --windowed --name="Secure Storage Pro" ^
    --add-data "config.json;." ^
    --add-data "data.enc;." ^
    main.py
```

### With custom icon

If you have an icon file (`icon.ico`):
```bash
pyinstaller --onefile --windowed --icon=icon.ico ^
    --name="Secure Storage Pro" ^
    --add-data "config.json;." ^
    main.py
```

## Troubleshooting

### Problem: "Python not found" error
**Solution:** You only need Python on the development PC. After building the .exe, Python is not required on target PCs.

### Problem: Antivirus blocks the executable
**Solution:**
- This is normal for packaged executables created with PyInstaller
- Add the .exe to your antivirus whitelist
- Some antivirus programs flag it as suspicious initially
- Safe to proceed

### Problem: Auto-launch not working
**Solution:**
- Auto-run may be disabled for security on target PC
- Fall back to Method B (manual double-click of .exe)
- It works fine without autorun

### Problem: "config.json not found"
**Solution:**
- Ensure `config.json` is in the same folder as the .exe
- Copy it from your project folder to USB

### Problem: "Can't find data.enc"
**Solution:**
- If no previous data exists, it will create it automatically
- If you need to migrate data, copy `data.enc` to USB folder

## Testing Before Distribution

1. **Test on your PC first:**
   ```bash
   dist\Secure Storage Pro.exe
   ```

2. **Test from USB:**
   - Copy USB_Distribution contents to USB drive
   - Boot another PC
   - Run from USB

3. **Test on different Windows versions:**
   - Works on Windows 7, 8, 10, 11
   - 32-bit and 64-bit systems

## Security Notes

✅ **What's included:**
- All cryptographic libraries compiled in
- No external dependencies needed
- `data.enc` can only be read with correct master password

🔒 **Data protection:**
- Master password required to launch
- Passwords stored encrypted
- No plaintext files created

## Size Information

- **Executable size:** ~100-150 MB (includes Python runtime)
- **With data:** ~150-200 MB
- **Fits on:** Any modern USB drive (8 GB+)

## Advanced Users: Distribution Options

### Option 1: Simple USB Drive
- Copy files, distribute USB drive
- Works immediately

### Option 2: Cloud/Email
- Upload USB_Build folder to cloud
- Recipients download and extract
- Run the .exe
- Works even on restricted networks

### Option 3: Installation Package
- Use NSIS or Inno Setup
- Create Windows installer
- More professional distribution

## Frequently Asked Questions

**Q: Does the target PC need Python?**
A: No! The .exe includes everything.

**Q: Can I run it on Mac/Linux?**
A: Not directly. You'd need to recompile for those systems using PyInstaller on those operating systems.

**Q: Is my data safe on USB?**
A: Yes. Your encrypted data (`data.enc`) requires the master password to access.

**Q: Can I update the program later?**
A: Yes. Rebuild the .exe and distribute the new version.

**Q: How often should I rebuild?**
A: When you make code changes or need to update bundled data.

## Need Help?

1. Check this guide first
2. Review error messages - they're usually clear
3. Check PyInstaller documentation: [pyinstaller.org](https://www.pyinstaller.org)

---

**Created:** Secure Storage Pro Build System
**Compatible:** Windows 7/8/10/11
**Python Version:** 3.8+
