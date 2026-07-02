# Dockerfile for AI Video Generator
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsm6 \
    libxext6 \
    libgl1-mesa-glx \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY src/ ./src/
COPY web/ ./web/
COPY *.py ./
COPY *.md ./
COPY *.txt ./
COPY *.sh ./
COPY *.bat ./

# Create necessary directories
RUN mkdir -p output projects exports temp cache uploads

# Expose port for web version
EXPOSE 5000

# Environment variables
ENV FLASK_APP=web/app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# Default command (web version)
CMD ["python", "-m", "web.app"]

# Alternative commands for different modes:
# Desktop: python src/video_agent_full.py
# Web: python -m web.app
# Setup: python SETUP.py
