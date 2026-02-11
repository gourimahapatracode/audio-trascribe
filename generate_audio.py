import os
import sys

def generate_audio_from_text():
    """Generate audio.mp3 from text using text-to-speech"""
    try:
        # Try using gTTS (Google Text-to-Speech) - requires internet
        from gtts import gTTS
        
        text = """Hello! This is a test audio file for the transcription service. 
        The Whisper model will convert this audio to text. 
        You can replace this sample file with your own audio files. 
        Supported formats include MP3, WAV, M4A, FLAC, and OGG."""
        
        print("Generating audio from text using Google Text-to-Speech...")
        tts = gTTS(text=text, lang='en', slow=False)
        
        output_path = r'C:\Users\gouri\audiotrscribe\audio.mp3'
        tts.save(output_path)
        
        print(f"✓ Audio file created: {output_path}")
        print(f"✓ File size: {os.path.getsize(output_path)} bytes")
        
    except ImportError:
        print("gTTS not installed. Installing...")
        os.system("pip install gtts")
        # Retry after installation
        generate_audio_from_text()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_audio_from_text()
