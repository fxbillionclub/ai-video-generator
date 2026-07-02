# 📖 Usage Guide

Complete guide on how to use AI Video Generator.

## Table of Contents

- [Quick Start](#quick-start)
- [Main Interface](#main-interface)
- [Creating Videos](#creating-videos)
- [Voice Synthesis](#voice-synthesis)
- [Effects & Filters](#effects--filters)
- [Export Options](#export-options)
- [Project Management](#project-management)
- [Tips & Tricks](#tips--tricks)

---

## Quick Start

1. **Launch the app:**
   ```bash
   python src/video_agent_full.py
   ```

2. **Enter a prompt:**
   - Type a description of the video you want
   - Be detailed for better results

3. **Configure settings:**
   - Choose video style
   - Set quality and duration
   - Enable voice if needed

4. **Generate:**
   - Click "🚀 Generate Video"
   - Wait for processing
   - Preview and download

---

## Main Interface

```
┌─────────────────────────────────────────────────────────────────┐
│  🎬 AI VIDEO GENERATOR PRO - Unlimited Edition                 │
├──────────────┬──────────────────────────────────┬───────────────┤
│              │                                  │               │
│  📁 Project  │    ✨ Create Your AI Masterpiece │   🖼️ Preview │
│  🎥 Video    │                                  │               │
│  🎤 Voice    │    📌 Video Title: [________]    │  [Preview    │
│  📝 Script   │                                  │   Area]       │
│  ✨ Effects  │    🎬 Describe Your Video       │               │
│  📤 Export   │    [_________________________]   │  📊 Your     │
│  🔑 API      │    [                          ] │    Stats      │
│              │    [_________________________]  │               │
│              │    [                          ] │  📁 Recent    │
│              │    [_________________________]  │               │
│              │                                  │               │
│  ┌──────────────────────────────────────────┐  │               │
│  │ 🚀 Generate │ 👁️ Preview │ 📥 Download  │  │               │
│  └──────────────────────────────────────────┘  │               │
│              │                                  │               │
│  📊 Progress  │  📜 Process Log                 │               │
│  [████████]   │  [Log messages here...]         │               │
│              │                                  │               │
└──────────────┴──────────────────────────────────┴───────────────┘
```

### Left Panel - Settings Tabs

| Tab | Description |
|-----|-------------|
| 📁 Project | Project management and templates |
| 🎥 Video | Video generation settings |
| 🎤 Voice | Voice synthesis settings |
| 📝 Script | Script generation options |
| ✨ Effects | Visual effects and filters |
| 📤 Export | Export settings and presets |
| 🔑 API | API key configuration |

### Center Panel - Main Workspace

- **Title Input**: Name your video project
- **Prompt Area**: Describe your video
- **Action Buttons**: Generate, preview, download
- **Progress Bar**: Shows generation progress
- **Log Area**: Shows process messages

### Right Panel - Preview & History

- **Preview Area**: Shows generated video
- **Recent Projects**: Quick access to past work
- **Stats**: Usage statistics

---

## Creating Videos

### Step 1: Enter Your Prompt

The prompt is the most important part. A good prompt includes:

| Element | Example |
|---------|---------|
| **Subject** | "A futuristic cityscape" |
| **Action** | "with flying vehicles" |
| **Setting** | "at night during rain" |
| **Atmosphere** | "with neon lights glowing" |
| **Style** | "in cinematic style" |
| **Quality** | "4K, movie quality" |

**Good Prompt Example:**
```
A beautiful sunset over the ocean with waves crashing on the beach, 
golden hour lighting, seagulls flying in the sky, dramatic clouds, 
cinematic color grading, film grain, anamorphic lens flare, 4K quality
```

**Bad Prompt Example:**
```
beach sunset
```

### Step 2: Choose Video Settings

#### AI Model
| Model | Best For | Quality |
|-------|----------|---------|
| SVD | General purpose | Good |
| ZeroScope | Fast generation | Medium |
| ModelScope | Long videos | Good |

#### Video Style
| Style | Description |
|-------|-------------|
| Cinematic | Movie-quality with film grain |
| Realistic | Photorealistic scenes |
| Anime | Japanese animation style |
| 3D Cartoon | Pixar/Disney style |
| Abstract | Artistic visuals |
| Noir | Black and white film |
| Vintage | Retro 70s aesthetic |

#### Quality & Duration
| Setting | Options |
|---------|---------|
| Quality | 480p, 720p, 1080p, 2K, 4K |
| Duration | 1-60 seconds |
| FPS | 24, 30, 60 |
| Aspect Ratio | 16:9, 9:16, 1:1, 4:5, 21:9 |

### Step 3: Add Voice (Optional)

1. Go to **🎤 Voice** tab
2. Enable "Enable Voice Over"
3. Choose language
4. Select voice type (Female/Male/Child)
5. Adjust speed and pitch
6. Click "Test Voice" to preview

### Step 4: Generate

1. Click **🚀 Generate Video**
2. Wait for processing (1-5 minutes)
3. Watch the progress bar
4. Preview the result
5. Download or generate another

---

## Voice Synthesis

### Supported Languages

| Language | Code | Language | Code |
|----------|------|----------|------|
| English | en | Japanese | ja |
| Hindi | hi | Korean | ko |
| Spanish | es | Chinese | zh-CN |
| French | fr | Portuguese | pt |
| German | de | Italian | it |
| Russian | ru | Arabic | ar |

### Voice Providers

1. **gTTS (Free)**
   - No API key needed
   - 50+ languages
   - Basic quality

2. **ElevenLabs (Premium)**
   - API key required
   - Natural voices
   - Voice cloning

### Voice Settings

| Setting | Range | Description |
|---------|-------|-------------|
| Speed | 0.5x - 2.0x | Playback speed |
| Pitch | 0.5 - 2.0 | Voice tone |
| Volume | 0% - 100% | Audio level |

### Background Music

Enable background music in Voice tab:
- **Ambient**: Calm, peaceful
- **Cinematic**: Epic, dramatic
- **Upbeat**: Energetic
- **Dramatic**: Intense
- **Peaceful**: Relaxing
- **Energetic**: High energy

---

## Effects & Filters

### Transitions

| Transition | Description |
|------------|-------------|
| Fade | Smooth fade between scenes |
| Slide | Slides in from side |
| Zoom | Zoom in/out transition |
| Dissolve | Soft crossfade |
| Wipe | Wipe from edge |

### Filters

| Filter | Effect |
|--------|--------|
| Vintage | Retro film look |
| Noir | Black & white |
| Warm | Orange/yellow tones |
| Cool | Blue tones |
| Dramatic | High contrast |
| Vivid | Saturated colors |
| Muted | Desaturated |

### Color Grading

| Preset | Description |
|--------|-------------|
| Cinematic | Professional movie look |
| Teal-Orange | Popular Hollywood style |
| Golden | Warm golden tones |
| Desaturated | Muted colors |
| High Contrast | Bold shadows/highlights |
| Filmic | Movie theater look |

### Advanced Effects

- 🌫️ Film Grain
- ✨ Lens Flare
- 💧 Rain Drops
- ❄️ Snow
- 🌬️ Motion Blur
- 📐 Vignette

---

## Export Options

### Formats

| Format | Best For | Quality |
|--------|----------|---------|
| MP4 | Universal | High |
| WebM | Web/Online | High |
| MOV | Mac/Professional | Highest |
| AVI | Windows | Medium |
| MKV | Flexible | High |

### Quality Presets

| Quality | Bitrate | File Size |
|---------|---------|-----------|
| Low | 5 Mbps | ~25 MB/min |
| Medium | 10 Mbps | ~50 MB/min |
| High | 20 Mbps | ~100 MB/min |
| Ultra | 40 Mbps | ~200 MB/min |

### Social Media Presets

| Platform | Resolution | Aspect |
|----------|------------|--------|
| YouTube | 1920x1080 | 16:9 |
| Instagram Reels | 1080x1920 | 9:16 |
| TikTok | 1080x1920 | 9:16 |
| Twitter/X | 1280x720 | 16:9 |
| LinkedIn | 1920x1080 | 16:9 |

---

## Project Management

### Create New Project

1. Go to **📁 Project** tab
2. Click "New Project"
3. Enter project name
4. Start creating

### Save Project

1. Click "💾 Save Project"
2. Project saved to database
3. Load anytime

### Load Project

1. Click "📂 Load Project"
2. Select from list
3. All settings restored

### Templates

Quick-start templates:

| Template | Use Case |
|----------|----------|
| 🎬 Movie Trailer | Cinematic trailers |
| 📱 Social Media | Short social clips |
| 🎓 Educational | Tutorial videos |
| 🎵 Music Video | Music visualization |
| 📢 Advertisement | Product promos |
| 🎮 Gaming | Gaming content |

---

## Tips & Tricks

### Better Prompts

1. **Be Specific**
   ```
   ❌ "cat video"
   ✅ "fluffy white Persian cat playing with red ball of yarn in sunny garden"
   ```

2. **Include Details**
   - Lighting: "golden hour", "dramatic lighting"
   - Atmosphere: "mysterious", "peaceful"
   - Quality: "4K", "cinematic"

3. **Add Style Keywords**
   - "photorealistic"
   - "cinematic color grading"
   - "film grain"
   - "anamorphic lens flare"

4. **Mention Camera**
   - "aerial view"
   - "drone shot"
   - "close-up"
   - "tracking shot"

### Faster Generation

1. Use lower quality (720p vs 4K)
2. Shorter duration
3. Use simpler styles
4. Batch similar videos

### Voice Optimization

1. Keep text under 500 characters
2. Use punctuation for pauses
3. Test with short text first
4. Adjust speed for clarity

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+N | New Project |
| Ctrl+S | Save Project |
| Ctrl+G | Generate Video |
| Ctrl+P | Preview |
| Ctrl+D | Download |
| Ctrl+L | Clear Log |
| Escape | Cancel Generation |

---

## Common Workflows

### YouTube Shorts

1. Aspect Ratio: **9:16**
2. Duration: **15-60 seconds**
3. Style: **Cinematic**
4. Add voice over
5. Export: **1080p**

### Tutorial Video

1. Aspect Ratio: **16:9**
2. Duration: **30-60 seconds**
3. Style: **Clean/Professional**
4. Add background music
5. Export: **1080p**

### Product Promo

1. Aspect Ratio: **1:1** or **16:9**
2. Duration: **10-30 seconds**
3. Style: **High-end/Cinematic**
4. Add voice + music
5. Export: **1080p**

---

## Next Steps

- Set up API keys for better quality: See [API Setup](API.md)
- Troubleshooting: See [Installation Guide](INSTALLATION.md)
- Report issues on GitHub
