#!/usr/bin/env python3
"""
⚙️ AI Video Generator - Auto Setup Script
Automatically installs all required dependencies.
"""

import os
import sys
import subprocess
import platform

def print_banner():
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║      🎬 AI VIDEO GENERATOR - UNLIMITED EDITION 🎬           ║
    ║                                                              ║
    ║              Automatic Setup & Installation                  ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def print_status(message, status="info"):
    statuses = {
        "ok": "✅",
        "error": "❌",
        "warning": "⚠️",
        "info": "📌",
        "success": "✅",
        "downloading": "📥"
    }
    icon = statuses.get(status, "📌")
    print(f"   {icon} {message}")

def check_python():
    """Check Python version"""
    print_status("Checking Python version...", "info")
    version = sys.version_info
    version_str = f"Python {version.major}.{version.minor}.{version.micro}"
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_status(f"{version_str} - Too old! Need 3.8+", "error")
        return False
    
    print_status(f"{version_str} - OK", "ok")
    return True

def check_pip():
    """Check pip"""
    print_status("Checking pip...", "info")
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                             capture_output=True, text=True)
        if result.returncode == 0:
            print_status("pip is available", "ok")
            return True
    except:
        pass
    print_status("pip not found, will install...", "warning")
    return False

def install_pip():
    """Install pip if needed"""
    print_status("Installing pip...", "downloading")
    try:
        subprocess.run([sys.executable, "-m", "ensurepip", "--upgrade"], 
                      capture_output=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
                      capture_output=True)
        print_status("pip installed successfully", "ok")
        return True
    except Exception as e:
        print_status(f"Failed to install pip: {e}", "error")
        return False

def check_ffmpeg():
    """Check if FFmpeg is installed"""
    print_status("Checking FFmpeg...", "info")
    try:
        result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
        if result.returncode == 0:
            print_status("FFmpeg is installed", "ok")
            return True
    except FileNotFoundError:
        pass
    
    print_status("FFmpeg not found", "warning")
    return False

def install_ffmpeg():
    """Install FFmpeg based on OS"""
    system = platform.system().lower()
    print_status(f"Installing FFmpeg for {system}...", "downloading")
    
    try:
        if system == "linux":
            if os.path.exists("/etc/debian_version"):  # Debian/Ubuntu
                print_status("Using apt to install ffmpeg...", "info")
                subprocess.run(["sudo", "apt", "update"], capture_output=True)
                subprocess.run(["sudo", "apt", "install", "-y", "ffmpeg"], capture_output=True)
            elif os.path.exists("/etc/redhat-release"):  # Fedora/RHEL
                print_status("Using dnf to install ffmpeg...", "info")
                subprocess.run(["sudo", "dnf", "install", "-y", "ffmpeg"], capture_output=True)
            elif os.path.exists("/etc/arch-release"):  # Arch
                print_status("Using pacman to install ffmpeg...", "info")
                subprocess.run(["sudo", "pacman", "-S", "--noconfirm", "ffmpeg"], capture_output=True)
            print_status("FFmpeg installed (Linux)", "ok")
            return True
            
        elif system == "darwin":  # macOS
            if subprocess.run(["which", "brew"], capture_output=True).returncode == 0:
                print_status("Using Homebrew to install ffmpeg...", "info")
                subprocess.run(["brew", "install", "ffmpeg"], capture_output=True)
                print_status("FFmpeg installed (macOS)", "ok")
                return True
            else:
                print_status("Homebrew not found, install it from https://brew.sh", "warning")
                return False
                
        elif system == "windows":
            print_status("Windows detected - please install FFmpeg manually:", "warning")
            print_status("  Option 1: Download from https://ffmpeg.org/download.html", "info")
            print_status("  Option 2: Run 'winget install ffmpeg' in PowerShell", "info")
            print_status("  Option 3: Use Chocolatey: 'choco install ffmpeg'", "info")
            return False
            
    except Exception as e:
        print_status(f"Failed to install FFmpeg: {e}", "error")
        return False

def install_packages():
    """Install required Python packages"""
    print_status("Installing Python packages...", "downloading")
    
    packages = [
        "customtkinter>=5.2.0",
        "Pillow>=10.0.0",
        "moviepy>=1.0.3",
        "gTTS>=2.3.0",
        "pygame>=2.5.0",
        "requests>=2.31.0",
        "numpy>=1.24.0"
    ]
    
    success_count = 0
    fail_count = 0
    
    for package in packages:
        package_name = package.split('>=')[0]
        try:
            print_status(f"Installing {package_name}...", "downloading")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", package, "--quiet"],
                capture_output=True
            )
            if result.returncode == 0:
                print_status(f"{package_name} installed", "ok")
                success_count += 1
            else:
                print_status(f"Failed to install {package_name}", "warning")
                fail_count += 1
        except Exception as e:
            print_status(f"Error installing {package_name}: {e}", "error")
            fail_count += 1
    
    print_status(f"Packages: {success_count} successful, {fail_count} failed", 
                "ok" if fail_count == 0 else "warning")
    return success_count > 0

def create_directories():
    """Create necessary directories"""
    print_status("Creating directories...", "info")
    
    dirs = ["src", "output", "projects", "exports", "temp", "cache", "assets", "docs"]
    
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
    
    # Create gitkeep files
    for dir_name in ["output", "projects", "exports"]:
        gitkeep = os.path.join(dir_name, ".gitkeep")
        if not os.path.exists(gitkeep):
            with open(gitkeep, 'w') as f:
                f.write("")
    
    print_status("Directories created successfully", "ok")

def check_installation():
    """Verify installation"""
    print_status("Verifying installation...", "info")
    
    modules = {
        'customtkinter': 'CustomTkinter (UI)',
        'PIL': 'Pillow (Image)',
        'moviepy': 'MoviePy (Video)',
        'gtts': 'gTTS (Voice)',
        'pygame': 'Pygame (Audio)',
        'requests': 'Requests (HTTP)'
    }
    
    all_ok = True
    for module, name in modules.items():
        try:
            __import__(module)
            print_status(f"{name} - OK", "ok")
        except ImportError:
            print_status(f"{name} - Not installed", "error")
            all_ok = False
    
    return all_ok

def print_completion_message():
    """Print completion message"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║                    ✅ SETUP COMPLETE!                       ║
    ║                                                              ║
    ╠══════════════════════════════════════════════════════════════╣
    ║                                                              ║
    ║  To run the application:                                    ║
    ║                                                              ║
    ║  Windows:                                                    ║
    ║    Double-click 'run.bat' OR                                 ║
    ║    Run: python src/video_agent_full.py                       ║
    ║                                                              ║
    ║  Linux/Mac:                                                  ║
    ║    Run: chmod +x run.sh && ./run.sh OR                       ║
    ║    Run: python3 src/video_agent_full.py                      ║
    ║                                                              ║
    ╠══════════════════════════════════════════════════════════════╣
    ║                                                              ║
    ║  Next Steps:                                                 ║
    ║  1. Get free API keys (optional):                           ║
    ║     - Replicate: https://replicate.com                       ║
    ║     - ElevenLabs: https://elevenlabs.io                     ║
    ║                                                              ║
    ║  2. For local models (no API needed):                       ║
    ║     - Install Ollama: https://ollama.com                     ║
    ║                                                              ║
    ║  3. Start creating AI videos!                               ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def main():
    print_banner()
    
    print("\n" + "="*60)
    print("  STARTING AUTOMATIC SETUP")
    print("="*60 + "\n")
    
    # Step 1: Check Python
    if not check_python():
        print("\n❌ Python 3.8+ is required. Please update Python.")
        sys.exit(1)
    
    # Step 2: Check/Install pip
    if not check_pip():
        install_pip()
    
    # Step 3: Check FFmpeg
    if not check_ffmpeg():
        print("\n" + "="*60)
        print("  FFmpeg Installation Required")
        print("="*60)
        response = input("\nWould you like to try installing FFmpeg? (y/n): ").lower().strip()
        if response == 'y':
            install_ffmpeg()
        else:
            print_status("Skipping FFmpeg installation", "warning")
            print_status("Video processing may not work without FFmpeg", "warning")
    
    # Step 4: Install Python packages
    print("\n" + "="*60)
    print("  INSTALLING PYTHON PACKAGES")
    print("="*60 + "\n")
    
    install_packages()
    
    # Step 5: Create directories
    print("\n" + "="*60)
    print("  CREATING DIRECTORIES")
    print("="*60 + "\n")
    
    create_directories()
    
    # Step 6: Verify installation
    print("\n" + "="*60)
    print("  VERIFYING INSTALLATION")
    print("="*60 + "\n")
    
    check_installation()
    
    # Completion
    print_completion_message()
    
    # Ask to run
    print("\n")
    response = input("Would you like to run the application now? (y/n): ").lower().strip()
    
    if response == 'y':
        print("\n🚀 Starting application...\n")
        try:
            from src.video_agent_full import main
            main()
        except Exception as e:
            print(f"\n❌ Error starting application: {e}")
            print("\nTry running manually:")
            print("  python src/video_agent_full.py")

if __name__ == "__main__":
    main()
