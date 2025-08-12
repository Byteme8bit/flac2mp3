#!/usr/bin/env python3
"""
FFmpeg installation helper for Windows
"""

import subprocess
import sys
import os

def check_ffmpeg():
    """Check if FFmpeg is already installed"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def install_with_winget():
    """Try to install FFmpeg using winget"""
    try:
        print("Attempting to install FFmpeg using winget...")
        result = subprocess.run(['winget', 'install', 'FFmpeg'], 
                              capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print("✅ FFmpeg installed successfully using winget!")
            return True
        else:
            print(f"❌ winget installation failed: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ winget not found")
        return False

def install_with_chocolatey():
    """Try to install FFmpeg using Chocolatey"""
    try:
        print("Attempting to install FFmpeg using Chocolatey...")
        result = subprocess.run(['choco', 'install', 'ffmpeg', '-y'], 
                              capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print("✅ FFmpeg installed successfully using Chocolatey!")
            return True
        else:
            print(f"❌ Chocolatey installation failed: {result.stderr}")
            return False
    except FileNotFoundError:
        print("❌ Chocolatey not found")
        return False

def main():
    print("FFmpeg Installation Helper")
    print("=" * 30)
    
    if check_ffmpeg():
        print("✅ FFmpeg is already installed!")
        return True
    
    print("FFmpeg not found. Attempting to install...")
    
    # Try winget first (Windows 10/11)
    if install_with_winget():
        return True
    
    # Try Chocolatey
    if install_with_chocolatey():
        return True
    
    print("\n❌ Automatic installation failed.")
    print("\nPlease install FFmpeg manually:")
    print("1. Download from: https://ffmpeg.org/download.html")
    print("2. Extract to C:\\ffmpeg")
    print("3. Add C:\\ffmpeg\\bin to your PATH")
    print("4. Restart your terminal")
    
    return False

if __name__ == "__main__":
    main()
