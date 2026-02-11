import whisper
import sys
import os

SUPPORTED_FORMATS = ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.wma']

def validate_audio_file(file_path):
    """Validate if file exists and has supported format"""
    if not os.path.exists(file_path):
        print(f"❌ Error: File '{file_path}' not found")
        sys.exit(1)
    
    file_ext = os.path.splitext(file_path)[1].lower()
    if file_ext not in SUPPORTED_FORMATS:
        print(f"❌ Error: Unsupported format '{file_ext}'")
        print(f"Supported formats: {', '.join(SUPPORTED_FORMATS)}")
        sys.exit(1)
    
    return True

def transcribe_audio(file_path):
    """Convert audio file to text using OpenAI Whisper"""
    try:
        validate_audio_file(file_path)
        
        file_name = os.path.basename(file_path)
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        
        print(f"📁 File: {file_name}")
        print(f"📊 Size: {file_size_mb:.2f} MB")
        print(f"🔄 Loading Whisper model...")
        
        model = whisper.load_model("base")
        
        print(f"🎧 Transcribing: {file_path}")
        result = model.transcribe(file_path)
        
        print("\n" + "="*50)
        print("✅ TRANSCRIPTION RESULT")
        print("="*50 + "\n")
        print(result["text"])
        print("\n" + "="*50)
        
        # Save transcript to file
        transcript_file = os.path.splitext(file_path)[0] + "_transcript.txt"
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(result["text"])
        print(f"\n💾 Transcript saved to: {transcript_file}")
        
        return result["text"]
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

def show_help():
    """Display usage information"""
    print("Audio Transcription Tool - Using OpenAI Whisper")
    print("="*50)
    print("\nUsage:")
    print("  python main.py <audio_file>")
    print("\nSupported Formats:")
    for fmt in SUPPORTED_FORMATS:
        print(f"  {fmt}")
    print("\nExamples:")
    print("  python main.py audio.mp3")
    print("  python main.py speech.wav")
    print("  python main.py podcast.m4a")
    print("\nOutput:")
    print("  - Prints transcription to console")
    print("  - Saves transcript to <filename>_transcript.txt")
    print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <audio_file>\n")
        print("Examples:")
        print("  python main.py audio.mp3")
        print("  python main.py speech.wav")
        print("\nSupported formats: mp3, wav, m4a, flac, ogg, wma\n")
        audio_file = input("Enter audio file path: ").strip()
        if not audio_file:
            show_help()
            sys.exit(1)
    elif sys.argv[1] in ['-h', '--help', 'help']:
        show_help()
        sys.exit(0)
    else:
        audio_file = sys.argv[1]
    
    transcribe_audio(audio_file)
