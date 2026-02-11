#!/usr/bin/env python3
"""Git push script for Audio Transcribe project"""

import subprocess
import sys
import os

def run_command(cmd, description=""):
    """Run shell command and return result"""
    if description:
        print(f"📌 {description}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        if result.returncode != 0 and result.stderr:
            print(f"⚠️  {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    project_path = r'C:\Users\gouri\audiotrscribe'
    github_repo = "https://github.com/gourimahapatracode/audio-trascribe.git"
    
    print("\n" + "="*60)
    print("    Pushing Code to GitHub")
    print("="*60)
    print(f"\n📁 Project: {project_path}")
    print(f"🔗 Repository: {github_repo}\n")
    
    # Change to project directory
    os.chdir(project_path)
    
    # Initialize git if needed
    if not os.path.exists(".git"):
        print("🔧 Initializing Git repository...")
        if not run_command("git init", "Initializing git"):
            print("❌ Failed to initialize git")
            return False
        print("✅ Git initialized\n")
    
    # Configure git user
    print("👤 Configuring git user...")
    run_command('git config user.name "gourimahapatracode"')
    run_command('git config user.email "gouri@example.com"')
    print("✅ User configured\n")
    
    # Add remote
    print("📌 Setting remote origin...")
    run_command(f'git remote remove origin 2>nul')
    if run_command(f'git remote add origin "{github_repo}"'):
        print("✅ Remote added\n")
    
    # Add files
    print("📦 Adding files to staging...")
    if run_command("git add .", ""):
        print("✅ Files added\n")
    
    # Show status
    print("📊 Current status:")
    run_command("git status", "")
    print()
    
    # Commit
    print("💬 Creating commit...")
    if run_command('git commit -m "Initial commit: Audio transcription project with Whisper integration"', ""):
        print("✅ Commit created\n")
    else:
        print("⚠️  No changes to commit\n")
    
    # Set main branch and push
    print("🚀 Preparing to push to GitHub...")
    run_command("git branch -M main", "Setting main branch")
    
    print("\n🔑 IMPORTANT: GitHub Authentication")
    print("-" * 60)
    print("If prompted for credentials, use:")
    print("  • Username: your GitHub username")
    print("  • Password: Personal Access Token (not your password)")
    print("  • Generate token: https://github.com/settings/tokens")
    print("-" * 60 + "\n")
    
    print("⏳ Pushing to GitHub...")
    if run_command("git push -u origin main"):
        print("\n" + "="*60)
        print("✅ SUCCESS! Code pushed to GitHub")
        print("="*60)
        print(f"📍 Repository: {github_repo}")
        print("="*60 + "\n")
        return True
    else:
        print("\n⚠️  Push may require authentication")
        print("Try again with: git push -u origin main\n")
        return False

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⏹️  Cancelled by user")
        sys.exit(1)
