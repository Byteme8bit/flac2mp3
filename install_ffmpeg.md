# Installing FFmpeg on Windows

FFmpeg is required for the FLAC to MP3 converter to work properly. Here's how to install it:

## Method 1: Using Chocolatey (Recommended)

1. **Install Chocolatey** (if not already installed)
   - Open PowerShell as Administrator
   - Run this command:
   ```powershell
   Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
   ```

2. **Install FFmpeg**
   ```powershell
   choco install ffmpeg
   ```

3. **Restart your terminal/PowerShell**

## Method 2: Manual Installation

1. **Download FFmpeg**
   - Go to https://ffmpeg.org/download.html
   - Click on "Windows builds" under "Get packages & executable files"
   - Download the latest release (choose "essentials" build)

2. **Extract the files**
   - Extract the downloaded ZIP file to `C:\ffmpeg`
   - You should have a structure like: `C:\ffmpeg\bin\ffmpeg.exe`

3. **Add to PATH**
   - Press `Win + R`, type `sysdm.cpl`, and press Enter
   - Click "Environment Variables"
   - Under "System Variables", find "Path" and click "Edit"
   - Click "New" and add `C:\ffmpeg\bin`
   - Click "OK" on all dialogs

4. **Restart your terminal/PowerShell**

## Method 3: Using Winget

```powershell
winget install FFmpeg
```

## Verify Installation

After installation, open a new terminal and run:
```bash
ffmpeg -version
```

You should see FFmpeg version information if it's installed correctly.

## Troubleshooting

- **"ffmpeg is not recognized"**: Make sure you've added FFmpeg to your PATH and restarted your terminal
- **Permission errors**: Try running the terminal as Administrator
- **Still not working**: Try restarting your computer after adding FFmpeg to PATH

## Alternative: Using the App Without FFmpeg

If you can't install FFmpeg, the app will still work but may have limited functionality. The conversion will use Python's built-in audio processing capabilities, which may be slower and less reliable.
