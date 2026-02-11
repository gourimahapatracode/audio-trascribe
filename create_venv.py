import subprocess
import sys
import os

def create_virtual_env():
    """Create virtual environment in audiotrscribe folder"""
    venv_path = r'C:\Users\gouri\audiotrscribe\venv'
    project_path = r'C:\Users\gouri\audiotrscribe'
    
    print("🔧 Creating Virtual Environment...")
    print(f"📁 Location: {venv_path}\n")
    
    try:
        # Create venv
        subprocess.check_call([sys.executable, '-m', 'venv', venv_path])
        print("✅ Virtual environment created successfully!\n")
        
        # Show activation instructions
        print("="*60)
        print("🎯 TO ACTIVATE THE VIRTUAL ENVIRONMENT:")
        print("="*60)
        print("\n📌 On Windows (Command Prompt):")
        print(f"   {venv_path}\\Scripts\\activate.bat")
        print("\n📌 On Windows (PowerShell):")
        print(f"   {venv_path}\\Scripts\\Activate.ps1")
        print("\n📌 On Windows (Git Bash):")
        print(f"   source {venv_path}/Scripts/activate")
        print("\n" + "="*60)
        print("\n✨ After activation, install dependencies:")
        print("   pip install -r requirements.txt")
        print("\n" + "="*60)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating virtual environment: {e}")
        sys.exit(1)

if __name__ == "__main__":
    create_virtual_env()
