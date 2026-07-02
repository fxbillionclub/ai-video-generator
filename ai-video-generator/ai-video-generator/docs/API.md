# 🔑 API Configuration Guide

Complete guide to setting up API keys for AI Video Generator.

## Overview

The application works **without any API keys** using free alternatives. However, adding API keys enables:

| Feature | Free (No Key) | With API Key |
|---------|--------------|--------------|
| Video Generation | Demo/GIF only | Full AI video |
| Voice Quality | Basic (gTTS) | Premium voices |
| Generation Speed | Limited | Faster |
| Video Duration | 5 seconds | Up to 60 seconds |

---

## Getting API Keys

### 1. Replicate (Recommended)

Replicate hosts AI models for video generation.

**Steps:**

1. Visit [replicate.com](https://replicate.com)
2. Click "Sign Up"
3. Create account with email or GitHub
4. Verify your email
5. Go to Dashboard → API Tokens
6. Click "Create Token"
7. Copy the token

**Free Tier:**
- 100 credits free
- ~20 video generations
- No credit card required

**Cost:**
- ~4 credits per 5-second video
- Additional credits: $0.01/credit

### 2. ElevenLabs (Voice)

Premium text-to-speech with natural voices.

**Steps:**

1. Visit [elevenlabs.io](https://elevenlabs.io)
2. Click "Get Started"
3. Sign up with email
4. Verify email
5. Go to Profile → API Key
6. Copy your API key

**Free Tier:**
- 10,000 characters/month
- 3 premium voices
- Character limit: 5,000 per request

**Cost:**
- Starter: $5/month for 30,000 chars
- Pro: $22/month for 100,000 chars

### 3. Stability AI (Optional)

Alternative for image-to-video generation.

**Steps:**

1. Visit [stability.ai](https://stability.ai)
2. Sign up
3. Go to DreamStudio
4. API Keys → Create API Key
5. Copy the key

**Free Tier:**
- 25 credits
- Limited models

### 4. OpenAI (Optional)

For advanced script generation.

**Steps:**

1. Visit [openai.com](https://openai.com)
2. Sign up or log in
3. Go to API → API Keys
4. Create new secret key
5. Copy and save securely

**Free Tier:**
- $5 free credits for new users
- Pay as you go after

---

## Adding API Keys to App

### Method 1: In-App

1. Launch the application
2. Go to **🔑 API** tab
3. Enter your API key
4. Click "Save"
5. Key stored securely in config

### Method 2: Config File

Edit `config.json`:

```json
{
  "api_keys": {
    "replicate": "r8_xxxxxxxxxxxxxxxxxxxx",
    "elevenlabs": "xxxxxxxxxxxxxxxxxxxx",
    "stability": "sk-xxxxxxxxxxxx",
    "openai": "sk-xxxxxxxxxxxx"
  }
}
```

### Method 3: Environment Variable

```bash
# Linux/Mac
export REPLICATE_API_TOKEN="r8_xxxx"
export ELEVENLABS_API_KEY="xxxx"

# Windows (CMD)
set REPLICATE_API_TOKEN=r8_xxxx

# Windows (PowerShell)
$env:REPLICATE_API_TOKEN="r8_xxxx"
```

---

## Free Alternatives

### Video Generation

| Provider | Model | Free? | Quality |
|----------|-------|-------|---------|
| gTTS Demo | N/A | ✅ | Basic |
| Ollama | Stable Diffusion | ✅ | Good |
| HuggingFace | Various | ✅ | Good |

**Using Ollama (100% Free):**

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Download models
ollama pull llama2
ollama pull stable-diffusion
ollama pull stable-video

# Run in app with local mode enabled
```

### Voice Synthesis

| Provider | Quality | Free? |
|----------|---------|-------|
| gTTS | Basic | ✅ Yes |
| espeak | Basic | ✅ Yes |
| Coqui | Good | ✅ Yes |
| ElevenLabs | Premium | ❌ No |

**Using gTTS (Default):**
- Enabled by default
- No API key needed
- 50+ languages
- Internet required

### Image Generation

| Provider | Quality | Free? |
|----------|---------|-------|
| Stable Diffusion | Good | ✅ Yes |
| DALL-E | Excellent | ❌ No |
| Midjourney | Excellent | ❌ No |

---

## API Usage Tips

### Managing Credits

1. **Replicate:**
   - Monitor usage at replicate.com/dashboard
   - Set up usage alerts
   - Start with small videos to test

2. **ElevenLabs:**
   - Track character usage
   - Optimize script length
   - Reuse voice settings

### Optimizing Costs

1. **Use free tiers first:**
   - Generate small test videos
   - Verify quality before paying

2. **Batch similar requests:**
   - Same style = consistent settings
   - Reduces API calls

3. **Cache results:**
   - Save generated videos
   - Reuse with modifications

4. **Use local models when possible:**
   - Ollama for offline work
   - No per-generation costs

### Security Best Practices

1. **Never share API keys:**
   - Keep private
   - Don't commit to git
   - Rotate if compromised

2. **Use environment variables:**
   - More secure than files
   - Easy to manage

3. **Set usage limits:**
   - Replicate: Set spending cap
   - ElevenLabs: Monitor usage

4. **Review logs:**
   - Check for unauthorized access
   - Monitor usage patterns

---

## Troubleshooting

### "Invalid API Key"

1. Check key is copied correctly
2. Remove extra spaces
3. Verify key is active in dashboard
4. Generate new key if needed

### "Rate Limit Exceeded"

1. Wait and retry later
2. Upgrade plan for higher limits
3. Use alternative provider

### "Insufficient Credits"

1. Purchase additional credits
2. Wait for monthly allocation
3. Use free alternatives

### "API Connection Failed"

1. Check internet connection
2. Verify API endpoint
3. Check firewall/proxy settings
4. Try again later

---

## API Response Codes

### Replicate

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 201 | Prediction created |
| 400 | Bad request |
| 401 | Unauthorized |
| 402 | Payment required |
| 429 | Rate limited |
| 500 | Server error |

### ElevenLabs

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 400 | Invalid request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 429 | Rate limited |
| 500 | Server error |

---

## Example Code

### Using API Directly

```python
import requests

# Replicate
response = requests.post(
    'https://api.replicate.com/v1/predictions',
    headers={'Authorization': f'Token {API_KEY}'},
    json={'version': 'model_id', 'input': {...}}
)

# ElevenLabs
response = requests.post(
    f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}',
    headers={'xi-api-key': API_KEY},
    json={'text': 'Hello world'}
)
```

### Configuration in Code

```python
from src.config import Config

config = Config()
config.set_api_key('replicate', 'r8_xxxxx')
config.set_api_key('elevenlabs', 'xxxxx')
config.save()
```

---

## Rate Limits

| Provider | Free Tier | Paid Tier |
|----------|-----------|-----------|
| Replicate | 20 concurrent | 50 concurrent |
| ElevenLabs | 100 req/min | 500 req/min |
| Stability | 10 req/min | 100 req/min |
| OpenAI | 60 req/min | 3000 req/min |

---

## Support

- **Replicate:** replicate.com/docs
- **ElevenLabs:** elevenlabs.io/docs
- **Stability:** platform.stability.ai/docs
- **OpenAI:** platform.openai.com/docs

---

## Summary

| Key | Required? | Get From | Monthly Cost |
|-----|-----------|----------|-------------|
| Replicate | Optional | replicate.com | Free tier available |
| ElevenLabs | Optional | elevenlabs.io | Free tier available |
| Stability | Optional | stability.ai | Free tier available |
| OpenAI | Optional | openai.com | Free credits |

**Recommendation:** Start with Replicate + gTTS for best free experience.
