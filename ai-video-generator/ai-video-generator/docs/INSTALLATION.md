# 📦 Installation Guide

Complete installation instructions for AI Video Generator.

## Table of Contents

- [System Requirements](#system-requirements)
- [Quick Installation](#quick-installation)
- [Detailed Installation](#detailed-installation)
- [API Keys Setup](#api-keys-setup)
- [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements

| Component | Requirement |
|-----------|-------------|
| **OS** | Windows 10+, macOS 10.14+, Linux (Ubuntu 18.04+) |
| **Python** | 3.8 or higher |
| **RAM** | 4 GB |
| **Storage** | 2 GB free space |
| **Internet** | Required for cloud AI generation |

### Recommended Requirements

| Component | Recommendation |
|-----------|----------------|
| **RAM** | 8 GB or more |
| **GPU** | NVIDIA GPU with 4GB+ VRAM |
| **Storage** | 10 GB free space |
| **Internet** | High-speed connection |

---

## Quick Installation

### Windows

1. Download the project as ZIP
2. Extract to a folder
3. Double-click `run.bat`
4. Follow the on-screen instructions

### Linux/Mac

```bash
# Extract the project
unzip ai-video-generator.zip
cd ai-video-generator

# Make launcher executable
chmod +x run.sh

# Run the setup and launch
./run.sh
```

---

## Detailed Installation

### Step 1: Install Python

If you don't have Python installed:

1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Download Python 3.8 or higher
3. Run the installer
4. **Important**: Check "Add Python to PATH"
5. Click "Install Now"

Verify installation:
```bash
python --version
```

### Step 2: Install FFmpeg

FFmpeg is required for video processing.

**Windows:**
```bash
# Option 1: winget (Windows 10+)
winget install ffmpeg

# Option 2: Chocolatey
choco install ffmpeg

# Option 3: Manual
# Download from https://ffmpeg.org/download.html
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Linux (Fedora):**
```bash
sudo dnf install ffmpeg
```

**Linux (Arch):**
```bash
sudo pacman -S ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

Verify installation:
```bash
ffmpeg -version
```

### Step 3: Install Python Packages

```bash
# Navigate to project folder
cd ai-video-generator

# Install dependencies
pip install -r requirements.txt
```

Or use the automatic setup:
```bash
python SETUP.py
```

### Step 4: Run the Application

**Windows:**
```bash
# Option 1: Using launcher
run.bat

# Option 2: Direct
python src/video_agent_full.py
```

**Linux/Mac:**
```bash
# Option 1: Using launcher
./run.sh

# Option 2: Direct
python3 src/video_agent_full.py
```

---

## API Keys Setup

For full functionality, you can add API keys. All keys are optional - the app works with free alternatives!

### 1. Replicate (Recommended)

Replicate provides AI video generation models.

1. Visit [replicate.com](https://replicate.com)
2. Create a free account
3. Go to Dashboard → API Tokens
4. Copy your API token
5. Paste in the app's API Settings tab

**Free Tier:** 100 credits/month
- ~20 video generations per month
- Each credit = ~5 seconds of video

### 2. ElevenLabs (For Premium Voice)

ElevenLabs provides high-quality voice synthesis.

1. Visit [elevenlabs.io](https://elevenlabs.io)
2. Sign up for free
3. Go to Profile → API Key
4. Copy and paste in the app

**Free Tier:** 10,000 characters/month
- ~3-4 minutes of voice over per month
- Character limit: 5,000 per generation

### 3. Free Alternative - gTTS

Google Text-to-Speech is enabled by default:
- ✅ No API key required
- ✅ Supports 50+ languages
- ✅ Unlimited usage
- ⚠️ Basic voice quality

### 4. Local Models (100% Free)

For completely offline operation:

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Download models
ollama pull llama2
ollama pull stable-diffusion
ollama pull stable-video

# Enable in app settings
```

---

## Directory Structure

After installation, you'll see:

```
ai-video-generator/
├── src/
│   ├── video_agent_demo.py       # Demo version
│   ├── video_agent_full.py       # Full version
│   ├── ai_video_engine.py        # AI engine
│   ├── voice_engine.py           # Voice synthesis
│   ├── video_processor.py        # Video processing
│   └── config.py                 # Configuration
├── output/                       # Generated videos
├── projects/                     # Saved projects
├── assets/                       # Images & resources
├── docs/                         # Documentation
├── requirements.txt
├── run.bat                       # Windows launcher
├── run.sh                        # Linux/Mac launcher
├── SETUP.py                      # Auto setup
├── README.md
└── LICENSE
```

---

## Troubleshooting

### "Module not found" Error

```bash
pip install -r requirements.txt
```

### "FFmpeg not found" Error

Install FFmpeg following the instructions above.

### Video Generation is Slow

1. Use GPU if available
2. Lower quality setting (720p instead of 1080p)
3. Use shorter duration
4. Check internet connection

### Voice Not Working

1. Check internet connection (gTTS requires internet)
2. Try different language
3. Check system volume
4. Verify gTTS is installed: `pip install gTTS`

### App Crashes on Start

1. Update Python to 3.8+
2. Reinstall dependencies
3. Check for missing DLLs (Windows)
4. Try running from terminal for error messages

### Permission Denied (Linux/Mac)

```bash
chmod +x run.sh
chmod +x SETUP.py
```

---

## Getting Help

If you encounter issues:

1. Check this troubleshooting guide
2. Search existing [GitHub Issues](https://github.com/yourusername/ai-video-generator/issues)
3. Create new issue with:
   - Operating System
   - Python version
   - Error message
   - Steps to reproduce

---

## Next Steps

Once installed, see [USAGE.md](USAGE.md) for how to use the application.
