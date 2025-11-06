# Media Converter

A simple Python app to convert video formats or extract audio using FFmpeg via MoviePy.

## Requirements

- Python 3.x
- FFmpeg installed on your system
- MoviePy library

## Installation

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Ensure FFmpeg is installed on your system. Download from [FFmpeg official site](https://ffmpeg.org/download.html).

## Usage

### GUI Mode (Default)
Run the script without arguments to launch the graphical interface:
```
python main.py
```
- Select an input video file.
- Choose the output format from the dropdown (video or audio).
- Select the output file and click "Convert".

### CLI Mode
Run with input and output file paths:
```
python main.py input_video.mp4 output_video.avi
python main.py input_video.mp4 output_audio.mp3 --audio
```

- `input_video.mp4`: Path to the source video file.
- `output_video.avi` or `output_audio.mp3`: Path to the converted file.
- `--audio`: Extract audio only (optional).

## Supported Formats

- **Video**: MP4, AVI, MKV, MOV, WMV, FLV (via FFmpeg).
- **Audio**: MP3, WAV, FLAC, OGG (extraction from video).

## Building Standalone Executable

To create a standalone executable using PyInstaller:

1. Install PyInstaller:
   ```
   pip install pyinstaller
   ```
2. Build using the provided spec file:
   ```
   pyinstaller MediaConverter.spec
   ```
   This will create a `dist` folder with the executable.

## Cleanup

Run `cleanup.bat` to remove build artifacts and cache files:
```
cleanup.bat
```

## Notes

- Conversion may take time depending on file length and quality.
- Ensure the output directory exists.
- Audio extraction requires an audio track in the video.
