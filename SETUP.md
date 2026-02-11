# Audio Transcribe Project

## Project Structure

```
audiotrscribe/
├── main.py                 # Main transcription script
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
├── .gitignore             # Git ignore rules
├── audio.mp3              # (Add your audio file here)
└── transcript.txt         # (Generated output)
```

## Installation

1. Clone or navigate to this folder
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Basic usage:
```
python main.py audio.mp3
```

The script will:
1. Load the Whisper model (first run: ~140MB download)
2. Transcribe your audio file
3. Display the transcribed text

## Supported Formats
- MP3
- WAV
- M4A
- FLAC
- OGG
- And other formats supported by FFmpeg
