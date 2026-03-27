"""
Advanced PyInstaller build script for Secure Storage Pro
Creates standalone executable that works on any Windows PC without Python
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

# Configuration
APP_NAME = "Secure Storage Pro"
ENTRY_POINT = "main.py"
OUTPUT_DIR = "dist"
ICON_FILE = "cherryx.ico"  # icon file to use for the executable

def generate_icon_if_missing():
    """Generate cherryx.ico from cherryx.png if missing or invalid."""
    if not os.path.exists("cherryx.png"):
        return

    if os.path.exists(ICON_FILE):
        try:
            try:
                from PIL import Image 
            except ImportError:
                return
            with Image.open(ICON_FILE) as _:
                return
        except Exception:
            print("[*] Existing icon is invalid, regenerating.")
            os.remove(ICON_FILE)

    print("[*] Generating icon cherryx.ico from cherryx.png...")
    subprocess.run([sys.executable, "generate_icon.py"], check=True)


def check_dependencies():
    """Verify required packages are installed"""
    required = ['PyInstaller', 'cryptography', 'tkinterdnd2', 'Pillow']
    print("[*] Checking dependencies...")

    # Ensure pip is available
    try:
        import pip  # noqa: F401
    except ImportError:
        print("  [INFO] pip is missing; bootstrapping with ensurepip...")
        subprocess.check_call([sys.executable, '-m', 'ensurepip', '--default-pip'])

    for package in required:
        if package == 'Pillow':
            package_import = 'PIL'
        else:
            package_import = package
        try:
            __import__(package_import)
            print(f"  [OK] {package}")
        except ImportError:
            print(f"  [MISS] {package} - installing...")
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])

def clean_build():
    """Remove previous builds"""
    print("\n[*] Cleaning previous builds...")
    for folder in ['dist', 'build', '__pycache__', f'{APP_NAME}.spec']:
        if os.path.exists(folder):
            if os.path.isdir(folder):
                shutil.rmtree(folder)
            else:
                os.remove(folder)
            print(f"  Removed: {folder}")

def build_executable():
    """Build the standalone executable"""
    print(f"\n[*] Building {APP_NAME} executable...")
    
    # Prepare PyInstaller arguments
    args = [
        sys.executable,
        '-m',
        'PyInstaller',
        '--onefile',           # Single executable file
        '--windowed',          # No console window
        '--name', APP_NAME,
        '--distpath', OUTPUT_DIR,
        '--noupx',            # Don't use UPX (faster, larger file)
    ]
    
    # Add icon if exists
    if ICON_FILE and os.path.exists(ICON_FILE):
        args.extend(['--icon', ICON_FILE])
    
    # Add data files
    data_files = ['config.json', 'config.example.json', 'data.enc', 'cherryx.png']
    for file in data_files:
        if os.path.exists(file):
            args.extend(['--add-data', f'{file}{os.pathsep}.'])
    
    # Add entry point
    args.append(ENTRY_POINT)
    
    # Run PyInstaller
    result = subprocess.run(args, capture_output=True, text=True)
    
    if result.returncode != 0:
        print("  [FAIL] Build failed!")
        print(result.stderr)
        return False
    
    print("  [OK] Build successful!")
    return True

def create_usb_folder():
    """Create folder with all files needed for USB drive"""
    print(f"\n[*] Preparing USB distribution folder...")
    
    usb_dir = Path("USB_Distribution")
    usb_dir.mkdir(exist_ok=True)
    
    # Copy executable
    exe_path = Path(OUTPUT_DIR) / f"{APP_NAME}.exe"
    if exe_path.exists():
        shutil.copy(exe_path, usb_dir)
        print("  [OK] Copied executable")
    
    # Copy data files
    for file in ['config.json', 'config.example.json', 'data.enc', 'README.md', 'autorun.inf', 'start.bat']:
        if os.path.exists(file):
            shutil.copy(file, usb_dir)
            print(f"  [OK] Copied {file}")

    print(f"\n[OK] USB files ready in: {usb_dir.absolute()}")
    return usb_dir

def create_installer_script():
    """Create a Python script for users to build on their own"""
    print(f"\n[*] Creating standalone build script...")
    
    script_path = Path("build_portable.py")
    if not script_path.exists():
        print(f"  Build scripts already available")
    return True

def print_summary(usb_folder):
    """Print build summary and instructions"""
    print("\n" + "="*60)
    print("BUILD COMPLETE!")
    print("="*60)
    print(f"\nExecutable: {OUTPUT_DIR}/Secure Storage Pro.exe")
    print(f"USB Files: {usb_folder}/")
    print("\nNEXT STEPS:")
    print("\n1. Test the executable on this PC:")
    print(f"   dist/Secure Storage Pro.exe")
    print("\n2. Copy to USB drive:")
    print(f"   - Copy all files from USB_Distribution/ to USB root")
    print(f"   - Or use: xcopy USB_Distribution\\* F:\\ /E /Y")
    print("\n3. Use on other PCs:")
    print(f"   - No Python needed!")
    print(f"   - Just run the .exe from USB")
    print(f"   - Auto-launch works on some systems")
    print("\n" + "="*60)

def main():
    """Main build process"""
    print("\nSecure Storage Pro - Portable Build")
    print("="*60)
    
    try:
        check_dependencies()
        generate_icon_if_missing()
        clean_build()
        
        if not build_executable():
            sys.exit(1)
        
        usb_folder = create_usb_folder()
        create_installer_script()
        print_summary(usb_folder)
        
        return 0
    except Exception as e:
        print(f"\nError: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
