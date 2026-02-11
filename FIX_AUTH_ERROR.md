# GitHub Authentication Error - Solution

## Error Message
```
remote: Permission to gourimahapatracode/audio-trascribe.git denied to gourimahapatra-ai.
fatal: unable to access 'https://github.com/gourimahapatracode/audio-trascribe.git/': 
The requested URL returned error: 403
```

## Root Cause
You're logged in as `gourimahapatra-ai` but trying to push to `gourimahapatracode` repository.

## Solution

### Option 1: Reset Git Credentials (Recommended)

**On Windows, remove stored credentials:**

1. **Open Windows Credential Manager:**
   - Press `Win + R`
   - Type: `control /name Microsoft.CredentialManager`
   - Press Enter

2. **Remove GitHub Credentials:**
   - Look for entries starting with `git:` or `https://github.com`
   - Click on them and select "Remove"

3. **Or use Command Prompt:**
   ```bash
   cd C:\Users\gouri\audiotrscribe
   git credential-manager erase https://github.com
   ```

4. **Try pushing again:**
   ```bash
   git push -u origin main
   ```
   - Enter username: `gourimahapatracode`
   - Enter password: (use Personal Access Token)

---

### Option 2: Use Personal Access Token

1. **Generate Token on GitHub:**
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token" → "Generate new token (classic)"
   - Name: "audio-transcribe-push"
   - Select scope: ☑️ `repo` (full control of private repositories)
   - Click "Generate token"
   - **Copy the token** (you won't see it again!)

2. **Clear old credentials:**
   ```bash
   git credential-manager erase https://github.com
   ```

3. **Push with token:**
   ```bash
   cd C:\Users\gouri\audiotrscribe
   git push -u origin main
   ```
   - Username: `gourimahapatracode`
   - Password: (paste your Personal Access Token)

---

### Option 3: Use SSH Key (More Secure)

1. **Generate SSH Key:**
   ```bash
   ssh-keygen -t ed25519 -C "gouri@example.com"
   ```
   - Press Enter for default location
   - Enter passphrase (or leave blank)

2. **Add SSH Key to GitHub:**
   - Copy key: `type %USERPROFILE%\.ssh\id_ed25519.pub`
   - Go to: https://github.com/settings/keys
   - Click "New SSH key"
   - Paste the key
   - Click "Add SSH key"

3. **Change remote URL to SSH:**
   ```bash
   cd C:\Users\gouri\audiotrscribe
   git remote set-url origin git@github.com:gourimahapatracode/audio-trascribe.git
   ```

4. **Push:**
   ```bash
   git push -u origin main
   ```

---

### Option 4: Check Repository Permissions

Make sure:
- ✅ Repository exists at: https://github.com/gourimahapatracode/audio-trascribe
- ✅ You have **write access** to the repository
- ✅ The repository is **not private** (or your account has access)

If the repo doesn't exist, create it first:
1. Go to: https://github.com/new
2. Name: `audio-trascribe`
3. Description: "Audio transcription using Whisper"
4. Click "Create repository"

---

## Step-by-Step Fix

```bash
# 1. Navigate to project
cd C:\Users\gouri\audiotrscribe

# 2. Clear old credentials
git credential-manager erase https://github.com

# 3. Verify remote URL
git remote -v

# 4. Change to HTTPS (if on SSH)
git remote set-url origin https://github.com/gourimahapatracode/audio-trascribe.git

# 5. Try pushing again
git push -u origin main
```

When prompted:
- **Username:** `gourimahapatracode`
- **Password:** Your Personal Access Token (from https://github.com/settings/tokens)

---

## Test Your Credentials

```bash
git ls-remote https://github.com/gourimahapatracode/audio-trascribe.git
```

If this works, your credentials are correct!

---

## Still Having Issues?

Try this diagnostic:

```bash
# Check current git user
git config user.name
git config user.email

# Set correct user
git config user.name "gourimahapatracode"
git config user.email "your-email@example.com"

# Check remote
git remote -v

# Try verbose push
git push -u origin main -v
```

Let me know the output and I'll help you fix it!
