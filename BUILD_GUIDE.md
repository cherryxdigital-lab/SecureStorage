# Portable Build Instructions

## Quick Start

### Method 1: Automatic Build (Recommended)

1. **Install Python dependencies** (on the development PC):
   ```bash
   python -m pip install pyinstaller cryptography tkinterdnd2
   ```

2. **Run the build script**:
   ```bash
   build_exe.bat
   ```

3. **Wait for completion** - the executable will be in `dist/` folder

### Method 2: Manual Build

```bash
pyinstaller --onefile --windowed --name="Secure Storage Pro" ^
    --add-data "config.json:." ^
    --add-data "data.enc:." ^
    main.py
```

## USB Drive Setup

### Option 1: Auto-Launch (Windows Only)

1. Copy the entire `SecureStorage` folder to USB drive (including `dist` folder)
2. Copy `autorun.inf` to root of USB drive
3. When USB is inserted, program starts automatically

**Note:** Auto-run may be disabled on some systems for security reasons.

### Option 2: Manual Launch

1. Copy `dist/Secure Storage Pro.exe` to USB drive
2. Double-click the .exe to run

## Distribution Files

The following files should be on the USB drive:

```
USB:/
├── Secure Storage Pro.exe      (main executable)
├── config.json                 (configuration)
├── data.enc                    (encrypted data)
├── autorun.inf                 (optional, for auto-launch)
├── README.md                   (documentation)
└── start.bat                   (optional launcher script)
```

## Important Notes

- **No Python required** - the executable includes everything needed
- **Standalone** - works on Windows 7 and newer
- **Portable** - can run from USB or any directory
- **Data files** - `config.json` and `data.enc` travel with the executable

## Troubleshooting

### "Python not found" error
- Python is NOT needed after building the .exe
- Only required on the dev PC to build

### Antivirus warnings
- PyInstaller executables sometimes trigger antivirus
- This is normal for packaged executables
- Add to allowed list if needed

### Data.enc not found
- Ensure `data.enc` is in the same folder as `.exe`
- Place both files in USB root or use `start.bat`

## File Structure for USB Drive

```
USB_ROOT/
├── Secure Storage Pro.exe
├── config.json
├── data.enc
├── autorun.inf
└── start.bat
```

Simply insert the USB drive and click the .exe (or it launches auto-matically on some systems).
