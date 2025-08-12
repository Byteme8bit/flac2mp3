import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from pydub import AudioSegment
import queue
import time

class FLACToMP3Converter:
    def __init__(self, root):
        self.root = root
        self.root.title("FLAC to MP3 Converter")
        self.root.geometry("600x650")  # Increased height to accommodate all elements
        self.root.resizable(True, True)
        self.root.minsize(500, 600)  # Set minimum window size
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Variables
        self.input_files = []
        self.output_directory = ""
        self.conversion_queue = queue.Queue()
        self.is_converting = False
        self.ffmpeg_available = self.check_ffmpeg()
        
        self.setup_ui()
    
    def check_ffmpeg(self):
        """Check if FFmpeg is available"""
        try:
            import subprocess
            result = subprocess.run(['ffmpeg', '-version'], 
                                  capture_output=True, text=True, timeout=5)
            return result.returncode == 0
        except:
            return False
        
    def setup_ui(self):
        # Main frame with scrollable content
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)  # Make progress section expandable
        
        # Title
        title_label = ttk.Label(main_frame, text="FLAC to MP3 Converter", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        # Status indicator
        status_text = "✅ FFmpeg available - Fast conversion enabled" if self.ffmpeg_available else "⚠️ FFmpeg not found - Using alternative conversion (may be slower)"
        status_color = "green" if self.ffmpeg_available else "orange"
        status_label = ttk.Label(main_frame, text=status_text, foreground=status_color)
        status_label.grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        # Input files section
        input_frame = ttk.LabelFrame(main_frame, text="Input Files", padding="10")
        input_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        
        # File list
        self.file_listbox = tk.Listbox(input_frame, height=6, selectmode=tk.EXTENDED)
        self.file_listbox.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Scrollbar for file list
        file_scrollbar = ttk.Scrollbar(input_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        file_scrollbar.grid(row=0, column=2, sticky=(tk.N, tk.S))
        self.file_listbox.configure(yscrollcommand=file_scrollbar.set)
        
        # File buttons
        file_buttons_frame = ttk.Frame(input_frame)
        file_buttons_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Button(file_buttons_frame, text="Add Files", 
                  command=self.add_files).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(file_buttons_frame, text="Add Folder", 
                  command=self.add_folder).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(file_buttons_frame, text="Clear All", 
                  command=self.clear_files).pack(side=tk.LEFT)
        
        # Output directory section
        output_frame = ttk.LabelFrame(main_frame, text="Output Directory", padding="10")
        output_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        output_frame.columnconfigure(0, weight=1)
        
        self.output_var = tk.StringVar()
        output_entry = ttk.Entry(output_frame, textvariable=self.output_var, state="readonly")
        output_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        ttk.Button(output_frame, text="Browse", 
                  command=self.select_output_directory).grid(row=0, column=1)
        
        # Settings section
        settings_frame = ttk.LabelFrame(main_frame, text="Conversion Settings", padding="10")
        settings_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Bitrate setting
        ttk.Label(settings_frame, text="MP3 Bitrate:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.bitrate_var = tk.StringVar(value="320")
        bitrate_combo = ttk.Combobox(settings_frame, textvariable=self.bitrate_var, 
                                    values=["128", "192", "256", "320"], width=10)
        bitrate_combo.grid(row=0, column=1, sticky=tk.W)
        
        # Progress section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        self.progress_var = tk.StringVar(value="Ready")
        self.progress_label = ttk.Label(progress_frame, textvariable=self.progress_var)
        self.progress_label.grid(row=0, column=0, sticky=tk.W)
        
        self.progress_bar = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Convert button - positioned at the bottom and always visible
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        button_frame.columnconfigure(0, weight=1)
        
        self.convert_button = ttk.Button(button_frame, text="Convert Files", 
                                        command=self.start_conversion)
        self.convert_button.grid(row=0, column=0, pady=10)
    
    def add_files(self):
        """Add individual FLAC files"""
        files = filedialog.askopenfilenames(
            title="Select FLAC files",
            filetypes=[("FLAC files", "*.flac"), ("All files", "*.*")]
        )
        
        for file in files:
            if file not in self.input_files:
                # Normalize the file path
                normalized_file = os.path.normpath(file)
                if os.path.exists(normalized_file):
                    self.input_files.append(normalized_file)
                    self.file_listbox.insert(tk.END, os.path.basename(normalized_file))
                else:
                    messagebox.showerror("Error", f"File not found: {file}")
    
    def add_folder(self):
        """Add all FLAC files from a folder"""
        folder = filedialog.askdirectory(title="Select folder containing FLAC files")
        if folder:
            added_count = 0
            for root, dirs, files in os.walk(folder):
                for file in files:
                    if file.lower().endswith('.flac'):
                        file_path = os.path.join(root, file)
                        normalized_path = os.path.normpath(file_path)
                        if normalized_path not in self.input_files and os.path.exists(normalized_path):
                            self.input_files.append(normalized_path)
                            self.file_listbox.insert(tk.END, os.path.basename(normalized_path))
                            added_count += 1
            
            if added_count == 0:
                messagebox.showinfo("Info", "No FLAC files found in the selected folder.")
            else:
                messagebox.showinfo("Info", f"Added {added_count} FLAC files.")
    
    def clear_files(self):
        """Clear all selected files"""
        self.input_files.clear()
        self.file_listbox.delete(0, tk.END)
    
    def select_output_directory(self):
        """Select output directory for converted MP3 files"""
        directory = filedialog.askdirectory(title="Select output directory")
        if directory:
            self.output_directory = directory
            self.output_var.set(directory)
    
    def start_conversion(self):
        """Start the conversion process"""
        if not self.input_files:
            messagebox.showwarning("Warning", "Please select at least one FLAC file to convert.")
            return
        
        if not self.output_directory:
            messagebox.showwarning("Warning", "Please select an output directory.")
            return
        
        if self.is_converting:
            messagebox.showinfo("Info", "Conversion is already in progress.")
            return
        
        # Start conversion in a separate thread
        self.is_converting = True
        self.convert_button.config(state="disabled")
        self.progress_var.set("Starting conversion...")
        
        conversion_thread = threading.Thread(target=self.convert_files)
        conversion_thread.daemon = True
        conversion_thread.start()
    
    def convert_files(self):
        """Convert FLAC files to MP3"""
        try:
            total_files = len(self.input_files)
            converted_count = 0
            
            for i, input_file in enumerate(self.input_files):
                try:
                    # Update progress
                    self.progress_var.set(f"Converting {os.path.basename(input_file)}... ({i+1}/{total_files})")
                    self.progress_bar['value'] = (i / total_files) * 100
                    self.root.update_idletasks()
                    
                    # Check if input file exists
                    if not os.path.exists(input_file):
                        error_msg = f"File not found: {input_file}"
                        self.conversion_queue.put(error_msg)
                        continue
                    
                    # Generate output filename
                    base_name = os.path.splitext(os.path.basename(input_file))[0]
                    output_file = os.path.join(self.output_directory, f"{base_name}.mp3")
                    
                    # Try conversion with better error handling
                    success = self.convert_single_file(input_file, output_file)
                    
                    if success:
                        converted_count += 1
                    else:
                        error_msg = f"Failed to convert {os.path.basename(input_file)}"
                        self.conversion_queue.put(error_msg)
                    
                except Exception as e:
                    error_msg = f"Error converting {os.path.basename(input_file)}: {str(e)}"
                    self.conversion_queue.put(error_msg)
            
            # Update final progress
            self.progress_bar['value'] = 100
            self.progress_var.set(f"Conversion complete! {converted_count}/{total_files} files converted.")
            
            # Show completion message
            if converted_count == total_files:
                messagebox.showinfo("Success", f"Successfully converted {converted_count} files to MP3!")
            else:
                messagebox.showwarning("Partial Success", 
                                     f"Converted {converted_count}/{total_files} files. Check the console for errors.")
        
        except Exception as e:
            error_msg = f"Conversion failed: {str(e)}"
            self.conversion_queue.put(error_msg)
            messagebox.showerror("Error", error_msg)
        
        finally:
            self.is_converting = False
            self.convert_button.config(state="normal")
    
    def convert_single_file(self, input_file, output_file):
        """Convert a single FLAC file to MP3 with multiple fallback methods"""
        try:
            # Method 1: Try with pydub (may work without FFmpeg for some formats)
            try:
                audio = AudioSegment.from_file(input_file, format="flac")
                bitrate = self.bitrate_var.get()
                audio.export(output_file, format="mp3", bitrate=f"{bitrate}k")
                return True
            except Exception as e:
                print(f"Pydub conversion failed: {e}")
                
                # Method 2: Try with FFmpeg directly if available
                if self.try_ffmpeg_conversion(input_file, output_file):
                    return True
                
                # Method 3: Try with alternative pydub approach
                return self.try_alternative_conversion(input_file, output_file)
                
        except Exception as e:
            print(f"All conversion methods failed for {input_file}: {e}")
            return False
    
    def try_ffmpeg_conversion(self, input_file, output_file):
        """Try conversion using FFmpeg directly"""
        try:
            import subprocess
            bitrate = self.bitrate_var.get()
            
            # Build FFmpeg command
            cmd = [
                'ffmpeg', '-i', input_file, 
                '-b:a', f'{bitrate}k',
                '-y',  # Overwrite output file
                output_file
            ]
            
            # Run FFmpeg
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                return True
            else:
                print(f"FFmpeg conversion failed: {result.stderr}")
                return False
                
        except FileNotFoundError:
            print("FFmpeg not found in PATH")
            return False
        except Exception as e:
            print(f"FFmpeg conversion error: {e}")
            return False
    
    def try_alternative_conversion(self, input_file, output_file):
        """Try alternative conversion method"""
        try:
            # Try loading with different format detection
            audio = AudioSegment.from_file(input_file)
            bitrate = self.bitrate_var.get()
            audio.export(output_file, format="mp3", bitrate=f"{bitrate}k")
            return True
        except Exception as e:
            print(f"Alternative conversion failed: {e}")
            return False
    
    def check_conversion_queue(self):
        """Check for conversion errors"""
        try:
            while True:
                error_msg = self.conversion_queue.get_nowait()
                print(error_msg)  # Print to console for now
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.check_conversion_queue)

def main():
    root = tk.Tk()
    app = FLACToMP3Converter(root)
    
    # Start checking for conversion errors
    app.check_conversion_queue()
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()
