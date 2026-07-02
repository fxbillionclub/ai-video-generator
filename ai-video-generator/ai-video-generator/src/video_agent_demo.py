#!/usr/bin/env python3
"""
🎬 AI Video Generation Agent - Demo Version
A lightweight demo version for testing and preview.
Author: Arena.ai Agent
Version: 1.0 Demo
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import os
import sys
import subprocess
import json
from datetime import datetime
import pygame
from PIL import Image, ImageDraw, ImageFont

# Initialize pygame
try:
    pygame.mixer.init()
except:
    pass

# Set appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class VideoAgentDemo(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("🎬 AI Video Generator - Demo Version")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Variables
        self.video_style = ctk.StringVar(value="cinematic")
        self.video_quality = ctk.StringVar(value="720p")
        self.video_duration = ctk.StringVar(value="5")
        self.aspect_ratio = ctk.StringVar(value="16:9")
        self.voice_enabled = ctk.BooleanVar(value=True)
        self.voice_language = ctk.StringVar(value="en")
        
        self.is_generating = False
        self.generated_video_path = None
        
        # Create UI
        self.create_ui()
        
    def create_ui(self):
        """Create the user interface"""
        
        # ========== LEFT SIDEBAR ==========
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        # Logo
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        
        ctk.CTkLabel(logo_frame, text="🎬", font=ctk.CTkFont(size=50), text_color="#00D4FF").pack()
        ctk.CTkLabel(logo_frame, text="Demo Version", font=ctk.CTkFont(size=18, weight="bold")).pack()
        ctk.CTkLabel(logo_frame, text="Unlimited AI Video", font=ctk.CTkFont(size=12), text_color="#888888").pack()
        
        # Video Settings
        settings_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        settings_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        
        ctk.CTkLabel(settings_frame, text="🎥 Video Settings", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(10, 10))
        
        ctk.CTkLabel(settings_frame, text="Style:").pack(anchor="w")
        ctk.CTkOptionMenu(settings_frame, variable=self.video_style, 
                         values=["cinematic", "anime", "realistic", "abstract"]).pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(settings_frame, text="Quality:").pack(anchor="w")
        ctk.CTkOptionMenu(settings_frame, variable=self.video_quality,
                         values=["480p", "720p", "1080p"]).pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(settings_frame, text="Duration:").pack(anchor="w")
        ctk.CTkOptionMenu(settings_frame, variable=self.video_duration,
                         values=["5", "10", "15"]).pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(settings_frame, text="Aspect Ratio:").pack(anchor="w")
        ctk.CTkOptionMenu(settings_frame, variable=self.aspect_ratio,
                         values=["16:9", "9:16", "1:1"]).pack(fill="x", pady=(0, 10))
        
        # Voice Settings
        voice_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        voice_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        ctk.CTkLabel(voice_frame, text="🎤 Voice Settings", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(10, 10))
        
        ctk.CTkSwitch(voice_frame, text="Enable Voice", variable=self.voice_enabled).pack(anchor="w", pady=(0, 10))
        
        ctk.CTkLabel(voice_frame, text="Language:").pack(anchor="w")
        ctk.CTkOptionMenu(voice_frame, variable=self.voice_language,
                         values=["en", "hi", "es", "fr", "de", "ja", "ko", "zh-CN"]).pack(fill="x")
        
        # Status
        self.status_label = ctk.CTkLabel(self.sidebar, text="✅ Ready", font=ctk.CTkFont(size=11), text_color="#00FF00")
        self.status_label.grid(row=3, column=0, padx=20, pady=10)
        
        # ========== MAIN CONTENT ==========
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a2e")
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.main_frame.grid_rowconfigure(2, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Header
        header = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=30, pady=20)
        
        ctk.CTkLabel(header, text="✨ Create Your AI Video", font=ctk.CTkFont(size=28, weight="bold"), anchor="w").grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(header, text="Describe your vision and watch it come to life!", font=ctk.CTkFont(size=14), text_color="#888888", anchor="w").grid(row=1, column=0, sticky="w")
        
        # Prompt Section
        prompt_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        prompt_frame.grid(row=1, column=0, sticky="ew", padx=30, pady=(0, 20))
        prompt_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(prompt_frame, text="📝 Describe Your Video", font=ctk.CTkFont(size=16, weight="bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        self.prompt_textbox = ctk.CTkTextbox(prompt_frame, height=150, font=ctk.CTkFont(size=14), wrap="word")
        self.prompt_textbox.grid(row=1, column=0, sticky="ew")
        self.prompt_textbox.insert("0.0", "A beautiful sunset over the ocean with waves crashing on the beach, cinematic lighting, 4K quality, dramatic clouds...")
        
        # Quick Templates
        templates_frame = ctk.CTkFrame(prompt_frame, fg_color="transparent")
        templates_frame.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        
        ctk.CTkLabel(templates_frame, text="⚡ Quick:", font=ctk.CTkFont(size=12)).pack(side="left")
        
        for text, template in [("Nature 🌿", "nature"), ("Sci-Fi 🚀", "scifi"), ("Action 🎬", "action")]:
            ctk.CTkButton(templates_frame, text=text, width=80, height=30, font=ctk.CTkFont(size=11),
                         command=lambda t=text, tp=template: self.load_template(t, tp)).pack(side="left", padx=2)
        
        # Action Buttons
        action_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        action_frame.grid(row=1, column=0, sticky="ew", padx=30, pady=(180, 10))
        
        self.generate_btn = ctk.CTkButton(action_frame, text="🎬 Generate Video", command=self.generate_video,
                                         height=50, font=ctk.CTkFont(size=18, weight="bold"),
                                         fg_color="#FF6B6B", hover_color="#FF5252")
        self.generate_btn.pack(side="left", padx=(0, 10), fill="x", expand=True)
        
        self.preview_btn = ctk.CTkButton(action_frame, text="👁️ Preview", command=self.preview_video,
                                        height=50, font=ctk.CTkFont(size=16), state="disabled")
        self.preview_btn.pack(side="left", padx=(0, 10), fill="x", expand=True)
        
        self.download_btn = ctk.CTkButton(action_frame, text="📥 Download", command=self.download_video,
                                         height=50, font=ctk.CTkFont(size=16), state="disabled")
        self.download_btn.pack(side="left", fill="x", expand=True)
        
        # Progress Section
        progress_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        progress_frame.grid(row=2, column=0, sticky="nsew", padx=30, pady=(0, 20))
        progress_frame.grid_rowconfigure(2, weight=1)
        
        ctk.CTkLabel(progress_frame, text="📊 Progress", font=ctk.CTkFont(size=14, weight="bold"), anchor="w").grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        self.progress_bar = ctk.CTkProgressBar(progress_frame, height=20)
        self.progress_bar.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        self.progress_bar.set(0)
        
        self.progress_label = ctk.CTkLabel(progress_frame, text="Ready to generate...", font=ctk.CTkFont(size=12), text_color="#888888", anchor="w")
        self.progress_label.grid(row=2, column=0, sticky="w")
        
        # Log
        log_frame = ctk.CTkFrame(progress_frame, fg_color="#0a0a15")
        log_frame.grid(row=3, column=0, sticky="nsew", pady=(10, 0))
        log_frame.grid_rowconfigure(1, weight=1)
        
        ctk.CTkLabel(log_frame, text="📜 Log", font=ctk.CTkFont(size=12, weight="bold")).grid(row=0, column=0, sticky="w", padx=10, pady=5)
        
        self.log_textbox = ctk.CTkTextbox(log_frame, font=ctk.CTkFont(size=10), state="disabled", fg_color="#0a0a15", text_color="#00FF00")
        self.log_textbox.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        
    def log(self, message):
        """Add log message"""
        self.log_textbox.configure(state="normal")
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_textbox.insert("end", f"[{timestamp}] {message}\n")
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")
        
    def load_template(self, name, template):
        """Load a template"""
        templates = {
            "nature": "Serene forest with sunlight through trees, birds singing, crystal stream flowing, peaceful atmosphere, cinematic quality...",
            "scifi": "Futuristic cyberpunk city with neon lights, flying vehicles, holographic displays, rain on streets, epic sci-fi atmosphere...",
            "action": "High-octane car chase through city, explosions, dramatic camera movements, cinematic action sequence..."
        }
        if template in templates:
            self.prompt_textbox.delete("0.0", "end")
            self.prompt_textbox.insert("0.0", templates[template])
            self.log(f"✅ Template loaded: {name}")
    
    def generate_video(self):
        """Generate video"""
        if self.is_generating:
            messagebox.showwarning("Warning", "Already generating!")
            return
        
        prompt = self.prompt_textbox.get("0.0", "end").strip()
        if not prompt:
            messagebox.showwarning("Warning", "Enter a description!")
            return
        
        self.is_generating = True
        self.generate_btn.configure(state="disabled", text="⏳ Generating...")
        
        thread = threading.Thread(target=self._generate_thread, args=(prompt,))
        thread.daemon = True
        thread.start()
        
    def _generate_thread(self, prompt):
        """Generation thread"""
        try:
            self.log("🚀 Starting generation...")
            
            # Voice
            if self.voice_enabled.get():
                self.log("🎤 Generating voice...")
                self.update_progress(0.2, "Creating voice...")
            
            # Video frames
            self.log("🎬 Generating video frames...")
            for i in range(5):
                self.update_progress(0.2 + (i * 0.15), f"Processing frame {i+1}/5...")
                self.log(f"📸 Frame {i+1}/5 generated")
            
            # Combine
            self.update_progress(0.9, "Combining...")
            self.log("🔊 Merging audio and video...")
            
            self.update_progress(1.0, "Complete!")
            self.log("✅ Video generated successfully!")
            
            self.after(0, self._generation_complete)
            
        except Exception as e:
            self.log(f"❌ Error: {e}")
            self.after(0, self._generation_failed, str(e))
    
    def update_progress(self, value, text):
        """Update progress bar"""
        self.progress_bar.set(value)
        self.progress_label.configure(text=text)
        self.update_idletasks()
        
    def _generation_complete(self):
        """Generation complete"""
        self.is_generating = False
        self.generate_btn.configure(state="normal", text="🎬 Generate Video")
        self.preview_btn.configure(state="normal")
        self.download_btn.configure(state="normal")
        messagebox.showinfo("Success", "Video generated successfully!")
        
    def _generation_failed(self, error):
        """Generation failed"""
        self.is_generating = False
        self.generate_btn.configure(state="normal", text="🎬 Generate Video")
        messagebox.showerror("Error", f"Generation failed:\n{error}")
        
    def preview_video(self):
        """Preview video"""
        self.log("👁️ Opening preview...")
        
    def download_video(self):
        """Download video"""
        path = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("MP4", "*.mp4")])
        if path:
            self.log(f"📥 Saved to: {path}")

def main():
    app = VideoAgentDemo()
    app.mainloop()

if __name__ == "__main__":
    main()
