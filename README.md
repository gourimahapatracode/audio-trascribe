# Audio Transcribe

Convert MP3 and other audio files to text using OpenAI's Whisper model.

## Quick Start

### 1. Create & Activate Virtual Environment

**Windows (Command Prompt):**
```bash
python -m venv venv
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**Or run the setup script:**
```bash
setup_venv.bat
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Transcription
```bash
python main.py audio.mp3
```

## Features
- Supports MP3, WAV, M4A, FLAC, OGG and more
- Offline transcription after first run
- High accuracy speech-to-text
- Simple command-line interface
- Virtual environment support
- Batch processing capability

## Requirements
- Python 3.7+
- FFmpeg (required by Whisper)
- ~140MB disk space for model (downloads on first run)

## Usage

### Single File Transcription
```bash
# Transcribe a file
python main.py audio.mp3
python main.py speech.wav

# Interactive mode
python main.py
```

### Batch Transcription (Multiple Files)
```bash
# Transcribe all audio files in current folder
python batch_transcribe.py

# Transcribe all audio files in a specific folder
python batch_transcribe.py C:\path\to\audio\folder
```

## Project Structure
```
audiotrscribe/
├── venv/                    # Virtual environment (after setup)
├── main.py                  # Single file transcription
├── batch_transcribe.py      # Batch processing
├── generate_audio.py        # Generate sample audio
├── requirements.txt         # Python dependencies
├── setup_venv.bat          # Virtual environment setup script
├── README.md               # This file
└── .gitignore              # Git ignore rules
```
