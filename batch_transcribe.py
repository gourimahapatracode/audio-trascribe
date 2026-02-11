import whisper
import sys
import os
from pathlib import Path

SUPPORTED_FORMATS = ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.wma']

def transcribe_single_file(file_path):
    """Transcribe a single audio file"""
    try:
        if not os.path.exists(file_path):
            print(f"❌ Error: File '{file_path}' not found")
            return None
        
        file_ext = os.path.splitext(file_path)[1].lower()
        if file_ext not in SUPPORTED_FORMATS:
            print(f"❌ Skipping: Unsupported format '{file_ext}'")
            return None
        
        file_name = os.path.basename(file_path)
        file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
        
        print(f"\n📁 Processing: {file_name} ({file_size_mb:.2f} MB)")
        
        model = whisper.load_model("base")
        result = model.transcribe(file_path)
        
        # Save transcript
        transcript_file = os.path.splitext(file_path)[0] + "_transcript.txt"
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(result["text"])
        
        print(f"✅ Completed: {file_name}")
        print(f"💾 Saved to: {transcript_file}")
        
        return {
            'file': file_name,
            'status': 'success',
            'transcript': result["text"]
        }
    
    except Exception as e:
        print(f"❌ Error processing {file_path}: {str(e)}")
        return None

def transcribe_batch(folder_path=None):
    """Transcribe all audio files in a folder"""
    if folder_path is None:
        folder_path = os.getcwd()
    
    print(f"🔍 Scanning folder: {folder_path}")
    print(f"Looking for: {', '.join(SUPPORTED_FORMATS)}\n")
    
    audio_files = []
    for ext in SUPPORTED_FORMATS:
        audio_files.extend(Path(folder_path).glob(f'*{ext}'))
        audio_files.extend(Path(folder_path).glob(f'*{ext.upper()}'))
    
    if not audio_files:
        print("❌ No audio files found!")
        return
    
    print(f"Found {len(audio_files)} audio file(s)\n")
    
    results = []
    for file_path in audio_files:
        result = transcribe_single_file(str(file_path))
        if result:
            results.append(result)
    
    print("\n" + "="*50)
    print(f"✅ Transcription Complete!")
    print(f"Processed: {len(results)} file(s)")
    print("="*50)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg in ['-h', '--help', 'help']:
            print("Batch Audio Transcription Tool")
            print("="*50)
            print("\nUsage:")
            print("  python batch_transcribe.py                 # Transcribe current folder")
            print("  python batch_transcribe.py <folder_path>   # Transcribe specific folder")
            print("\nSupported Formats:")
            for fmt in SUPPORTED_FORMATS:
                print(f"  {fmt}")
            sys.exit(0)
        else:
            if os.path.isdir(arg):
                transcribe_batch(arg)
            else:
                # Single file
                result = transcribe_single_file(arg)
                if result:
                    print("\n" + result['transcript'])
    else:
        # Batch transcribe current folder
        transcribe_batch()
