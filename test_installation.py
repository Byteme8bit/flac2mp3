#!/usr/bin/env python3
"""
Test script to verify FLAC to MP3 converter installation
"""

import sys
import subprocess

def test_python_version():
    """Test if Python version is compatible"""
    print("Testing Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"❌ Python {version.major}.{version.minor} is not supported. Please use Python 3.7 or higher.")
        return False
    else:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible.")
        return True

def test_dependencies():
    """Test if required Python packages are installed"""
    print("\nTesting Python dependencies...")
    required_packages = ['pydub', 'PIL']
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
                print(f"✅ {package} (Pillow) is installed.")
            else:
                __import__(package)
                print(f"✅ {package} is installed.")
        except ImportError:
            print(f"❌ {package} is not installed. Please run: pip install -r requirements.txt")
            return False
    return True

def test_ffmpeg():
    """Test if FFmpeg is available"""
    print("\nTesting FFmpeg installation...")
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ FFmpeg is installed and accessible.")
            return True
        else:
            print("❌ FFmpeg is not working properly.")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ FFmpeg is not installed or not in PATH.")
        print("   Please install FFmpeg:")
        print("   - Windows: Download from https://ffmpeg.org/download.html")
        print("   - macOS: brew install ffmpeg")
        print("   - Linux: sudo apt install ffmpeg")
        return False

def main():
    """Run all tests"""
    print("FLAC to MP3 Converter - Installation Test")
    print("=" * 40)
    
    tests_passed = 0
    total_tests = 3
    
    if test_python_version():
        tests_passed += 1
    
    if test_dependencies():
        tests_passed += 1
    
    if test_ffmpeg():
        tests_passed += 1
    
    print("\n" + "=" * 40)
    print(f"Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The converter should work properly.")
        print("You can now run: python flac_to_mp3_converter.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above before using the converter.")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
