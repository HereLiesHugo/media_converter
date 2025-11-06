from moviepy import VideoFileClip
import sys
import argparse
import os

def convert_video(input_path, output_path, is_audio=False):
    """
    Converts a video file to another video format or extracts audio using MoviePy (which uses FFmpeg).

    :param input_path: Path to the input video file.
    :param output_path: Path to the output file. Format determined by extension.
    :param is_audio: If True, extract audio only.
    """
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file does not exist: {input_path}")
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    
    try:
        clip = VideoFileClip(input_path)
        if is_audio:
            if clip.audio:
                clip.audio.write_audiofile(output_path)
            else:
                raise ValueError("No audio track found in the video")
        else:
            clip.write_videofile(output_path)
        print(f"Conversion successful: {output_path}")
    except Exception as e:
        print(f"Error during conversion: {e}")
        raise
    finally:
        if 'clip' in locals():
            clip.close()

def gui_main():
    import tkinter as tk
    from tkinter import filedialog, messagebox
    
    root = tk.Tk()
    root.title("Media Converter")
    root.geometry("600x325")
    root.resizable(False, False)
    root.configure(bg="#181818")
    
    # Main frame
    main_frame = tk.Frame(root, bg="#181818", padx=20, pady=20)
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = tk.Label(main_frame, text="Video Format Converter", font=("Arial", 16, "bold"), bg="#181818", fg="#ffffff")
    title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
    
    input_var = tk.StringVar()
    output_var = tk.StringVar()
    status_var = tk.StringVar()
    status_var.set("Ready")
    
    supported_input = "Supported: MP4, AVI, MKV, MOV, WMV, FLV"
    all_formats = ['MP4', 'AVI', 'MKV', 'MOV', 'MP3', 'WAV', 'FLAC', 'OGG']
    selected_format = tk.StringVar()
    selected_format.set('MP4')
    
    def update_output_suggestion():
        inp = input_var.get()
        if not inp:
            return
        base, _ = os.path.splitext(inp)
        ext = '.' + selected_format.get().lower()
        is_audio = selected_format.get() in ['MP3', 'WAV', 'FLAC', 'OGG']
        if is_audio:
            output_var.set(base + ext)
        else:
            output_var.set(base + '_converted' + ext)
    
    # Initially set
    output_formats_text = tk.StringVar()
    output_formats_text.set("Supported: MP4, AVI, MKV, MOV, MP3, WAV, FLAC, OGG")
    
    def select_input():
        file = filedialog.askopenfilename(
            title="Select input video",
            filetypes=[("Video files", "*.mp4 *.avi *.mkv *.mov *.wmv *.flv")]
        )
        if file:
            input_var.set(file)
            update_output_suggestion()
            status_var.set("Input selected")
    
    def select_output():
        is_audio = selected_format.get() in ['MP3', 'WAV', 'FLAC', 'OGG']
        if is_audio:
            filetypes = [("MP3", "*.mp3"), ("WAV", "*.wav"), ("FLAC", "*.flac"), ("OGG", "*.ogg")]
        else:
            filetypes = [("MP4", "*.mp4"), ("AVI", "*.avi"), ("MKV", "*.mkv"), ("MOV", "*.mov")]
        file = filedialog.asksaveasfilename(
            title="Select output file",
            defaultextension='.' + selected_format.get().lower(),
            filetypes=filetypes
        )
        if file:
            output_var.set(file)
            status_var.set("Output selected")
    
    def convert():
        inp = input_var.get()
        out = output_var.get()
        if not inp or not out:
            messagebox.showerror("Error", "Please select input and output files")
            return
        is_audio = selected_format.get() in ['MP3', 'WAV', 'FLAC', 'OGG']
        status_var.set("Converting...")
        root.update()
        try:
            convert_video(inp, out, is_audio=is_audio)
            messagebox.showinfo("Success", "Conversion completed!")
            status_var.set("Conversion successful")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            status_var.set("Error occurred")
    
    # Widgets
    tk.Label(main_frame, text="Input Video:", bg="#181818", font=("Arial", 10), fg="#FFFFFF").grid(row=1, column=0, sticky=tk.W, pady=5)
    tk.Entry(main_frame, textvariable=input_var, width=50, font=("Arial", 10), fg="#000000").grid(row=1, column=1, pady=5)
    tk.Button(main_frame, text="Browse", command=select_input, bg="#4CAF50", font=("Arial", 10), fg="#FFFFFF").grid(row=1, column=2, padx=(10,0), pady=5)
    tk.Label(main_frame, text=supported_input, bg="#181818", font=("Arial", 8), fg="#CCCCCC", anchor='center').grid(row=1, column=1, pady=(35,0))
    
    tk.Label(main_frame, text="Output File:", bg="#181818", font=("Arial", 10), fg="#FFFFFF").grid(row=2, column=0, sticky=tk.W, pady=5)
    tk.Entry(main_frame, textvariable=output_var, width=40, font=("Arial", 10), fg="#000000").grid(row=2, column=1, pady=5)
    tk.Label(main_frame, text="Format:", bg="#181818", font=("Arial", 10), fg="#FFFFFF").grid(row=2, column=2, padx=(10,0))
    format_menu = tk.OptionMenu(main_frame, selected_format, *all_formats, command=lambda x: update_output_suggestion())
    format_menu.config(bg="#181818", fg="#FFFFFF", activebackground="#333", activeforeground="#FFFFFF", highlightbackground="#181818")
    format_menu['menu'].config(bg="#181818", fg="#FFFFFF", activebackground="#333", activeforeground="#FFFFFF")
    format_menu.grid(row=2, column=3)
    tk.Button(main_frame, text="Browse", command=select_output, bg="#2196F3", font=("Arial", 10), fg="#FFFFFF").grid(row=2, column=4, padx=(10,0), pady=5)
    output_formats_label = tk.Label(main_frame, textvariable=output_formats_text, bg="#181818", font=("Arial", 8), fg="#CCCCCC", anchor='center')
    output_formats_label.grid(row=2, column=1, pady=(40,0))
    
    tk.Button(main_frame, text="Convert", command=convert, bg="#FF5722", fg="white", font=("Arial", 12, "bold"), height=2).grid(row=3, column=1, pady=30)
    
    # Status bar
    status_label = tk.Label(main_frame, textvariable=status_var, relief=tk.SUNKEN, anchor=tk.W, bg="#282828", font=("Arial", 9), fg="#FFFFFF")
    status_label.grid(row=4, column=0, columnspan=5, sticky=tk.EW, pady=(10,0))
    
    # Configure grid weights
    main_frame.grid_columnconfigure(1, weight=1)
    
    root.mainloop()

if __name__ == "__main__":
    if len(sys.argv) == 1:
        # No args, show GUI
        gui_main()
    else:
        # CLI mode
        parser = argparse.ArgumentParser(description="Convert video formats or extract audio using FFmpeg via MoviePy")
        parser.add_argument("input", help="Path to the input video file")
        parser.add_argument("output", help="Path to the output file (format determined by extension)")
        parser.add_argument("--audio", action="store_true", help="Extract audio only")
        
        args = parser.parse_args()
        try:
            convert_video(args.input, args.output, is_audio=args.audio)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
