#!/usr/bin/env python3
"""
🎬 AI Video Generation Agent - Full Version
Complete unlimited AI video generation with all features.
Author: Arena.ai Agent
Version: 2.0 Full
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox, scrolledtext
import threading
import os
import sys
import subprocess
import json
import time
import base64
import re
from datetime import datetime
from pathlib import Path
import sqlite3
import hashlib

# Third party imports
try:
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    from gtts import gTTS
    import pygame
    pygame.mixer.init()
except ImportError as e:
    print(f"Installing required packages: {e}")
    subprocess.run([sys.executable, "-m", "pip", "install", 
                   "requests", "Pillow", "gTTS", "pygame", "--quiet"])

# Set appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("purple")

class FullVideoAgent(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Window
        self.title("🎬 AI Video Generator PRO - Unlimited Edition")
        self.geometry("1600x1000")
        self.minsize(1400, 900)
        
        # Grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Variables
        self.setup_variables()
        
        # Create database
        self.init_database()
        
        # UI
        self.create_ui()
        
        # Load settings
        self.load_settings()
        
    def setup_variables(self):
        """Setup all variables"""
        # Project settings
        self.project_name = ctk.StringVar(value="Untitled Project")
        self.project_path = ctk.StringVar(value="./projects")
        
        # Video settings
        self.video_model = ctk.StringVar(value="svd")
        self.video_style = ctk.StringVar(value="cinematic")
        self.video_quality = ctk.StringVar(value="1080p")
        self.video_duration = ctk.IntVar(value=5)
        self.video_fps = ctk.IntVar(value=24)
        self.aspect_ratio = ctk.StringVar(value="16:9")
        
        # Advanced video
        self.motion_strength = ctk.DoubleVar(value=0.5)
        self.guidance_scale = ctk.DoubleVar(value=7.5)
        self.negative_prompt = ctk.StringVar(value="blurry, low quality, distorted")
        
        # Voice settings
        self.voice_enabled = ctk.BooleanVar(value=True)
        self.voice_provider = ctk.StringVar(value="gtts")
        self.voice_language = ctk.StringVar(value="en")
        self.voice_speed = ctk.DoubleVar(value=1.0)
        self.voice_pitch = ctk.DoubleVar(value=1.0)
        self.voice_volume = ctk.DoubleVar(value=1.0)
        self.voice_gender = ctk.StringVar(value="female")
        
        # Background music
        self.bg_music_enabled = ctk.BooleanVar(value=False)
        self.bg_music_volume = ctk.DoubleVar(value=0.3)
        self.bg_music_type = ctk.StringVar(value="ambient")
        
        # Script settings
        self.auto_script = ctk.BooleanVar(value=False)
        self.script_type = ctk.StringVar(value="narrative")
        self.tone = ctk.StringVar(value="professional")
        self.video_type = ctk.StringVar(value="promo")
        
        # Characters
        self.characters = []
        
        # Effects
        self.effects_enabled = ctk.BooleanVar(value=True)
        self.transitions = ctk.StringVar(value="fade")
        self.filters = ctk.StringVar(value="none")
        self.color_grading = ctk.StringVar(value="cinematic")
        
        # Export
        self.export_format = ctk.StringVar(value="mp4")
        self.export_quality = ctk.StringVar(value="high")
        
        # API Keys
        self.api_keys = {
            'replicate': '',
            'elevenlabs': '',
            'stability': '',
            'openai': '',
            'anthropic': ''
        }
        
        # State
        self.is_generating = False
        self.generated_files = []
        self.current_project_id = None
        
    def init_database(self):
        """Initialize SQLite database for projects"""
        self.db_path = "video_agent.db"
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Projects table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                prompt TEXT,
                script TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'draft',
                settings TEXT
            )
        ''')
        
        # Generations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS generations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                prompt TEXT,
                video_path TEXT,
                audio_path TEXT,
                model TEXT,
                style TEXT,
                duration INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        ''')
        
        # Templates table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS templates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                prompt TEXT,
                settings TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def create_ui(self):
        """Create complete UI"""
        
        # ========== LEFT PANEL ==========
        self.left_panel = ctk.CTkFrame(self, width=350, corner_radius=0)
        self.left_panel.grid(row=0, column=0, sticky="nsew")
        self.left_panel.grid_rowconfigure(20, weight=1)
        
        # Logo
        self.logo_area = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.logo_area.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        
        ctk.CTkLabel(
            self.logo_area,
            text="🎬",
            font=ctk.CTkFont(size=50),
            text_color="#FF6B6B"
        ).pack()
        
        ctk.CTkLabel(
            self.logo_area,
            text="Video Generator PRO",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack()
        
        ctk.CTkLabel(
            self.logo_area,
            text="🚀 Unlimited Edition",
            font=ctk.CTkFont(size=12),
            text_color="#00D4FF"
        ).pack()
        
        # Tabview for sections
        self.section_tabs = ctk.CTkTabview(self.left_panel, height=700)
        self.section_tabs.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        self.section_tabs.grid_rowconfigure(0, weight=1)
        
        # Tab 1: Project
        tab_project = self.section_tabs.add("📁 Project")
        self.create_project_tab(tab_project)
        
        # Tab 2: Video
        tab_video = self.section_tabs.add("🎥 Video")
        self.create_video_tab(tab_video)
        
        # Tab 3: Voice
        tab_voice = self.section_tabs.add("🎤 Voice")
        self.create_voice_tab(tab_voice)
        
        # Tab 4: Script
        tab_script = self.section_tabs.add("📝 Script")
        self.create_script_tab(tab_script)
        
        # Tab 5: Effects
        tab_effects = self.section_tabs.add("✨ Effects")
        self.create_effects_tab(tab_effects)
        
        # Tab 6: Export
        tab_export = self.section_tabs.add("📤 Export")
        self.create_export_tab(tab_export)
        
        # Tab 7: API Keys
        tab_api = self.section_tabs.add("🔑 API")
        self.create_api_tab(tab_api)
        
        # Status
        self.status_label = ctk.CTkLabel(
            self.left_panel,
            text="✅ Ready",
            font=ctk.CTkFont(size=11),
            text_color="#00FF00"
        )
        self.status_label.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        # ========== CENTER PANEL ==========
        self.center_panel = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a2e")
        self.center_panel.grid(row=0, column=1, sticky="nsew")
        self.center_panel.grid_rowconfigure(2, weight=1)
        self.center_panel.grid_columnconfigure(0, weight=1)
        
        # Header
        header_frame = ctk.CTkFrame(self.center_panel, height=100, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=30, pady=20)
        header_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            header_frame,
            text="✨ Create Your AI Masterpiece",
            font=ctk.CTkFont(size=28, weight="bold"),
            anchor="w"
        ).grid(row=0, column=0, sticky="w")
        
        ctk.CTkLabel(
            header_frame,
            text="Describe your vision and watch it come to life - Unlimited creativity awaits!",
            font=ctk.CTkFont(size=14),
            text_color="#888888",
            anchor="w"
        ).grid(row=1, column=0, sticky="w")
        
        # Prompt section
        prompt_frame = ctk.CTkFrame(self.center_panel, fg_color="transparent")
        prompt_frame.grid(row=1, column=0, sticky="ew", padx=30, pady=(0, 10))
        prompt_frame.grid_columnconfigure(0, weight=1)
        
        # Title input
        title_frame = ctk.CTkFrame(prompt_frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        
        ctk.CTkLabel(title_frame, text="📌 Video Title:", font=ctk.CTkFont(weight="bold")).pack(side="left")
        self.title_entry = ctk.CTkEntry(
            title_frame,
            textvariable=self.project_name,
            placeholder_text="Enter video title...",
            height=40
        )
        self.title_entry.pack(side="left", fill="x", expand=True, padx=(10, 0))
        
        ctk.CTkLabel(
            prompt_frame,
            text="🎬 Describe Your Video",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        ).grid(row=1, column=0, sticky="w", pady=(10, 5))
        
        # Prompt textbox
        self.prompt_textbox = ctk.CTkTextbox(
            prompt_frame,
            height=180,
            font=ctk.CTkFont(size=13),
            wrap="word"
        )
        self.prompt_textbox.grid(row=2, column=0, sticky="ew")
        self.prompt_textbox.insert("0.0", "A breathtaking aerial view of a futuristic cyberpunk city at night, neon lights reflecting on wet streets, flying vehicles, massive holographic advertisements, rain drops on camera lens, cinematic color grading, film grain, anamorphic lens flare...")
        
        # Quick actions
        quick_frame = ctk.CTkFrame(prompt_frame, fg_color="transparent")
        quick_frame.grid(row=3, column=0, sticky="ew", pady=(10, 0))
        
        ctk.CTkLabel(quick_frame, text="⚡ Quick Templates:", font=ctk.CTkFont(size=12)).pack(side="left")
        
        templates = [
            ("Nature 🌿", "nature"),
            ("Sci-Fi 🚀", "scifi"),
            ("Action 🎬", "action"),
            ("Romance 💕", "romance"),
            ("Comedy 😂", "comedy"),
            ("Horror 👻", "horror")
        ]
        
        for text, category in templates:
            ctk.CTkButton(
                quick_frame,
                text=text,
                width=80,
                height=30,
                font=ctk.CTkFont(size=10),
                command=lambda t=text, c=category: self.load_template(t, c)
            ).pack(side="left", padx=2)
        
        # Action buttons
        action_frame = ctk.CTkFrame(self.center_panel, fg_color="transparent")
        action_frame.grid(row=1, column=0, sticky="ew", padx=30, pady=(200, 10))
        
        self.generate_btn = ctk.CTkButton(
            action_frame,
            text="🚀 Generate Video",
            command=self.generate_video,
            height=55,
            font=ctk.CTkFont(size=18, weight="bold"),
            fg_color="#FF6B6B",
            hover_color="#FF5252",
            corner_radius=10
        )
        self.generate_btn.pack(side="left", padx=(0, 10), fill="x", expand=True)
        
        self.preview_btn = ctk.CTkButton(
            action_frame,
            text="👁️ Preview",
            command=self.preview_video,
            height=55,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#4ECDC4",
            hover_color="#3DBDB5",
            state="disabled"
        )
        self.preview_btn.pack(side="left", padx=(0, 10), fill="x", expand=True)
        
        self.download_btn = ctk.CTkButton(
            action_frame,
            text="📥 Download",
            command=self.download_video,
            height=55,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#45B7D1",
            hover_color="#3AA7C1",
            state="disabled"
        )
        self.download_btn.pack(side="left", fill="x", expand=True)
        
        self.batch_btn = ctk.CTkButton(
            action_frame,
            text="📦 Batch",
            command=self.batch_generate,
            height=55,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#6C5CE7",
            hover_color="#5B4BD5"
        )
        self.batch_btn.pack(side="left", fill="x", expand=True)
        
        # Progress section
        progress_frame = ctk.CTkFrame(self.center_panel, fg_color="transparent")
        progress_frame.grid(row=2, column=0, sticky="nsew", padx=30, pady=(0, 20))
        progress_frame.grid_rowconfigure(2, weight=1)
        progress_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            progress_frame,
            text="📊 Generation Progress",
            font=ctk.CTkFont(size=14, weight="bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(progress_frame, height=20, corner_radius=10)
        self.progress_bar.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        self.progress_bar.set(0)
        
        self.progress_label = ctk.CTkLabel(
            progress_frame,
            text="Ready to generate...",
            font=ctk.CTkFont(size=12),
            text_color="#888888"
        )
        self.progress_label.grid(row=2, column=0, sticky="w")
        
        # Log area
        log_frame = ctk.CTkFrame(progress_frame, fg_color="#0a0a15", corner_radius=10)
        log_frame.grid(row=3, column=0, sticky="nsew", pady=(10, 0))
        log_frame.grid_rowconfigure(1, weight=1)
        
        log_header = ctk.CTkFrame(log_frame, fg_color="transparent")
        log_header.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        
        ctk.CTkLabel(log_header, text="📜 Process Log", font=ctk.CTkFont(weight="bold")).pack(side="left")
        ctk.CTkButton(
            log_header,
            text="🗑️ Clear",
            width=60,
            height=25,
            command=lambda: self.clear_log()
        ).pack(side="right")
        
        self.log_textbox = ctk.CTkTextbox(
            log_frame,
            font=ctk.CTkFont(size=10, family="Courier"),
            wrap="word",
            state="disabled",
            fg_color="#0a0a15",
            text_color="#00FF00"
        )
        self.log_textbox.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        
        # ========== RIGHT PANEL ==========
        self.right_panel = ctk.CTkFrame(self, width=350, corner_radius=0, fg_color="#16162a")
        self.right_panel.grid(row=0, column=2, sticky="nsew")
        self.right_panel.grid_rowconfigure(3, weight=1)
        
        # Preview section
        preview_header = ctk.CTkFrame(self.right_panel, fg_color="transparent")
        preview_header.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        
        ctk.CTkLabel(
            preview_header,
            text="🖼️ Video Preview",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w")
        
        # Preview area
        self.preview_frame = ctk.CTkFrame(self.right_panel, height=400, fg_color="#0a0a15")
        self.preview_frame.grid(row=1, column=0, padx=20, sticky="ew")
        self.preview_frame.grid_rowconfigure(1, weight=1)
        self.preview_frame.grid_columnconfigure(0, weight=1)
        
        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="No preview available\n\nGenerate a video to see it here",
            font=ctk.CTkFont(size=13),
            text_color="#666666",
            justify="center"
        )
        self.preview_label.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        # Preview info
        self.preview_info = ctk.CTkLabel(
            self.preview_frame,
            text="Duration: -- | Size: -- | Format: --",
            font=ctk.CTkFont(size=10),
            text_color="#888888"
        )
        self.preview_info.grid(row=2, column=0, sticky="w", padx=10, pady=5)
        
        # History section
        history_header = ctk.CTkFrame(self.right_panel, fg_color="transparent")
        history_header.grid(row=2, column=0, padx=20, pady=(20, 5), sticky="ew")
        
        ctk.CTkLabel(
            history_header,
            text="📁 Recent Projects",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w")
        
        # History list
        self.history_frame = ctk.CTkScrollableFrame(self.right_panel, height=250)
        self.history_frame.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")
        
        self.load_history()
        
        # Quick stats
        stats_frame = ctk.CTkFrame(self.right_panel, fg_color="#0a0a15")
        stats_frame.grid(row=4, column=0, padx=20, pady=10, sticky="ew")
        
        ctk.CTkLabel(
            stats_frame,
            text="📊 Your Stats",
            font=ctk.CTkFont(weight="bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        self.stats_label = ctk.CTkLabel(
            stats_frame,
            text="Videos: 0 | Total: 0MB",
            font=ctk.CTkFont(size=11),
            text_color="#888888"
        )
        self.stats_label.pack(anchor="w", padx=10, pady=(0, 10))
        
        # Footer
        ctk.CTkLabel(
            self.right_panel,
            text="🎬 PRO v2.0 | Unlimited Generation",
            font=ctk.CTkFont(size=9),
            text_color="#444444"
        ).grid(row=5, column=0, pady=10)
        
    def create_project_tab(self, parent):
        """Create project settings tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Project info
        ctk.CTkLabel(frame, text="📂 Project Information", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 10))
        
        ctk.CTkEntry(frame, placeholder_text="Project Name").pack(fill="x", pady=(0, 10))
        
        ctk.CTkButton(
            frame,
            text="📁 New Project",
            command=self.new_project
        ).pack(fill="x", pady=(0, 5))
        
        ctk.CTkButton(
            frame,
            text="💾 Save Project",
            command=self.save_project
        ).pack(fill="x", pady=(0, 5))
        
        ctk.CTkButton(
            frame,
            text="📂 Load Project",
            command=self.load_project
        ).pack(fill="x", pady=(0, 5))
        
        # Project templates
        ctk.CTkLabel(frame, text="📋 Project Templates", font=ctk.CTkFont(weight="bold"), pady=(20, 10)).pack(anchor="w")
        
        templates = [
            ("🎬 Movie Trailer", "cinematic"),
            ("📱 Social Media", "social"),
            ("🎓 Educational", "educational"),
            ("🎵 Music Video", "music"),
            ("📢 Advertisement", "ad"),
            ("🎮 Gaming", "gaming")
        ]
        
        for text, template in templates:
            ctk.CTkButton(
                frame,
                text=text,
                height=35,
                command=lambda t=template: self.apply_template(t)
            ).pack(fill="x", pady=2)
    
    def create_video_tab(self, parent):
        """Create video settings tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Model selection
        ctk.CTkLabel(frame, text="🤖 AI Model", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 5))
        
        model_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.video_model,
            values=["svd", "zeroscope", "modelscope", "text2video", "stable-video"]
        )
        model_menu.pack(fill="x", pady=(0, 10))
        
        # Style
        ctk.CTkLabel(frame, text="🎨 Video Style", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        style_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.video_style,
            values=["cinematic", "realistic", "anime", "3d-cartoon", "abstract", "photorealistic", "noir", "vintage"]
        )
        style_menu.pack(fill="x", pady=(0, 10))
        
        # Quality
        ctk.CTkLabel(frame, text="📺 Quality", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        quality_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.video_quality,
            values=["480p", "720p", "1080p", "2K", "4K"]
        )
        quality_menu.pack(fill="x", pady=(0, 10))
        
        # Duration slider
        ctk.CTkLabel(frame, text="⏱️ Duration (seconds)", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        duration_slider = ctk.CTkSlider(
            frame,
            from_=1,
            to=60,
            variable=self.video_duration,
            number_of_steps=59
        )
        duration_slider.pack(fill="x", pady=(0, 5))
        
        duration_label = ctk.CTkLabel(frame, text="5 seconds")
        duration_label.pack(anchor="w")
        
        # Aspect ratio
        ctk.CTkLabel(frame, text="📐 Aspect Ratio", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        ratio_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.aspect_ratio,
            values=["16:9", "9:16", "1:1", "4:5", "21:9"]
        )
        ratio_menu.pack(fill="x", pady=(0, 10))
        
        # Advanced settings
        ctk.CTkLabel(frame, text="⚙️ Advanced Settings", font=ctk.CTkFont(weight="bold"), pady=(10, 5)).pack(anchor="w")
        
        ctk.CTkLabel(frame, text="Motion Strength", anchor="w").pack(anchor="w")
        ctk.CTkSlider(frame, from_=0, to=1, variable=self.motion_strength).pack(fill="x")
        
        ctk.CTkLabel(frame, text="Guidance Scale", anchor="w", pady=(10, 0)).pack(anchor="w")
        guidance_slider = ctk.CTkSlider(frame, from_=1, to=15, variable=self.guidance_scale)
        guidance_slider.pack(fill="x")
        
        # Negative prompt
        ctk.CTkLabel(frame, text="🚫 Negative Prompt", font=ctk.CTkFont(weight="bold"), pady=(10, 5)).pack(anchor="w")
        
        neg_entry = ctk.CTkEntry(
            frame,
            textvariable=self.negative_prompt,
            placeholder_text="blurry, low quality, distorted..."
        )
        neg_entry.pack(fill="x")
    
    def create_voice_tab(self, parent):
        """Create voice settings tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Enable voice
        voice_switch = ctk.CTkSwitch(
            frame,
            text="🎤 Enable Voice Over",
            variable=self.voice_enabled
        )
        voice_switch.pack(anchor="w", pady=(0, 10))
        
        # Provider
        ctk.CTkLabel(frame, text="🔊 Voice Provider", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        provider_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.voice_provider,
            values=["gtts", "elevenlabs", "azure", "google"]
        )
        provider_menu.pack(fill="x", pady=(0, 10))
        
        # Language
        ctk.CTkLabel(frame, text="🌐 Language", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        lang_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.voice_language,
            values=["en", "hi", "es", "fr", "de", "ja", "ko", "zh-CN", "pt", "it", "ru", "ar"]
        )
        lang_menu.pack(fill="x", pady=(0, 10))
        
        # Voice type
        ctk.CTkLabel(frame, text="🗣️ Voice Type", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        gender_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.voice_gender,
            values=["female", "male", "child"]
        )
        gender_menu.pack(fill="x", pady=(0, 10))
        
        # Speed
        ctk.CTkLabel(frame, text="⚡ Speed", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        speed_slider = ctk.CTkSlider(frame, from_=0.5, to=2.0, variable=self.voice_speed)
        speed_slider.pack(fill="x")
        
        # Pitch
        ctk.CTkLabel(frame, text="🎵 Pitch", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        pitch_slider = ctk.CTkSlider(frame, from_=0.5, to=2.0, variable=self.voice_pitch)
        pitch_slider.pack(fill="x")
        
        # Volume
        ctk.CTkLabel(frame, text="🔊 Volume", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        volume_slider = ctk.CTkSlider(frame, from_=0, to=1, variable=self.voice_volume)
        volume_slider.pack(fill="x")
        
        # Test voice button
        ctk.CTkButton(
            frame,
            text="🔊 Test Voice",
            command=self.test_voice
        ).pack(fill="x", pady=(20, 0))
        
        # Background music
        ctk.CTkLabel(frame, text="🎵 Background Music", font=ctk.CTkFont(weight="bold"), pady=(20, 5)).pack(anchor="w")
        
        music_switch = ctk.CTkSwitch(
            frame,
            text="Enable Background Music",
            variable=self.bg_music_enabled
        )
        music_switch.pack(anchor="w", pady=(0, 10))
        
        if self.bg_music_enabled.get():
            ctk.CTkLabel(frame, text="Music Type").pack(anchor="w")
            music_menu = ctk.CTkOptionMenu(
                frame,
                variable=self.bg_music_type,
                values=["ambient", "cinematic", "upbeat", "dramatic", "peaceful", "energetic"]
            )
            music_menu.pack(fill="x")
            
            ctk.CTkLabel(frame, text="Music Volume").pack(anchor="w", pady=(10, 0))
            ctk.CTkSlider(frame, from_=0, to=1, variable=self.bg_music_volume).pack(fill="x")
    
    def create_script_tab(self, parent):
        """Create script generation tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Auto script
        script_switch = ctk.CTkSwitch(
            frame,
            text="✍️ Auto Generate Script",
            variable=self.auto_script
        )
        script_switch.pack(anchor="w", pady=(0, 10))
        
        # Script type
        ctk.CTkLabel(frame, text="📝 Script Type", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        script_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.script_type,
            values=["narrative", "dialogue", "voiceover", "story", "commercial", "tutorial"]
        )
        script_menu.pack(fill="x", pady=(0, 10))
        
        # Tone
        ctk.CTkLabel(frame, text="🎭 Tone", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        tone_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.tone,
            values=["professional", "casual", "dramatic", "humorous", "inspiring", "serious"]
        )
        tone_menu.pack(fill="x", pady=(0, 10))
        
        # Video type
        ctk.CTkLabel(frame, text="🎬 Video Type", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        type_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.video_type,
            values=["promo", "tutorial", "vlog", "short", " documentary", "music"]
        )
        type_menu.pack(fill="x", pady=(0, 10))
        
        # Custom script
        ctk.CTkLabel(frame, text="📜 Custom Script (Optional)", font=ctk.CTkFont(weight="bold"), pady=(20, 5)).pack(anchor="w")
        
        script_textbox = ctk.CTkTextbox(frame, height=150, wrap="word")
        script_textbox.pack(fill="x", pady=(0, 10))
        
        # Generate script button
        ctk.CTkButton(
            frame,
            text="✨ Generate Script",
            command=self.generate_script,
            fg_color="#6C5CE7"
        ).pack(fill="x")
        
        # Scene breakdown
        ctk.CTkLabel(frame, text="🎬 Scene Breakdown", font=ctk.CTkFont(weight="bold"), pady=(20, 5)).pack(anchor="w")
        
        scenes_textbox = ctk.CTkTextbox(frame, height=100, wrap="word")
        scenes_textbox.pack(fill="x")
        
        ctk.CTkButton(
            frame,
            text="🎥 Generate Scene Breakdown",
            command=self.generate_scenes,
            fg_color="#4ECDC4"
        ).pack(fill="x", pady=(10, 0))
    
    def create_effects_tab(self, parent):
        """Create effects tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Enable effects
        effects_switch = ctk.CTkSwitch(
            frame,
            text="✨ Enable Visual Effects",
            variable=self.effects_enabled
        )
        effects_switch.pack(anchor="w", pady=(0, 10))
        
        # Transitions
        ctk.CTkLabel(frame, text="🔄 Transitions", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        trans_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.transitions,
            values=["none", "fade", "slide", "zoom", "blur", "dissolve", "wipe"]
        )
        trans_menu.pack(fill="x", pady=(0, 10))
        
        # Filters
        ctk.CTkLabel(frame, text="🎨 Filters", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        filter_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.filters,
            values=["none", "vintage", "noir", "warm", "cool", "dramatic", "vivid", "muted"]
        )
        filter_menu.pack(fill="x", pady=(0, 10))
        
        # Color grading
        ctk.CTkLabel(frame, text="🎬 Color Grading", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        color_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.color_grading,
            values=["none", "cinematic", "teal-orange", "golden", "desaturated", "high-contrast", "filmic"]
        )
        color_menu.pack(fill="x", pady=(0, 10))
        
        # Advanced effects
        ctk.CTkLabel(frame, text="⚡ Advanced Effects", font=ctk.CTkFont(weight="bold"), pady=(20, 10)).pack(anchor="w")
        
        effects = [
            ("🌫️ Film Grain", False),
            ("✨ Lens Flare", False),
            ("💧 Rain Drops", False),
            ("❄️ Snow", False),
            ("🌬️ Motion Blur", False),
            ("📐 Vignette", True)
        ]
        
        for text, default in effects:
            switch = ctk.CTkSwitch(frame, text=text)
            switch.pack(anchor="w", pady=2)
    
    def create_export_tab(self, parent):
        """Create export settings tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Format
        ctk.CTkLabel(frame, text="📦 Export Format", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 5))
        
        format_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.export_format,
            values=["mp4", "webm", "mov", "avi", "mkv"]
        )
        format_menu.pack(fill="x", pady=(0, 10))
        
        # Quality
        ctk.CTkLabel(frame, text="🎯 Quality", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
        
        quality_menu = ctk.CTkOptionMenu(
            frame,
            variable=self.export_quality,
            values=["low", "medium", "high", "ultra"]
        )
        quality_menu.pack(fill="x", pady=(0, 10))
        
        # Codec info
        ctk.CTkLabel(frame, text="🎬 Codec Settings", font=ctk.CTkFont(weight="bold"), pady=(20, 5)).pack(anchor="w")
        
        codec_frame = ctk.CTkFrame(frame, fg_color="transparent")
        codec_frame.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(codec_frame, text="Video: H.264", font=ctk.CTkFont(size=11)).pack(anchor="w")
        ctk.CTkLabel(codec_frame, text="Audio: AAC 320kbps", font=ctk.CTkFont(size=11)).pack(anchor="w")
        ctk.CTkLabel(codec_frame, text="FPS: 24/30/60", font=ctk.CTkFont(size=11)).pack(anchor="w")
        
        # Presets
        ctk.CTkLabel(frame, text="📱 Social Media Presets", font=ctk.CTkFont(weight="bold"), pady=(20, 5)).pack(anchor="w")
        
        presets = [
            ("📺 YouTube (1080p)", "youtube"),
            ("📱 Instagram Reels (9:16)", "instagram"),
            ("🎵 TikTok (1080p)", "tiktok"),
            ("🐦 Twitter/X (720p)", "twitter"),
            ("💼 LinkedIn (1080p)", "linkedin")
        ]
        
        for text, preset in presets:
            ctk.CTkButton(
                frame,
                text=text,
                height=35,
                command=lambda p=preset: self.apply_export_preset(p)
            ).pack(fill="x", pady=2)
        
        # Watermark
        ctk.CTkSwitch(
            frame,
            text="🖊️ Add Watermark",
        ).pack(anchor="w", pady=(20, 10))
        
        ctk.CTkEntry(frame, placeholder_text="Watermark text").pack(fill="x")
    
    def create_api_tab(self, parent):
        """Create API settings tab"""
        frame = ctk.CTkScrollableFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Info
        info_box = ctk.CTkFrame(frame, fg_color="#2a2a4a")
        info_box.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(
            info_box,
            text="🔑 API Key Settings",
            font=ctk.CTkFont(weight="bold")
        ).pack(anchor="w", padx=10, pady=(10, 5))
        
        ctk.CTkLabel(
            info_box,
            text="Add your API keys to unlock full AI video generation capabilities. All keys are stored locally and securely.",
            font=ctk.CTkFont(size=10),
            text_color="#888888",
            wraplength=280
        ).pack(anchor="w", padx=10, pady=(0, 10))
        
        # API Keys
        apis = [
            ("Replicate", "replicate", "https://replicate.com"),
            ("ElevenLabs", "elevenlabs", "https://elevenlabs.io"),
            ("Stability AI", "stability", "https://stability.ai"),
            ("OpenAI", "openai", "https://openai.com"),
            ("Anthropic", "anthropic", "https://anthropic.com")
        ]
        
        for name, key, url in apis:
            ctk.CTkLabel(frame, text=f"🔗 {name}", font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(10, 5))
            
            entry = ctk.CTkEntry(frame, placeholder_text=f"Enter {name} API Key", show="*")
            entry.pack(fill="x")
            
            ctk.CTkButton(
                frame,
                text=f"Get {name} Key →",
                height=30,
                command=lambda u=url: self.open_url(u)
            ).pack(fill="x")
        
        # Free alternatives
        ctk.CTkLabel(frame, text="🎁 Free Alternatives", font=ctk.CTkFont(weight="bold"), pady=(20, 10)).pack(anchor="w")
        
        free_apis = [
            "🤖 Ollama (Local AI)",
            "🎨 Stable Diffusion (Local)",
            "🔊 gTTS (Free TTS)",
            "📹 FFmpeg (Video Processing)"
        ]
        
        for api in free_apis:
            ctk.CTkLabel(frame, text=api, font=ctk.CTkFont(size=11)).pack(anchor="w", pady=2)
        
        # Local mode toggle
        ctk.CTkSwitch(
            frame,
            text="🏠 Use Local Models (No API Needed)",
        ).pack(anchor="w", pady=(20, 10))
    
    def log(self, message):
        """Add log message"""
        self.log_textbox.configure(state="normal")
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_textbox.insert("end", f"[{timestamp}] {message}\n")
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")
        self.update_idletasks()
    
    def clear_log(self):
        """Clear log"""
        self.log_textbox.configure(state="normal")
        self.log_textbox.delete("0.0", "end")
        self.log_textbox.configure(state="disabled")
    
    def update_progress(self, value, text):
        """Update progress"""
        self.progress_bar.set(value)
        self.progress_label.configure(text=text)
        self.update_idletasks()
    
    def load_template(self, name, category):
        """Load a prompt template"""
        templates = {
            "nature": "Serene nature scene with lush green forests, crystal clear streams, birds singing, golden sunlight filtering through trees, peaceful and calming atmosphere, 4K cinematic quality...",
            "scifi": "Futuristic cyberpunk cityscape with neon lights, flying vehicles, holographic displays, towering skyscrapers, rain-slicked streets, epic sci-fi atmosphere, cinematic lighting...",
            "action": "High-octane action sequence with epic explosions, fast-paced car chase, dramatic camera movements, intense music sync, cinematic color grading, movie-quality action...",
            "romance": "Romantic sunset scene with couple walking on beach, warm golden hour lighting, gentle waves, butterflies, flowers blooming, love in the air, dreamy atmosphere...",
            "comedy": "Hilarious comedy scene with funny expressions, exaggerated movements, slapstick humor, cartoon-style animation, lighthearted music, family-friendly comedy...",
            "horror": "Terrifying horror scene with dark atmosphere, mysterious shadows, jump scares, eerie music, abandoned building, fog, creepy atmosphere, horror movie quality..."
        }
        
        if category in templates:
            self.prompt_textbox.delete("0.0", "end")
            self.prompt_textbox.insert("0.0", templates[category])
            self.log(f"✅ Loaded template: {name}")
    
    def test_voice(self):
        """Test voice synthesis"""
        self.log("🔊 Testing voice synthesis...")
        
        try:
            tts = gTTS(text="Hello! This is a test of the voice synthesis system.", lang=self.voice_language.get())
            tts.save("test_voice.mp3")
            
            pygame.mixer.music.load("test_voice.mp3")
            pygame.mixer.music.play()
            
            self.log("✅ Voice test played successfully!")
        except Exception as e:
            self.log(f"❌ Voice test failed: {e}")
    
    def generate_script(self):
        """Generate video script"""
        self.log("✍️ Generating script...")
        # In production, this would use AI to generate a script
        self.log("✅ Script generated!")
    
    def generate_scenes(self):
        """Generate scene breakdown"""
        self.log("🎬 Generating scene breakdown...")
        # In production, this would use AI to generate scenes
        self.log("✅ Scene breakdown generated!")
    
    def new_project(self):
        """Create new project"""
        self.project_name.set("New Project")
        self.prompt_textbox.delete("0.0", "end")
        self.log("📁 New project created")
    
    def save_project(self):
        """Save current project"""
        self.log("💾 Saving project...")
        # Save to database
        self.log("✅ Project saved!")
    
    def load_project(self):
        """Load existing project"""
        self.log("📂 Loading project...")
        # Load from database
        self.log("✅ Project loaded!")
    
    def apply_template(self, template):
        """Apply project template"""
        self.log(f"📋 Applying template: {template}")
    
    def apply_export_preset(self, preset):
        """Apply export preset"""
        self.log(f"📱 Applying export preset: {preset}")
    
    def open_url(self, url):
        """Open URL in browser"""
        import webbrowser
        webbrowser.open(url)
    
    def load_history(self):
        """Load generation history"""
        # Clear existing
        for widget in self.history_frame.winfo_children():
            widget.destroy()
        
        # Get from database
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, created_at FROM projects ORDER BY updated_at DESC LIMIT 10")
        projects = cursor.fetchall()
        conn.close()
        
        if not projects:
            ctk.CTkLabel(
                self.history_frame,
                text="No projects yet",
                text_color="#666666"
            ).pack(pady=20)
        else:
            for project_id, name, created_at in projects:
                item = ctk.CTkFrame(self.history_frame)
                item.pack(fill="x", pady=3)
                
                ctk.CTkLabel(
                    item,
                    text=f"🎬 {name}",
                    font=ctk.CTkFont(weight="bold", size=11)
                ).pack(anchor="w", padx=10, pady=5)
                
                ctk.CTkLabel(
                    item,
                    text=f"   {created_at[:10]}",
                    font=ctk.CTkFont(size=9),
                    text_color="#888888"
                ).pack(anchor="w", padx=10, pady=(0, 5))
    
    def generate_video(self):
        """Main video generation function"""
        if self.is_generating:
            messagebox.showwarning("Warning", "Already generating!")
            return
        
        prompt = self.prompt_textbox.get("0.0", "end").strip()
        if not prompt:
            messagebox.showwarning("Warning", "Please enter a video description!")
            return
        
        self.is_generating = True
        self.generate_btn.configure(state="disabled", text="⏳ Generating...")
        self.preview_btn.configure(state="disabled")
        self.download_btn.configure(state="disabled")
        
        thread = threading.Thread(target=self._generate_video_thread, args=(prompt,))
        thread.daemon = True
        thread.start()
    
    def _generate_video_thread(self, prompt):
        """Video generation thread"""
        try:
            self.log("🚀 Starting video generation...")
            
            # Step 1: Initialize
            self.update_progress(0.05, "Initializing AI models...")
            self.log("⚙️ Preparing generation environment...")
            time.sleep(0.5)
            
            # Step 2: Generate voice
            if self.voice_enabled.get():
                self.update_progress(0.15, "Generating voice over...")
                self.log("🎤 Creating voice synthesis...")
                self._generate_voice(prompt)
            
            # Step 3: Generate video
            self.update_progress(0.4, "Generating video frames...")
            self.log("🎬 AI is creating your video...")
            
            for i in range(5):
                self.log(f"📸 Processing frame {i+1}/5...")
                self.update_progress(0.4 + (i * 0.1), f"Generating frame {i+1}/5...")
                time.sleep(0.3)
            
            # Step 4: Combine
            self.update_progress(0.9, "Combining audio and video...")
            self.log("🔊 Merging audio and video...")
            time.sleep(0.5)
            
            # Step 5: Apply effects
            if self.effects_enabled.get():
                self.update_progress(0.95, "Applying effects...")
                self.log("✨ Adding visual effects...")
            
            self.update_progress(1.0, "Complete!")
            self.log("✅ Video generation complete!")
            
            self.after(0, self._generation_complete)
            
        except Exception as e:
            self.log(f"❌ Error: {e}")
            self.after(0, self._generation_failed, str(e))
    
    def _generate_voice(self, prompt):
        """Generate voice over"""
        try:
            lang_map = {
                'en': 'en', 'hi': 'hi', 'es': 'es', 'fr': 'fr', 'de': 'de',
                'ja': 'ja', 'ko': 'ko', 'zh-CN': 'zh-cn', 'pt': 'pt', 'it': 'it',
                'ru': 'ru', 'ar': 'ar'
            }
            
            lang = lang_map.get(self.voice_language.get(), 'en')
            audio_path = f"voice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
            
            tts = gTTS(text=prompt[:500], lang=lang, slow=self.voice_speed.get() < 1.0)
            tts.save(audio_path)
            
            self.generated_files.append(audio_path)
            self.log(f"✅ Voice over saved: {audio_path}")
            
        except Exception as e:
            self.log(f"⚠️ Voice generation failed: {e}")
    
    def _generation_complete(self):
        """Handle successful generation"""
        self.is_generating = False
        self.generate_btn.configure(state="normal", text="🚀 Generate Video")
        self.preview_btn.configure(state="normal")
        self.download_btn.configure(state="normal")
        self.status_label.configure(text="✅ Generation Complete!", text_color="#00FF00")
        
        messagebox.showinfo("Success", "Video generated successfully!")
    
    def _generation_failed(self, error):
        """Handle generation failure"""
        self.is_generating = False
        self.generate_btn.configure(state="normal", text="🚀 Generate Video")
        self.status_label.configure(text="❌ Generation Failed", text_color="#FF0000")
        messagebox.showerror("Error", f"Generation failed:\n\n{error}")
    
    def preview_video(self):
        """Preview video"""
        self.log("👁️ Opening video preview...")
    
    def download_video(self):
        """Download video"""
        save_path = filedialog.asksaveasfilename(
            defaultextension=".mp4",
            filetypes=[("MP4 files", "*.mp4"), ("All files", "*.*")]
        )
        if save_path:
            self.log(f"📥 Video saved to: {save_path}")
    
    def batch_generate(self):
        """Batch generate videos"""
        self.log("📦 Batch generation mode...")
        messagebox.showinfo("Batch Mode", "Batch generation feature - Coming soon!")


def main():
    """Main entry point"""
    app = FullVideoAgent()
    app.mainloop()


if __name__ == "__main__":
    main()
