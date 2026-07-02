#!/bin/bash
# ===============================================
# AI Video Generator - Linux/Mac Launcher
# ===============================================

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Banner
echo ""
echo -e "${BLUE}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                                                              ║${NC}"
echo -e "${BLUE}║         🎬 AI VIDEO GENERATOR - UNLIMITED EDITION 🎬       ║${NC}"
echo -e "${BLUE}║                                                              ║${NC}"
echo -e "${BLUE}║              Desktop Application Launcher                    ║${NC}"
echo -e "${BLUE}║                                                              ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check Python
echo -e "${YELLOW}🔍 Checking Python...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 not found!${NC}"
    echo "Please install Python 3.8 or higher"
    echo "Download: https://www.python.org/downloads/"
    exit 1
fi
echo -e "${GREEN}✅ Python found: $(python3 --version)${NC}"

# Check pip
echo ""
echo -e "${YELLOW}🔍 Checking pip...${NC}"
if ! python3 -m pip --version &> /dev/null; then
    echo -e "${YELLOW}📦 Installing pip...${NC}"
    python3 -m ensurepip --upgrade
fi
echo -e "${GREEN}✅ pip is available${NC}"

# Install dependencies
echo ""
echo -e "${YELLOW}📦 Installing dependencies...${NC}"
pip3 install -q customtkinter Pillow moviepy gTTS pygame requests numpy 2>/dev/null

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Dependencies installed successfully${NC}"
else
    echo -e "${YELLOW}⚠️  Some dependencies may need manual installation${NC}"
    echo "Run: pip3 install -r requirements.txt"
fi

# Check FFmpeg
echo ""
echo -e "${YELLOW}🔍 Checking FFmpeg...${NC}"
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✅ FFmpeg found${NC}"
else
    echo -e "${RED}⚠️  FFmpeg not found${NC}"
    echo "Install FFmpeg:"
    echo "  Ubuntu/Debian: sudo apt install ffmpeg"
    echo "  Mac: brew install ffmpeg"
    echo "  Arch: sudo pacman -S ffmpeg"
    echo ""
    read -p "Continue anyway? (y/n): " continue_anyway
    if [ "$continue_anyway" != "y" ]; then
        exit 1
    fi
fi

# Create directories
echo ""
echo -e "${YELLOW}📁 Creating directories...${NC}"
mkdir -p src output projects exports temp cache
echo -e "${GREEN}✅ Directories created${NC}"

# Menu
echo ""
echo "═══════════════════════════════════════════════════════"
echo "  Select version to run:"
echo "═══════════════════════════════════════════════════════"
echo "  [1] 🎬 Full Version (All Features)"
echo "  [2] 🎬 Demo Version (Lightweight)"
echo "  [3] ⚙️  Setup/Install Only"
echo "  [4] ❌ Exit"
echo "═══════════════════════════════════════════════════════"
echo ""

read -p "Enter your choice (1/2/3/4): " choice

case $choice in
    1)
        echo ""
        echo -e "${GREEN}🚀 Starting Full Version...${NC}"
        echo ""
        cd src 2>/dev/null || true
        python3 video_agent_full.py
        ;;
    2)
        echo ""
        echo -e "${GREEN}🚀 Starting Demo Version...${NC}"
        echo ""
        cd src 2>/dev/null || true
        python3 video_agent_demo.py
        ;;
    3)
        echo ""
        echo -e "${GREEN}⚙️  Running setup...${NC}"
        python3 -m pip install -r requirements.txt
        echo ""
        echo -e "${GREEN}✅ Setup complete!${NC}"
        ;;
    4)
        echo ""
        echo -e "${BLUE}Goodbye! 👋${NC}"
        exit 0
        ;;
    *)
        echo ""
        echo -e "${RED}❌ Invalid choice${NC}"
        exit 1
        ;;
esac

echo ""
echo -e "${BLUE}════════════════════════════════════════════════════════${NC}"
echo -e "${BLUE}  Thank you for using AI Video Generator!${NC}"
echo -e "${BLUE}════════════════════════════════════════════════════════${NC}"
