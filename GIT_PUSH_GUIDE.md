# Git Push Instructions for Audio Transcribe

## Quick Steps to Push to GitHub

### Step 1: Open Command Prompt or PowerShell
- Press `Win + R`
- Type `cmd` or `powershell` and press Enter

### Step 2: Navigate to Project Folder
```bash
cd C:\Users\gouri\audiotrscribe
```

### Step 3: Run One of These Commands

**Option A - Using Python Script (Recommended):**
```bash
python push_to_github.py
```

**Option B - Using Batch Script:**
```bash
push_to_github.bat
```

**Option C - Manual Git Commands:**
```bash
# Initialize git
git init

# Configure user
git config user.name "gourimahapatracode"
git config user.email "gouri@example.com"

# Add remote
git remote add origin https://github.com/gourimahapatracode/audio-trascribe.git

# Add all files
git add .

# Commit
git commit -m "Initial commit: Audio transcription project with Whisper integration"

# Push to main branch
git branch -M main
git push -u origin main
```

## Authentication

When prompted for credentials:
- **Username:** Your GitHub username (`gourimahapatracode`)
- **Password:** Use a **Personal Access Token** (not your GitHub password)

### Generate Personal Access Token:
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token"
3. Select scopes: `repo` (full control)
4. Copy the token and use it as your password

## Verify Push Success

After push completes, visit:
```
https://github.com/gourimahapatracode/audio-trascribe
```

You should see your files there!

## Troubleshooting

### Error: "fatal: not a git repository"
```bash
git init
```

### Error: "Authentication failed"
- Use a Personal Access Token (not password)
- Generate: https://github.com/settings/tokens

### Error: "remote already exists"
```bash
git remote set-url origin https://github.com/gourimahapatracode/audio-trascribe.git
```

### Nothing to push
```bash
git status  # Check if files are staged
git add .   # Add all files
git commit -m "Your message"
git push -u origin main
```
