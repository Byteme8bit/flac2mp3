# FLAC to MP3 Converter

A modern, user-friendly desktop application for converting FLAC audio files to MP3 format with a graphical interface.

## Features

- **Batch Conversion**: Convert multiple FLAC files at once
- **Folder Support**: Add entire folders of FLAC files for conversion
- **Customizable Quality**: Choose MP3 bitrate (128, 192, 256, or 320 kbps)
- **Progress Tracking**: Real-time progress bar and status updates
- **Error Handling**: Robust error handling with detailed error messages
- **Modern UI**: Clean, intuitive interface built with tkinter
- **Cross-platform**: Works on Windows, macOS, and Linux

## Requirements

- Python 3.7 or higher
- FFmpeg (required for audio conversion)

## Installation

1. **Clone or download this repository**
   ```bash
   cd flac_to_mp3_converter
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install FFmpeg** (if not already installed)
   
   **Windows:**
   - Download FFmpeg from https://ffmpeg.org/download.html
   - Extract to a folder (e.g., `C:\ffmpeg`)
   - Add the `bin` folder to your system PATH
   
   **macOS:**
   ```bash
   brew install ffmpeg
   ```
   
   **Linux (Ubuntu/Debian):**
   ```bash
   sudo apt update
   sudo apt install ffmpeg
   ```

## Usage

1. **Run the application**
   ```bash
   python flac_to_mp3_converter.py
   ```

2. **Add FLAC files**
   - Click "Add Files" to select individual FLAC files
   - Click "Add Folder" to add all FLAC files from a directory
   - Use "Clear All" to remove all selected files

3. **Select output directory**
   - Click "Browse" to choose where converted MP3 files will be saved

4. **Configure settings**
   - Choose your preferred MP3 bitrate (default: 320 kbps)

5. **Start conversion**
   - Click "Convert Files" to begin the conversion process
   - Monitor progress in the progress bar
   - Wait for completion notification

## File Structure

```
flac_to_mp3_converter/
├── flac_to_mp3_converter.py    # Main application
├── requirements.txt            # Python dependencies
└── README.md                  # This file
```

## Troubleshooting

### Common Issues

1. **"FFmpeg not found" error**
   - Ensure FFmpeg is installed and added to your system PATH
   - Restart your terminal/command prompt after adding FFmpeg to PATH

2. **"No module named 'pydub'" error**
   - Run `pip install -r requirements.txt` to install dependencies

3. **Conversion fails**
   - Check that input files are valid FLAC files
   - Ensure you have write permissions for the output directory
   - Check available disk space

4. **Slow conversion**
   - Large files or high bitrates will take longer to convert
   - Consider using a lower bitrate for faster conversion

## Technical Details

- **Audio Processing**: Uses `pydub` library for audio conversion
- **GUI Framework**: Built with tkinter for cross-platform compatibility
- **Threading**: Conversion runs in background thread to prevent UI freezing
- **Error Handling**: Comprehensive error handling with user-friendly messages

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application.
