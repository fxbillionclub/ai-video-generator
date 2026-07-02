# 🎬 AI Video Generator - Unlimited Edition

<p align="center">
  <img src="https://img.shields.io/badge/Version-2.0-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platforms-Windows%20%7C%20Mac%20%7C%20Linux%20%7C%20Web-purple?style=for-the-badge">
  <img src="https://img.shields.io/badge/Docker-Supported-blue?style=for-the-badge">
</p>

<p align="center">
  <strong>🎉 Unlimited AI Video Generation with Voice Synthesis</strong><br>
  Desktop App + Web Version + Docker + Batch Processing
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#web-version">Web Version</a> •
  <a href="#docker">Docker</a> •
  <a href="#free-apis">Free APIs</a>
</p>

---

## 🎯 What's New in v2.0

| Feature | Description |
|---------|-------------|
| 🌐 **Web Version** | Full-featured web interface |
| 📦 **Batch Processing** | Queue and process multiple videos |
| 📝 **Script Writer** | AI-powered script generation |
| 🐳 **Docker Support** | One-command deployment |
| 📊 **Progress Tracking** | Real-time generation status |
| 🎭 **8 Video Styles** | Cinematic, Anime, Realistic & more |
| 🎤 **50+ Languages** | Voice synthesis worldwide |
| 💾 **Project Management** | Save and organize your work |

---

## ✨ Features

### Core Features
- 🎬 **Text-to-Video Generation** - Transform prompts into stunning videos
- 🎤 **Voice Synthesis** - Professional voice overs in 50+ languages
- 🤖 **Multiple AI Models** - SVD, ZeroScope, ModelScope, Stable Video
- 🎨 **Video Styles** - Cinematic, Anime, Realistic, Abstract, 3D Cartoon, Noir, Vintage
- 📺 **Quality Options** - 480p, 720p, 1080p, 2K, 4K
- ⏱️ **Duration Control** - 1 to 60 seconds
- 📐 **Aspect Ratios** - 16:9, 9:16, 1:1, 4:5, 21:9

### Advanced Features
- 📝 **Script Auto-Generation** - AI-powered script writer
- 📦 **Batch Processing** - Generate multiple videos at once
- 🎵 **Background Music** - Add ambient or cinematic tracks
- ✨ **Visual Effects** - Transitions, filters, color grading
- 💾 **Project Management** - Save, load, organize projects
- 📱 **Export Presets** - Optimized for YouTube, TikTok, Instagram

### Deployment Options
- 🖥️ **Desktop App** - Full GUI for Windows, Mac, Linux
- 🌐 **Web App** - Flask-based web interface
- 🐳 **Docker** - Containerized deployment
- ☁️ **Cloud Ready** - Deploy to any cloud platform

---

## 🚀 Quick Start

### Option 1: Desktop App

```bash
# Windows
run.bat

# Linux/Mac
chmod +x run.sh
./run.sh

# Or directly
python src/video_agent_full.py    # Full version
python src/video_agent_demo.py    # Demo version
```

### Option 2: Web Version

```bash
# Install dependencies
pip install -r requirements.txt

# Run web app
python -m web.app

# Open browser: http://localhost:5000
```

### Option 3: Docker

```bash
# Build and run
docker-compose up

# GPU version (requires NVIDIA GPU)
docker-compose --profile gpu up

# Open browser: http://localhost:5000
```

---

## 📁 Project Structure

```
ai-video-generator/
├── src/                        # Source Code
│   ├── video_agent_full.py     # Desktop App (Full)
│   ├── video_agent_demo.py     # Desktop App (Demo)
│   ├── ai_video_engine.py      # AI Video Engine
│   ├── voice_engine.py         # Voice Synthesis
│   ├── video_processor.py      # Video Processing
│   ├── script_writer.py        # Script Generator
│   ├── batch_processor.py      # Batch Queue
│   └── config.py               # Configuration
│
├── web/                        # Web Version
│   ├── app.py                  # Flask App
│   └── templates/
│       └── index.html          # Web Interface
│
├── docs/                       # Documentation
│   ├── INSTALLATION.md
│   ├── USAGE.md
│   └── API.md
│
├── tests/                      # Test Suite
│   └── test_video_generator.py
│
├── .github/                    # GitHub Config
│   ├── workflows/
│   └── ISSUE_TEMPLATE/
│
├── Dockerfile                  # Docker
├── Dockerfile.gpu             # GPU Docker
├── docker-compose.yml         # Docker Compose
├── requirements.txt           # Dependencies
├── run.sh                     # Linux/Mac Launcher
├── run.bat                    # Windows Launcher
├── SETUP.py                   # Auto Setup
└── README.md                  # This file
```

---

## 🌐 Web Version Features

![Web Interface Preview](assets/web-preview.png)

### Web Interface Includes:
- 🎬 **Create Tab** - Generate videos with full settings
- 📦 **Batch Tab** - Queue multiple video generations
- 📋 **Templates Tab** - Pre-built prompt templates
- 📊 **Real-time Progress** - Live generation status
- 📥 **Download** - Export generated videos
- 📱 **Responsive** - Works on desktop and mobile

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/generate` | POST | Generate video |
| `/api/status/<id>` | GET | Get generation status |
| `/api/result/<id>` | GET | Get result |
| `/api/script/generate` | POST | Generate script |
| `/api/batch/*` | POST/GET | Batch operations |
| `/api/models` | GET | List AI models |
| `/api/voices` | GET | List voices |
| `/api/languages` | GET | List languages |
| `/api/styles` | GET | List video styles |

---

## 🐳 Docker Deployment

### Quick Deploy

```bash
# Clone repository
git clone https://github.com/yourusername/ai-video-generator.git
cd ai-video-generator

# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### GPU Deployment

```bash
# Requires NVIDIA GPU and nvidia-container-toolkit
docker-compose --profile gpu up -d
```

### Environment Variables

```yaml
environment:
  - FLASK_APP=web/app.py
  - FLASK_ENV=production
  - PYTHONUNBUFFERED=1
```

---

## 📦 Batch Processing

### Python API

```python
from src.batch_processor import create_batch_processor

# Create processor
processor = create_batch_processor()

# Add jobs
for i in range(10):
    processor.add_job(
        prompt=f"Video {i+1}: Nature scene",
        style='cinematic',
        duration=5
    )

# Start processing
processor.start_processing()

# Export results
processor.export_results('results.json')
```

### REST API

```bash
# Add job
curl -X POST http://localhost:5000/api/batch/add \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Test video", "style": "cinematic"}'

# Start batch
curl -X POST http://localhost:5000/api/batch/start

# Get status
curl http://localhost:5000/api/batch/status
```

---

## 📝 Script Writer

### Generate Script

```python
from src.script_writer import create_script_writer

writer = create_script_writer()

result = writer.generate_script(
    prompt="A documentary about space exploration",
    script_type='narrative',
    tone='professional',
    duration=60
)

print(result['script'])  # Full script
print(result['scenes'])  # Scene breakdown
```

### Script Types

| Type | Use Case |
|------|----------|
| narrative | Story-driven content |
| dialogue | Conversation-based |
| voiceover | Narration style |
| story | Full story arc |
| commercial | Promotional |
| tutorial | Educational |

---

## 🆓 Free APIs

| API | Purpose | Free Tier |
|-----|---------|-----------|
| gTTS | Voice | ✅ Unlimited |
| Replicate | AI Video | ✅ 100 credits/mo |
| ElevenLabs | Premium Voice | ✅ 10K chars/mo |
| Ollama | Local AI | ✅ 100% Free |

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_video_generator.py::TestAIVideoEngine -v

# With coverage
pytest tests/ --cov=src --cov-report=html
```

---

## 📊 System Requirements

### Minimum
- Python 3.8+
- 4GB RAM
- 2GB Storage
- FFmpeg

### Recommended
- Python 3.10+
- 8GB RAM
- 10GB Storage
- NVIDIA GPU (for faster AI)
- FFmpeg

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

---

## 📜 License

MIT License - See [LICENSE](LICENSE) file.

---

## 🙏 Acknowledgments

- [Replicate](https://replicate.com) - AI Model Hosting
- [Google](https://google.com) - gTTS Service
- [ElevenLabs](https://elevenlabs.io) - Voice Synthesis
- [MoviePy](https://zulko.github.io/moviepy/) - Video Processing
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) - UI Framework
- [Flask](https://flask.palletsprojects.com/) - Web Framework

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/fxbillionclub">Arun Varma </a>
</p>

<p align="center">
  ⭐ Star this repo if you find it useful!
</p>
